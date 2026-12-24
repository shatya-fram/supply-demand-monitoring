#!/usr/bin/env python3
"""
build_dse_kpi_feed.py
DSE productivity inputs for the "KPI DSE - Oct 2026" incentive policy (Morning DSE Briefing, Ringkasan Performance).

One record per master DSE (272). Scoring (slabs, incentive, compliance index) is done in the browser from these
inputs and the policy block, so the basis toggles (prorata vs full month, OSA amount basis, Effective Call
definition) can change without rebuilding.

Sources (all local):
  data/processed/penjualan_feed.json   DAILY_DATA_MOBII per master outlet: saldo / SP / voucher, MTD and September full
  website/data/dse_visits_feed.js      PJP visits per person: planned, executed, productive visits
  website/data/territory_feed.json     master outlet -> DSE, MC, DSO, HoA, branch (outlet mapping)
  data/catalogues/dse_kpi_targets.csv  OPTIONAL official inputs per DSE: dse_name, osa_target_rp, class (U|R)
                                       If missing, OSA target = September actual (proxy) and class from the branch rule.

Outputs:
  website/data/dse_kpi_feed.js         window.DSE_KPI_FEED
  data/processed/dse_kpi_feed.json
  data/catalogues/dse_kpi_targets_template.csv   the proxy targets, ready to be edited and saved as dse_kpi_targets.csv

Policy source: slide "KPI DSE - Oct 2026" (see docs/assessments/dse_kpi_policy.md for every reading and assumption).
"""
import csv
import json
import os
import re
from collections import defaultdict
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENJ = os.path.join(ROOT, 'data', 'processed', 'penjualan_feed.json')
VISITS = os.path.join(ROOT, 'website', 'data', 'dse_visits_feed.js')
TERR = os.path.join(ROOT, 'website', 'data', 'territory_feed.json')
TARGETS = os.path.join(ROOT, 'data', 'catalogues', 'dse_kpi_targets.csv')
TEMPLATE = os.path.join(ROOT, 'data', 'catalogues', 'dse_kpi_targets_template.csv')
OUT_JS = os.path.join(ROOT, 'website', 'data', 'dse_kpi_feed.js')
OUT_JSON = os.path.join(ROOT, 'data', 'processed', 'dse_kpi_feed.json')

DEMAND = os.path.join(ROOT, 'website', 'data', 'demand_feed.js')
# OSA saldo basis (owner, 27 Nov 2026; docs/assessments/dse_productivity_validation_cn_nov26.md): the saldo of OSA is the Saldo Mobo (MOBO_SALMO) that reaches the
# DSE's outlets from every source (DSE transfer, admin, Anna, ...), as in the KPI workbook column "SALMO INCL. ADMIN dan ANNA", not only the MOBII transfer of the DSE.
# Optional cap per outlet and month (OSA_SALDO_CAP_RP; None = no cap, owner decision 27 Nov 2026); capped outlets would be listed in metadata.osa_saldo.
# Outlets above Rp 150 Jt are listed in metadata.osa_saldo.large_outlets for information.
OSA_SALDO_CAP_RP = None          # owner 27 Nov 2026: no cap (as the KPI workbook); set a number of Rp to cap per outlet and month again
_CAP = OSA_SALDO_CAP_RP if OSA_SALDO_CAP_RP else float('inf')

RURAL_BRANCHES = {'KARAWANG', 'KAB BEKASI'}      # rule used until the owner supplies a class per DSE

POLICY = {
    'title': 'KPI DSE - Oct 2026',
    'osa': {
        'label': 'OSA',
        'weight': 0.40,                                   # donut on the slide (informational, not a rupiah multiplier)
        'slabs': [{'sla': 0.90, 'rate': 0.002}, {'sla': 1.00, 'rate': 0.004}],   # share of the OSA amount paid at SLA 90% / 100%
        'max_rp': 1000000,
        'qualify_min_rp': 300000,                         # GAPLOK: outlet counts for OSA productivity from Rp 300K sell-in
    },
    'sp': {
        'label': 'SP Data Sell In',
        'weight': 0.60,
        'tiers': [{'sla': 0.90, 'pcs': 1500, 'payout': 0.90}, {'sla': 1.00, 'pcs': 2000, 'payout': 1.00}],   # payout = share of max
        'max_rp': 1000000,
    },
    'compliance': {
        'uar': {'label': 'Outlet mapping sell in SP data (SP 3GB + SP Injection, SP0 excluded) >= 5 pcs', 'weight': 0.50, 'min_pcs': 5, 'target_urban': 30, 'target_rural': 25},
        'ec': {'label': 'Effective call (fix PJP)', 'weight': 0.50, 'target': 0.50},
        'cap': 1.0,                                       # GAPLOK "Total EF (cap 100%)": each component capped at 100%
        'index': [{'min': 1.00, 'x': 1.00}, {'min': 0.90, 'x': 0.97}, {'min': 0.80, 'x': 0.95}, {'min': 0.0, 'x': 0.0}],
    },
}



from sp_defs import sp_class   # shared with build_penjualan_feed.py

def norm(s):
    s = str(s if s is not None else '').upper().strip()
    if s.endswith('.0'):
        s = s[:-2]
    return re.sub(r'\s+', ' ', s)


def load_visits():
    src = open(VISITS, encoding='utf-8').read()
    m = re.search(r'var dseVisitsFeed = (\{.*\});?\s*$', src, re.S)
    return json.loads(m.group(1))


def num(v):
    return v if isinstance(v, (int, float)) else 0


def load_salmo():
    """Saldo Mobo MTD per master outlet key (demand feed c.SAL[1]); None if the demand feed is missing."""
    if not os.path.exists(DEMAND):
        return None
    src = open(DEMAND, encoding='utf-8').read()
    d = json.JSONDecoder().raw_decode(src[src.index('=') + 1:].lstrip())[0]
    out = {}
    for o in d['outlets']:
        c = (o.get('c') or {}).get('SAL')
        if o.get('tier') == 'M' and c and num(c[1]) > 0:
            out[o['k']] = num(c[1])
    return out, (d.get('metadata') or {}).get('cut_day')


def main():
    pj = json.load(open(PENJ, encoding='utf-8'))
    terr = json.load(open(TERR, encoding='utf-8'))['outlets']
    vf = load_visits()
    M = pj['metadata']
    PRODUCTS = pj['products']

    # ---- master roster: DSE -> branch / MC / DSO / HoA (mode over mapped outlets), codes
    roster = {}
    # two different DSEs can share a name (e.g. SUSANTO in MC-PONDOK GEDE and MC-CIMANGGIS): those get a code-based key
    # so their targets and sell-in are not merged. Outlets without a DSE (UNASSIGNED) are not a DSE and stay out of the roster.
    # The IM3 and the 3ID login of one DSE are one person: they are linked through the hierarchy and the catalogue DSE sheet (not through outlets:
    # an outlet can carry the IM3 login of one DSE and the 3ID login of another).
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        if a and b:
            parent[find(a)] = find(b)
    import csv as _csv, glob as _glob
    code_owner = {}                                      # login code -> DSE name it belongs to (hierarchy first, then the catalogue sheet DSE)
    for pth in [os.path.join(ROOT, 'data', 'catalogues', 'dse_master_hierarchy.csv')] + sorted(_glob.glob(os.path.join(ROOT, 'data', 'catalogues', 'catalogue_[0-9]*', 'dse_logins.csv')))[-1:] + sorted(_glob.glob(os.path.join(ROOT, 'data', 'catalogues', 'master_hierarchy_[0-9]*', 'dse_sheet.csv')))[-1:]:   # + Master Hierarchy DSE sheet (10 Nov 2026): its logins link to the person
        if os.path.exists(pth):
            with open(pth, encoding='utf-8-sig') as f:
                for r in _csv.DictReader(f):
                    a, b = norm(r.get('dse_id_im3') or r.get('login_im3')), norm(r.get('dse_id_3id') or r.get('login_3id'))
                    union(a, b)
                    for c in (a, b):
                        if c:
                            code_owner[c] = norm(r.get('nama_dse') or r.get('dse_name'))
    # a DSE whose login changed between the hierarchy and the 3 Nov Master Hierarchy sheet (Raja Mangku: DSEIN032 -> 2613053632) stays one person:
    # codes of the same name are joined when the name is unique in both files (names shared by two people, e.g. SUSANTO, are never joined)
    _nm_codes = defaultdict(lambda: defaultdict(set))
    for pth in [os.path.join(ROOT, 'data', 'catalogues', 'dse_master_hierarchy.csv')] + sorted(_glob.glob(os.path.join(ROOT, 'data', 'catalogues', 'master_hierarchy_[0-9]*', 'dse_sheet.csv')))[-1:]:
        if os.path.exists(pth):
            with open(pth, encoding='utf-8-sig') as f:
                for r in _csv.DictReader(f):
                    for c in (norm(r.get('dse_id_im3') or r.get('login_im3')), norm(r.get('dse_id_3id') or r.get('login_3id'))):
                        if c:
                            _nm_codes[norm(r.get('nama_dse') or r.get('dse_name'))][pth].add(c)
    for _n, _src in _nm_codes.items():
        if len(_src) == 2 and all(len(_rows) <= 2 for _rows in _src.values()):
            _a, _b = [sorted(v) for v in _src.values()]
            union(_a[0], _b[0])
    # numeric logins of the November DSE target file (userid_*_file, the CSO codes of the Master Hierarchy 18 Nov 2026) are the same person as the catalogue logins of that row, also when the name
    # is shared by two people (SUSANTO of MC-CIMANGGIS: CSO-LOKADPK27 = 2613053633)
    _tp = os.path.join(ROOT, 'data', 'catalogues', 'dse_target_202611.csv')
    if os.path.exists(_tp):
        with open(_tp, encoding='utf-8-sig') as f:
            for r in _csv.DictReader(f):
                _g = [norm(r.get(k)) for k in ('login_im3_catalogue', 'login_3id_catalogue', 'userid_im3_file', 'userid_3id_file')]
                for _x in _g[1:]:
                    union(_g[0], _x)
    def pcode(o):
        c = norm(o.get('dse_code_im3')) or norm(o.get('dse_code_3id'))
        return find(c) if c else ''
    name_codes = defaultdict(set)
    for o in terr:
        nm = norm(o.get('dse_name'))
        if nm and not nm.startswith('UNASSIGNED'):
            name_codes[nm].add(pcode(o))
    def dse_key(o):
        nm = norm(o.get('dse_name'))
        if not nm or nm.startswith('UNASSIGNED'):
            return None
        return nm if len(name_codes[nm]) <= 1 else nm + ' | ' + pcode(o)
    outlet_dse = {o['outlet_key']: dse_key(o) for o in terr}
    for o in terr:
        k = dse_key(o)
        if not k:
            continue
        e = roster.setdefault(k, {'name': o.get('dse_name'), 'codes': set(), 'br': defaultdict(int), 'mc': defaultdict(int), 'dso': '', 'hoa': '', 'assigned': 0})
        e['assigned'] += 1
        e['br'][o['branch']] += 1
        e['mc'][o['micro_cluster']] += 1
        e['dso'] = e['dso'] or o.get('dso_leader', '')
        e['hoa'] = e['hoa'] or o.get('hoa_leader', '')
        for c in (o.get('dse_code_im3'), o.get('dse_code_3id')):
            if c and code_owner.get(norm(c), norm(o.get('dse_name'))) == norm(o.get('dse_name')):   # an outlet can carry another DSE's login on its other brand id
                e['codes'].add(norm(c))
    code_to_key = {c: k for k, e in roster.items() for c in e['codes']}
    _root_key = {find(c): k for k, e in roster.items() for c in e['codes']}      # logins linked to a roster login (union above, e.g. catalogue login <-> numeric CSO code of 18 Nov) place the target on that DSE
    for _x in list(parent):
        _r = find(_x)
        if _x not in code_to_key and _r in _root_key:
            code_to_key[_x] = _root_key[_r]

    # ---- sell-in per master outlet, rolled up to its DSE
    acc = defaultdict(lambda: {'spb': {'IM3': [0] * 6, '3ID': [0] * 6, 'NB': [0] * 6}, 'saldo_mtd': 0, 'saldo_lmtd': 0, 'sp_pcs': 0, 'sp_amt': 0, 'sp_lpcs': 0, 'sp_uar5': 0, 'sp_uar5_ns': 0, 'sp_out': 0, 'sp3_pcs': 0, 'sp3_lpcs': 0, 'sp3_sep': 0, 'sp3_out': 0, 'sp0_pcs': 0, 'spx_pcs': 0, 'spi_pcs': 0, 'spi_amt': 0, 'spi_out': 0, 'spi_lpcs': 0, 'spi_sep': 0,
                                'osa_amt': 0, 'osa_all': 0, 'sep_all': 0, 'osa_out': 0, 'sep_saldo': 0, 'sep_osa_amt': 0, 'sep_osa_out': 0, 'sp_sep_pcs': 0, 'outlets_seen': 0})
    qmin = POLICY['osa']['qualify_min_rp']
    _ls = load_salmo()
    SAL, SAL_CUT = _ls if _ls else ({}, None)
    sal_seen = set(); sal_capped = []
    unmatched = 0
    for o in pj['outlets']:
        if o.get('tier') == 'A':
            continue
        k = outlet_dse.get(o.get('k')) or norm(o.get('dse'))
        if k not in roster:
            unmatched += 1
            continue
        c = o.get('c') or {}
        def g(cat, i):
            a = c.get(cat)
            return num(a[i]) if a else 0
        a = acc[k]
        a['outlets_seen'] += 1
        sal_m, sal_l, sal_f = g('SALMO', 1), g('SALMO', 3), g('SALMO', 5)
        sal_mobii = sal_m                                       # MOBII transfer of the DSE (memo; saldo_mtd)
        if SAL:                                                 # OSA saldo = Saldo Mobo from every source, capped per outlet
            _raw = SAL.get(o.get('k'), 0)
            sal_seen.add(o.get('k'))
            sal_m = max(min(_raw, _CAP), min(sal_mobii, _CAP))
            a['saldo_mobo'] = a.get('saldo_mobo', 0) + _raw
            if _raw > 150_000_000:
                sal_capped.append((o.get('k'), k, _raw))
        sp_q, sp_v, sp_lq, sp_fq = g('SP', 0), g('SP', 1), g('SP', 2), g('SP', 4)
        vc_m = g('VCF', 1) + g('VCB', 1)
        vc_f = g('VCF', 5) + g('VCB', 5)
        a['saldo_mtd'] += sal_mobii; a['saldo_lmtd'] += sal_l; a['sep_saldo'] += sal_f
        a['sp_pcs'] += sp_q; a['sp_amt'] += sp_v; a['sp_lpcs'] += sp_lq; a['sp_sep_pcs'] += sp_fq
        if sp_q > 0:
            a['sp_out'] += 1
        s3 = [0, 0, 0]                                 # SP 3GB MTD / LMTD / September full, from the per-product columns p[product index] = [mq, mv, lq, lv, fq, fv]
        for pi, arr in (o.get('p') or {}).items():
            pd = PRODUCTS[int(pi)]
            if pd['cat'] != 'SP':
                continue
            cl = sp_class(pd['n'], pd.get('price'))
            if cl == '3gb':
                s3[0] += num(arr[0]); s3[1] += num(arr[2]); s3[2] += num(arr[4])
                _bb = a['spb'][pd.get('b') if pd.get('b') in ('IM3', '3ID') else 'NB']       # per brand: [SP Data MTD, LMTD, Sep, SPI MTD, LMTD, Sep]
                _bb[0] += num(arr[0]); _bb[1] += num(arr[2]); _bb[2] += num(arr[4])
            elif cl == 'zero':
                a['sp0_pcs'] += num(arr[0])
            else:
                a['spx_pcs'] += num(arr[0])
        a['sp3_pcs'] += s3[0]; a['sp3_lpcs'] += s3[1]; a['sp3_sep'] += s3[2]
        if s3[0] > 0:
            a['sp3_out'] += 1
        spi_q = g('SPI', 0)                           # SP Injection (digital, MOBO), MTD pcs; part of Sell-In SP achievement (owner, 19 Oct 2026)
        a['spi_pcs'] += spi_q; a['spi_amt'] += g('SPI', 1)
        a['spi_lpcs'] += g('SPI', 2); a['spi_sep'] += g('SPI', 4)
        _sb = a['spb'][o.get('b') if o.get('b') in ('IM3', '3ID') else 'NB']              # SP Injection brand = brand of the MOBO id; NB = id not mapped to a brand
        _sb[3] += spi_q; _sb[4] += g('SPI', 2); _sb[5] += g('SPI', 4)       # September baseline of SP Injection (LMTD 1..cut, full month), same basis as the October actual
        umin = POLICY['compliance']['uar']['min_pcs']      # UAR >= 5 pcs counts SP 3GB + SP Injection, SP0 / Zero excluded (owner, 20 Oct 2026)
        if s3[0] + spi_q >= umin:
            a['sp_uar5'] += 1
        if s3[0] >= umin:
            a['sp_uar5_ns'] += 1                           # same without injection (app switch "Tanpa Injection")
        if spi_q > 0:
            a['spi_out'] += 1
        tot_m = sal_m + sp_v + vc_m                   # OSA value = SP + voucher + saldo Mobo sell-in value
        tot_f = sal_f + g('SP', 5) + vc_f
        a['osa_all'] += tot_m; a['sep_all'] += tot_f
        if tot_m >= qmin:                             # OSA productive outlet this month
            a['osa_out'] += 1
            a['osa_amt'] += tot_m
        if tot_f >= qmin:                             # same rule on September full month: proxy target
            a['sep_osa_out'] += 1
            a['sep_osa_amt'] += tot_f

    # master outlets with Saldo Mobo but no MOBII row at all (not in the penjualan feed): they still count for OSA (saldo only, capped)
    sal_only = 0
    for _ok, _raw in SAL.items():
        if _ok in sal_seen:
            continue
        _k = outlet_dse.get(_ok)
        if _k not in roster:
            continue
        a = acc[_k]; _v = min(_raw, _CAP)
        a['saldo_mobo'] = a.get('saldo_mobo', 0) + _raw
        a['osa_all'] += _v
        if _v >= qmin:
            a['osa_out'] += 1; a['osa_amt'] += _v
        if _raw > 150_000_000:
            sal_capped.append((_ok, _k, _raw))
        sal_only += 1

    # ---- visits per person -> master DSE (by normalised name, else by login code)
    vis = {}
    dup = 0
    for d in vf['dses']:
        if 'LOGIN_SEMENTARA' in (d.get('flags') or []):      # a temporary login kept apart from the DSEs (owner, 21 Oct 2026): not merged into a DSE
            continue
        k = norm(d.get('dse_name'))
        if k not in roster:
            k = None
            for l in d.get('logins') or []:
                code = norm(str(l).split(':', 1)[-1])
                if code in code_to_key:
                    k = code_to_key[code]
                    break
        if not k:
            continue
        if k in vis:
            dup += 1
        v = vis.setdefault(k, {'planned': 0, 'actual': 0, 'prod': 0, 'adhoc': 0, 'person': d.get('person_id')})
        # owner 26 Nov 2026: visits and Effective Call are counted on UNIQUE outlets (entity-day: a Hybrid outlet visited under IM3 and 3ID is one visit), so the
        # denominator (visited outlets) and the numerator (productive outlets) are on the same basis; stop counts stay as stops_*; fall back to stops for feeds without entity fields
        ent = d.get('entity_planned') is not None
        v['planned'] += num(d.get('entity_planned') if ent else d.get('planned_visits')); v['actual'] += num(d.get('entity_actual') if ent else d.get('actual_visits'))
        v['prod'] += num(d.get('entity_productive') if ent else d.get('productive_visits')); v['adhoc'] += num(d.get('entity_adhoc') if ent else d.get('adhoc_visits'))
        v['stops_planned'] = v.get('stops_planned', 0) + num(d.get('planned_visits')); v['stops_actual'] = v.get('stops_actual', 0) + num(d.get('actual_visits')); v['stops_prod'] = v.get('stops_prod', 0) + num(d.get('productive_visits'))

    # temporary logins with exactly one probable owner (owner decision 21 Oct 2026: the logins stay separate in PJP; the target row follows the owner)
    SEM_OWNER = {}
    _sp = os.path.join(ROOT, 'data', 'catalogues', 'dse_login_sementara.csv')
    if os.path.exists(_sp):
        with open(_sp, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                if r.get('dugaan_pemilik') and '/' not in r['dugaan_pemilik']:
                    SEM_OWNER[norm(r['login'])] = norm(r['dugaan_pemilik'])

    # ---- optional official targets / class
    given = {}
    if os.path.exists(TARGETS):
        with open(TARGETS, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                given[norm(r.get('dse_name'))] = r

    # ---- official target setting (scripts/build_target_feed.py): OSA Rp and Sell-In SP pcs per DSE
    tgt = {}
    tgt_orphans, tgt_rows, tgt_via_login = [], 0, []                  # target rows that cannot be placed on a roster DSE
    TF = os.path.join(ROOT, 'data', 'processed', 'target_feed.json')
    if os.path.exists(TF):
        for d in json.load(open(TF, encoding='utf-8'))['dses']:
            tgt_rows += 1
            k = code_to_key.get(norm(d['id'])) or code_to_key.get(norm(d['id3']))
            if not k:                             # by name only inside the same MC: a name can reappear on another person elsewhere (ALFIAN FARDIANSYAH, SUSANTO; 16 Dec 2026)
                k = norm(d['n'])
                if k in roster and d['mc'] not in roster[k]['mc']:
                    k = ''
            if k not in roster:
                # a temporary login (data/catalogues/dse_login_sementara.csv) is a target row whose DSE is not in the outlet master under that login:
                # the target goes to the owner named there (when there is exactly one), so the region target stays whole; flagged in the audit
                ow = SEM_OWNER.get(norm(d['id'])) or SEM_OWNER.get(norm(d['id3']))
                if ow and ow in roster:
                    k = ow
                    tgt_via_login.append({'login': d['id'], 'owner': roster[ow]['name'], 'sp': d['sp'][2], 'osa': d['osa'][2]})
            if k not in roster:
                tgt_orphans.append({'id': d['id'], 'n': d['n'], 'mc': d['mc'], 'sp': d['sp'][2], 'osa': d['osa'][2]})
            if k in roster:
                if k in tgt:                          # two target rows share one roster key (same DSE name): add them up
                    for fld in ('sp', 'osa', 'ga'):
                        tgt[k][fld] = [a + b for a, b in zip(tgt[k].get(fld) or [0, 0, 0], d.get(fld) or [0, 0, 0])]
                else:
                    tgt[k] = {**d, 'sp': list(d['sp']), 'osa': list(d['osa']), 'ga': list(d.get('ga') or [0, 0, 0])}

    # December 2026 rotation (owner request 15 Dec 2026; docs/assessments/dse_mapping_dec11_assessment.md): the target rows of DSE who left the roster (orphans) are inherited by the roster DSE
    # of the same MC that have no target row (the new logins), shared equally, so the region target stays whole until the December targets are issued (the November file is carried forward)
    tgt_seat = []
    if tgt_orphans:
        _free = defaultdict(list)
        for k_, e_ in roster.items():
            if k_ not in tgt:
                _free[max(e_['mc'], key=e_['mc'].get)].append(k_)
        _pool = defaultdict(list)
        for o_ in tgt_orphans:
            _pool[o_['mc']].append(o_)
        _src = {x['id']: x for x in json.load(open(TF, encoding='utf-8'))['dses']}   # by login id: several target rows have no name, a name lookup gave them another row's values
        for mc_, os_ in _pool.items():
            ks_ = _free.get(mc_) or []
            if not ks_:
                continue
            for o_ in os_:
                d_ = _src[o_['id']]
                for k_ in ks_:
                    sh_ = 1.0 / len(ks_)
                    cur_ = tgt.get(k_)
                    part_ = {**d_, 'sp': [x * sh_ for x in d_['sp']], 'osa': [x * sh_ for x in d_['osa']], 'ga': [x * sh_ for x in (d_.get('ga') or [0, 0, 0])]}
                    if cur_:
                        for fld in ('sp', 'osa', 'ga'):
                            cur_[fld] = [a_ + b_ for a_, b_ in zip(cur_[fld], part_[fld])]
                    else:
                        tgt[k_] = part_
                tgt_seat.append({'ga': (d_.get('ga') or [0, 0, 0])[2], 'from': o_['n'], 'mc': mc_, 'to': [roster[k_]['name'] for k_ in ks_], 'sp': o_['sp'], 'osa': o_['osa']})
        tgt_orphans = [o_ for o_ in tgt_orphans if not _free.get(o_['mc'])]
    rows = []
    for k, e in roster.items():
        br = max(e['br'], key=e['br'].get)
        mc = max(e['mc'], key=e['mc'].get)
        a = acc[k]
        v = vis.get(k)
        cls = 'R' if br in RURAL_BRANCHES else 'U'
        gt = given.get(k)
        tgt_src = 'proxy'
        osa_tgt = a['sep_osa_amt']
        if gt:
            try:
                if gt.get('osa_target_rp') not in (None, ''):
                    osa_tgt = float(gt['osa_target_rp']); tgt_src = 'file'
            except ValueError:
                pass
            if (gt.get('class') or '').strip().upper() in ('U', 'R'):
                cls = gt['class'].strip().upper()
        t = tgt.get(k)
        if t:
            osa_tgt = t['osa'][2]; tgt_src = 'official'
        rows.append({
            'n': re.sub(r'\.0$', '', str(e['name']).strip()), 'k': k, 'br': br, 'mc': mc, 'dso': e['dso'], 'hoa': e['hoa'], 'cls': cls, 'assigned': e['assigned'],
            'saldo_mtd': round(a['saldo_mtd']), 'saldo_mobo': round(a.get('saldo_mobo', 0)), 'saldo_lmtd': round(a['saldo_lmtd']), 'osa_amt': round(a['osa_amt']), 'osa_all': round(a['osa_all']), 'osa_out': a['osa_out'],
            'osa_tgt': round(osa_tgt), 'osa_tgt_all': round(a['sep_all']), 'osa_tgt_src': tgt_src,
            'sp_tgt': t['sp'][2] if t else None, 'sp_tgt_im3': t['sp'][0] if t else None, 'sp_tgt_3id': t['sp'][1] if t else None, 'osa_tgt_im3': t['osa'][0] if t else None, 'osa_tgt_3id': t['osa'][1] if t else None, 'ga_tgt': [round(x, 2) for x in t['ga']] if t and any(t.get('ga') or []) else None,
            'sp_pcs': round(a['sp_pcs']), 'sp_amt': round(a['sp_amt']), 'sp_lpcs': round(a['sp_lpcs']), 'sp_sep': round(a['sp_sep_pcs']),
            'sp_uar5': a['sp_uar5'], 'sp_uar5_ns': a['sp_uar5_ns'], 'sp_out': a['sp_out'], 'sp3_pcs': round(a['sp3_pcs']), 'sp3_lpcs': round(a['sp3_lpcs']), 'sp3_sep': round(a['sp3_sep']), 'sp3_out': a['sp3_out'], 'sp0_pcs': round(a['sp0_pcs']), 'spx_pcs': round(a['spx_pcs']), 'spb': {b_: [round(x) for x in v_] for b_, v_ in a['spb'].items()}, 'spi_pcs': round(a['spi_pcs']), 'spi_amt': round(a['spi_amt']), 'spi_out': a['spi_out'], 'spi_lpcs': round(a['spi_lpcs']), 'spi_sep': round(a['spi_sep']),
            'planned': v['planned'] if v else 0, 'actual': v['actual'] if v else 0, 'prod': v['prod'] if v else 0, 'adhoc': v['adhoc'] if v else 0, 'stops_planned': v.get('stops_planned', 0) if v else 0, 'stops_actual': v.get('stops_actual', 0) if v else 0, 'stops_prod': v.get('stops_prod', 0) if v else 0, 'vis': bool(v), 'pid': v['person'] if v else None,
        })
    rows.sort(key=lambda r: (r['br'], r['mc'], r['n'].upper()))

    feed = {
        'metadata': {
            'osa_saldo': {'basis': 'Saldo Mobo (MOBO_SALMO) per master outlet of the DSE, all sources incl. admin / Anna; capped per outlet only when cap_rp is set', 'cap_rp': OSA_SALDO_CAP_RP, 'demand_cut_day': SAL_CUT,
                          'available': bool(SAL), 'saldo_mobo_total': round(sum(r['saldo_mobo'] for r in rows)), 'saldo_mobii_total': round(sum(r['saldo_mtd'] for r in rows)),
                          'outlets_without_mobii_row': sal_only,
                          'large_outlets_over_150jt': [{'outlet': a_[0], 'dse': a_[1], 'saldo_mobo': round(a_[2])} for a_ in sorted(sal_capped, key=lambda x: -x[2])]},
            'generated_at': datetime.now().isoformat(timespec='seconds'),
            'period': 'MTD %s %s' % (['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'][int(str(M['cut'])[5:7]) - 1], str(M['cut'])[:4]), 'cut_day': M['cut_day'], 'cut': M['cut'], 'month_days': M.get('mtd_month_days', 31),
            'visits_cut_day': len((vf.get('metadata') or {}).get('days') or []), 'visits_cut': ((vf.get('metadata') or {}).get('period_end')),
            'dses': len(rows), 'dses_with_visits': sum(1 for r in rows if r['vis']),
            'target_audit': {'target_rows': tgt_rows, 'placed': len(tgt), 'orphan_rows': tgt_orphans, 'placed_via_temporary_login': tgt_via_login, 'roster_without_official_target': [r['n'] for r in rows if r['osa_tgt_src'] != 'official']}, 'sources': {
                'sellin': 'data/processed/penjualan_feed.json (DAILY_DATA_MOBII)', 'visits': 'website/data/dse_visits_feed.js',
                'master': 'website/data/territory_feed.json', 'targets': ('official: data/processed/target_feed.json (Target DSE Hybrid FINAL REBALANCING), %d DSEs' % len(tgt)) if tgt else ('file' if given else 'proxy: September actual per DSE (no data/catalogues/dse_kpi_targets.csv)')},
            'rules': {
                'osa_amount': 'value (Rp) of SP + voucher (isi and blank) + Saldo Mobo (MOBO_SALMO, every source, capped per outlet; MOBII transfer when the demand feed is missing) of DSE-mapped outlets whose combined value reaches Rp 300K in the period (GAPLOK OSA productivity rule); toggle: all outlets',
                'osa_target': 'official individual OSA target (IOH = IM3 + 3ID, rebalanced) from the target workbook; proxy = September full month only where a DSE has no official target',
                'sp_target': 'official Sell-In SP target in pcs per DSE (rebalanced), prorated MTD in the app',
                'sp3_pcs': 'SP 3GB pcs sold in to DSE-mapped outlets = the SP KPI (SP Data Sell-In) together with spi_pcs (September baseline on the same basis: sp3_lpcs + spi_lpcs for LMTD, sp3_sep + spi_sep for the full month); SP Zero / 3ID KPK and empty-card bundles / FWA are in sp0_pcs and are not counted, other SP in spx_pcs', 'sp_pcs': 'SP pcs sold in (all brands, all SP products, memo) to DSE-mapped outlets; SP injection (digital, MOBO) is in spi_pcs / spi_amt / spi_out, MTD only; the app adds it to SP achievement (switch on by default)',
                'uar': 'DSE-mapped outlets with >= 5 SP pcs in the period',
                'effective_call': 'productive visits (executed visit with SP/VC qty > 0 or saldo >= Rp 75K; Hybrid outlet: IM3 + 3ID saldo combined, owner 13 Nov 2026) / executed visits incl. ad-hoc (owner 18 Nov 2026, from 1 Nov 2026; October close keeps planned); toggle: executed visits',
                'class': 'urban/rural by branch rule (KARAWANG, KAB BEKASI = rural) unless the targets file gives U|R',
            },
            'unmatched_penjualan_outlets': unmatched, 'duplicate_visit_rows': dup,
        },
        'policy': POLICY,
        'dses': rows,
    }
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(feed, f, ensure_ascii=False)
    with open(OUT_JS, 'w', encoding='utf-8') as f:
        f.write('/* DSE KPI feed (KPI DSE - Oct 2026), generated by scripts/build_dse_kpi_feed.py */\nwindow.DSE_KPI_FEED = ')
        json.dump(feed, f, ensure_ascii=False, separators=(',', ':'))
        f.write(';\n')
    with open(TEMPLATE, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['dse_name', 'osa_target_rp', 'class', 'branch', 'micro_cluster', 'note'])
        for r in rows:
            w.writerow([r['n'], r['osa_tgt'], r['cls'], r['br'], r['mc'], 'proxy = September actual; edit and save as dse_kpi_targets.csv'])

    tot = lambda key: sum(r[key] for r in rows)
    print(f"{len(rows)} DSEs | with visits {feed['metadata']['dses_with_visits']} | penjualan outlets not matched to a DSE: {unmatched} | duplicate visit rows: {dup}")
    print(f"sell-in cut {M['cut']} | visits cut day {feed['metadata']['visits_cut_day']}")
    print(f"Targets: {tgt_rows} workbook rows, {len(tgt)} placed on a roster DSE, {len(tgt_orphans)} orphan rows, {sum(1 for r in rows if r['osa_tgt_src'] != 'official')} roster DSEs without an official target")
    print(f"OSA amount {tot('osa_amt'):,.0f} (qualifying outlets {tot('osa_out'):,}) of SP+VC+saldo {tot('osa_all'):,.0f} | proxy target {tot('osa_tgt'):,.0f}")
    print(f"SP pcs {tot('sp_pcs'):,} | outlets with SP {tot('sp_out'):,} | UAR>=5 {tot('sp_uar5'):,} | class R {sum(1 for r in rows if r['cls']=='R')} U {sum(1 for r in rows if r['cls']=='U')}")
    print(f"visits: planned {tot('planned'):,} executed {tot('actual'):,} productive {tot('prod'):,}")
    top = sorted(rows, key=lambda r: -r['sp_pcs'])[:5]
    print('top SP pcs:', [(r['n'], r['sp_pcs'], r['sp_uar5']) for r in top])
    print(f"wrote {OUT_JS} ({os.path.getsize(OUT_JS)/1024:.0f} KB)")


if __name__ == '__main__':
    main()
