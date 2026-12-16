#!/usr/bin/env python3
"""Master Hierarchy workbook (raw/Catalogue/Update_Master_Hierarchy_<date>.xlsb, owner 10 Nov 2026) -> data/catalogues/master_hierarchy_<YYYYMM>/.

Sheets read: IM3 and 3ID (one row per outlet: branch, sub area, MPC, micro cluster, CSO code = DSE, outlet code / name / category, lat / long, partner territory, kecamatan),
dual_brand (IM3 <-> 3ID pairs with the CSO of both sides), DSE (272 DSE: userid IM3 / 3ID, dual / single counts).
Phone number columns (CSM / CSO mobile numbers) are personal data and are NOT written (owner, 10 Nov 2026).

Outputs (no phone columns):
  outlet_hierarchy.csv   brand, outlet_id, outlet_name, cso_code, branch, sub_area, micro_cluster, mpc_name, mpc_code, partner_territory, kecamatan, category, lat, long, org_group, dual_check, dup_count, primary
  dual_pairs.csv         id_im3, id_3id, cso_im3, cso_3id, check, im3_pairs, id3_pairs   (id3_pairs > 1 = a 3ID id used by several IM3 ids)
  dse_sheet.csv          branch, micro_cluster, partner_territory, login_im3, login_3id, dse_name (from the DSE catalogue by login, else DSE BARU <login>), dual, single_im3, single_3id, total, pct_dual
  report.json            counts
Consumed by scripts/apply_final_dse_mapping.py (overlay_hierarchy).  Run:  python3 scripts/build_master_hierarchy.py

Flat outlet feed (owner, 24 Nov 2026; docs/assessments/master_hierarchy_18nov_assessment.md): raw/Catalogue/Master_Hierarchy_<YYYYMMDD>.xlsb (one sheet, one row per outlet and brand, CSO code, micro cluster,
Outlet_category, coordinates) is applied as an OVERLAY on the workbook above when it is newer: CSO, MC, branch, category and coordinates of existing outlets are replaced, outlets of the feed that the
workbook lacks are added, outlets missing from the feed are dropped (flag HILANG_DARI_HIERARKI downstream). The pairing (dual_brand) and the DSE roster (DSE sheet) still come from the workbook, completed by
the numeric logins of data/catalogues/dse_target_202611.csv (userid_im3_file / userid_3id_file) that the DSE sheet lacks. 3ID outlet codes of the feed are zero padded: they are written without leading zeros.

December mapping (owner, 15 Dec 2026; docs/assessments/dse_mapping_dec11_assessment.md): raw/Catalogue/mapping_outlet_to_dse_feedback_<date>.xlsb (one row per outlet, IM3 / 3ID id,
Remark Outlet, DSE IM3 / 3ID Final, partner, micro cluster, branch, PJP_DESEMBER) is applied LAST: DSE code (CSO), MC, branch and partner of every outlet in the file are replaced, an outlet
that the previous layers lack is added, an outlet that has a DSE in the previous layers and is not in the file loses it (the file is the December PJP list: non-PJP downstream), the
pairing (dual_pairs.csv) is the Paired rows of the file and the DSE roster (dse_sheet.csv) is the login list of the file. A login that no catalogue knows is a NEW DSE named by its login
(the MOBI operator name; no name in the file), flag login_baru = 1; the new DSE are appended to data/catalogues/dse_master_hierarchy.csv by add_roster_rows().
"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsb_reader import read_sheets  # noqa: E402
import dse_names  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'data', 'catalogues')
RAW = os.path.join(ROOT, 'raw', 'Catalogue')


def nid(x):
    x = str(x if x is not None else '').strip()
    if x.endswith('.0'):
        x = x[:-2]
    return x.lstrip('0') if x.isdigit() else x


def ncode(x):
    x = str(x if x is not None else '').strip()
    return x[:-2] if x.endswith('.0') else x


def table(rows):
    h = rows[0]
    out = []
    for r in rows[1:]:
        d = {}
        for k in sorted(h):
            nm = str(h[k]).strip()
            if nm in d:
                nm += '_2'
            d[nm] = r.get(k, '')
        out.append(d)
    return out


def find_workbook():
    c = sorted(glob.glob(os.path.join(RAW, 'Update_Master_Hierarchy*.xlsb')), key=os.path.getmtime)
    if not c:
        sys.exit('no raw/Catalogue/Update_Master_Hierarchy*.xlsb found')
    return c[-1]


def coord_ok(la, lo):
    try:
        la, lo = float(la), float(lo)
    except (TypeError, ValueError):
        return False
    return -7.3 < la < -5.8 and 106.3 < lo < 107.9


def find_flat_feed(workbook):
    c = sorted(glob.glob(os.path.join(RAW, 'Master_Hierarchy_*.xlsb')), key=os.path.getmtime)
    return c[-1] if c and os.path.getmtime(c[-1]) > os.path.getmtime(workbook) else None


def overlay_flat_feed(rows, path, rep):
    """rows = outlet_hierarchy rows of the workbook (list of lists, schema of outlet_hierarchy.csv); returns the rows after the flat feed of `path`."""
    S = read_sheets(path)
    name = next((n for n, r in S.items() if r and len(r) > 100), None)
    if not name:
        sys.exit('flat hierarchy feed %s has no data sheet' % path)
    T = table(S[name])
    score = lambda r: (bool(ncode(r['CSO Code'])) * 2 + coord_ok(r['LATITUDE'], r['LONGITUDE']))
    best = {}
    for r in T:
        b = str(r['Brand']).strip()
        if b not in ('IM3', '3ID'):
            continue
        k = (b, nid(r['Outlet Code']))
        if k[1] and (k not in best or score(r) > score(best[k])):
            best[k] = r
    cur = {(r[0], r[1]): r for r in rows if r[17] == 1}
    out, seen = [], set()
    ch = {'cso': 0, 'mc': 0, 'category': 0, 'cso_lost': 0, 'cso_gained': 0}
    for r in rows:
        k = (r[0], r[1])
        if k not in best:
            rep['flat_removed'] = rep.get('flat_removed', 0) + (1 if r[17] == 1 else 0)
            continue
        if r[17] == 1:
            f = best[k]; seen.add(k)
            new = [r[0], r[1], str(f['Outlet Name']).strip(), ncode(f['CSO Code']), str(f['Branch Name']).strip(), str(f['Sub Area Name']).strip(), str(f['Micro Cluster Name']).strip(),
                   str(f['MPC Name']).strip(), str(f['MPC Short Code']).strip(), str(f['Partner Territory Name']).strip(), str(f['Kecamatan Name']).strip(), str(f['Outlet_category']).strip(),
                   f['LATITUDE'] if coord_ok(f['LATITUDE'], f['LONGITUDE']) else r[12], f['LONGITUDE'] if coord_ok(f['LATITUDE'], f['LONGITUDE']) else r[13],
                   str(f['Organisation Group']).strip(), r[15], r[16], 1]
            if new[3] != r[3]:
                ch['cso'] += 1; ch['cso_lost'] += bool(r[3]) and not new[3]; ch['cso_gained'] += (not r[3]) and bool(new[3])
            ch['mc'] += new[6] != r[6]; ch['category'] += new[11] != r[11]
            out.append(new)
        else:
            out.append(r)
    added = 0
    for k, f in best.items():
        if k in cur:
            continue
        out.append([k[0], k[1], str(f['Outlet Name']).strip(), ncode(f['CSO Code']), str(f['Branch Name']).strip(), str(f['Sub Area Name']).strip(), str(f['Micro Cluster Name']).strip(),
                    str(f['MPC Name']).strip(), str(f['MPC Short Code']).strip(), str(f['Partner Territory Name']).strip(), str(f['Kecamatan Name']).strip(), str(f['Outlet_category']).strip(),
                    f['LATITUDE'] if coord_ok(f['LATITUDE'], f['LONGITUDE']) else '', f['LONGITUDE'] if coord_ok(f['LATITUDE'], f['LONGITUDE']) else '',
                    str(f['Organisation Group']).strip(), '', 1, 1])
        added += 1
    rep.update({'flat_feed': os.path.basename(path), 'flat_feed_outlets': len(best), 'flat_added': added, 'flat_changes': ch})
    return out


def find_dse_feedback(newer_than):
    c = sorted(glob.glob(os.path.join(RAW, 'mapping_outlet_to_dse_feedback*.xlsb')), key=os.path.getmtime)
    return c[-1] if c and os.path.getmtime(c[-1]) > os.path.getmtime(newer_than) else None


def read_dse_feedback(path):
    """Rows of the December mapping: dicts brand-neutral; a DSE code '0' = none. First row wins for an id that appears twice, preferring a row that has a DSE."""
    S = read_sheets(path)
    name = next((n for n, r in S.items() if r and len(r) > 100), None)
    if not name:
        sys.exit('DSE mapping feedback %s has no data sheet' % path)
    T = table(S[name])
    out = []
    for r in T:
        g = lambda k: ncode(r.get(k, ''))
        li, l3 = g('DSE IM3 Final'), g('DSE 3ID Final')
        out.append({'im3': nid(r.get('Outlet ID IM3', '')), 'id3': nid(r.get('Outlet ID 3ID', '')), 'remark': g('Remark Outlet'), 'li': '' if li in ('0', '0.0') else li,
                    'l3': '' if l3 in ('0', '0.0') else l3, 'pt': g('PARTNER_TERRITORY'), 'mc': g('MICRO CLUSTER'), 'br': g('BRANCH')})
    return out


def overlay_dse_feedback(rows, fb, rep):
    """rows = outlet_hierarchy rows (schema of outlet_hierarchy.csv); returns them after the December mapping."""
    F = {}
    for r in fb:
        for brand, i, c in (('IM3', r['im3'], r['li']), ('3ID', r['id3'], r['l3'])):
            if not i:
                continue
            k = (brand, i)
            if k not in F or (c and not F[k]['cso']):
                F[k] = {'cso': c, 'br': r['br'], 'mc': r['mc'], 'pt': r['pt']}
    ch = {'cso_changed': 0, 'cso_gained': 0, 'cso_lost_not_in_file': 0, 'mc_changed': 0}
    out, seen = [], set()
    for r in rows:
        k = (r[0], r[1])
        if r[17] == 1 and k in F:
            f = F[k]; seen.add(k)
            new = list(r); new[3], new[4], new[6], new[9] = f['cso'], f['br'] or r[4], f['mc'] or r[6], f['pt'] or r[9]
            if new[3] != r[3]:
                ch['cso_changed'] += 1; ch['cso_gained'] += (not r[3]) and bool(new[3])
            ch['mc_changed'] += new[6] != r[6]
            out.append(new)
        elif r[17] == 1 and r[3]:
            new = list(r); new[3] = ''; ch['cso_lost_not_in_file'] += 1; out.append(new)
        else:
            out.append(r)
    added = 0
    for k, f in F.items():
        if k in seen or any(x[0] == k[0] and x[1] == k[1] for x in ()):
            continue
        if k not in {(x[0], x[1]) for x in rows if x[17] == 1}:
            out.append([k[0], k[1], '', f['cso'], f['br'], '', f['mc'], '', '', f['pt'], '', '', '', '', '', '', 1, 1]); added += 1
    rep.update({'dse_feedback_outlets': len(F), 'dse_feedback_added': added, 'dse_feedback_changes': ch})
    return out


def feedback_pairs(fb):
    """Paired rows of the December mapping as (id_im3, id_3id, cso_im3, cso_3id, check); check = '1' when both sides have the same DSE (3ID login = IM3 login + 3ID)."""
    out = []
    for r in fb:
        if r['im3'] and r['id3']:
            same = bool(r['li']) and (r['l3'] == r['li'] + '3ID' or r['l3'] == r['li'])
            out.append((r['im3'], r['id3'], r['li'], r['l3'], '1' if same else ''))
    # one 3ID per IM3 as one IM3 per 3ID (owner rule 10 Nov 2026): an IM3 id paired with several 3ID ids keeps the pair with the same DSE on both sides, then the lowest 3ID id; the others
    # become single 3ID outlets (their DSE is kept by overlay_dse_feedback); 24 IM3 ids and 25 3ID ids of the 11 Dec file sit on two rows
    by_i = {}
    for t in out:
        by_i.setdefault(t[0], []).append(t)
    keep = []
    for i, ts in by_i.items():
        keep.append(sorted(ts, key=lambda t: (t[4] != '1', t[1]))[0])
    return keep


def feedback_roster(fb):
    """DSE rows of the December mapping in the schema of the DSE sheet (one row per IM3 / 3ID login pair of an MC)."""
    g = {}
    for r in fb:
        li, l3 = r['li'], r['l3']
        if not (li or l3):
            continue
        k = (li, l3, r['mc'])
        x = g.setdefault(k, {'Branch Name': r['br'], 'Micro Cluster Name': r['mc'], 'Partner Territory Name': r['pt'], 'USERID_IM3': li, 'USERID_3ID': l3, 'dual': 0, 'si': 0, 's3': 0})
        if r['im3'] and r['id3']:
            x['dual'] += 1
        elif r['im3']:
            x['si'] += 1
        else:
            x['s3'] += 1
    out = []
    for x in g.values():
        tot = x['dual'] + x['si'] + x['s3']
        out.append({**{k: x[k] for k in ('Branch Name', 'Micro Cluster Name', 'Partner Territory Name', 'USERID_IM3', 'USERID_3ID')}, 'DUAL BRAND_2': x['dual'], 'SINGLE IM3': x['si'], 'SINGLE 3ID': x['s3'],
                    'TOTAL': tot, '% ACH DUAL BRAND': round(x['dual'] / tot, 4) if tot else 0})
    return out


def sync_roster_names():
    """dse_master_hierarchy.csv follows dse_names.csv: a row named by its login (or whose login now belongs to somebody else) takes the catalogue name; a person who received a login
    of a DSE that keeps their own roster row (November target-file alias) is appended as a new DSE. Rows are never removed, so person ids stay. Idempotent."""
    rp = os.path.join(CAT, 'dse_master_hierarchy.csv')
    with open(rp, encoding='utf-8', newline='') as f:
        eol = '\r\n' if f.readline().endswith('\r\n') else '\n'
        f.seek(0)
        rd = csv.DictReader(f); fields = rd.fieldnames; rows = list(rd)
    names = dse_names.load()
    ren, added, done = [], [], set()
    for r in rows:
        for lg in (dse_names.norm(r['dse_id_im3']), dse_names.norm(r['dse_id_3id'])):
            n = names.get(lg)
            if n and lg:
                done.add(n['login_im3'])
                if r['nama_dse'] != n['dse_name'] and (dse_names.norm(r['nama_dse']) == lg or not dse_names.same_person(r['nama_dse'], n['dse_name'])):
                    ren.append((r['nama_dse'], n['dse_name'])); r['nama_dse'] = n['dse_name']
                break
    by_mc = {r['micro_cluster']: r for r in rows}
    for n in {n['login_im3']: n for n in names.values()}.values():
        if n['login_im3'] in done or not n['pindah_dari']:
            continue
        t = by_mc.get(n['micro_cluster'], {})
        rows.append({**{k: '' for k in fields}, 'region': 'INNER JAKARTA', 'branch': t.get('branch', ''), 'nama_hoa': t.get('nama_hoa', ''), 'micro_cluster': n['micro_cluster'],
                     'nama_dso': t.get('nama_dso', ''), 'nama_dse': n['dse_name'], 'dse_id_im3': n['login_im3'], 'dse_id_3id': n['login_3id']})
        added.append(n['dse_name'])
    if ren or added:
        with open(rp, 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fields, lineterminator=eol); w.writeheader(); w.writerows(rows)
    return {'renamed': ren, 'added': added}


def add_roster_rows(out_dir):
    """New DSE of dse_sheet.csv (login_baru = 1 and named by the login) -> appended to data/catalogues/dse_master_hierarchy.csv (idempotent), so the visits feed, DSE catalogue and KPI feed see them as DSE."""
    rp = os.path.join(CAT, 'dse_master_hierarchy.csv')
    if not os.path.exists(rp):
        return 0
    rows = list(csv.DictReader(open(rp, encoding='utf-8')))
    have = {r['dse_id_im3'].strip().upper() for r in rows} | {r['dse_id_3id'].strip().upper() for r in rows}
    hoa, dso = {}, {}
    for r in rows:
        hoa.setdefault(r['micro_cluster'], r['nama_hoa']); dso.setdefault(r['micro_cluster'], r['nama_dso'])
    n = 0
    with open(rp, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        for r in csv.DictReader(open(os.path.join(out_dir, 'dse_sheet.csv'), encoding='utf-8')):
            li = r['login_im3'].strip()
            if r['login_baru'] != '1' or not li or li.upper() in have or r['dse_name'].strip().upper() != li.upper():
                continue
            br = 'BEKASI' if r['branch'] == 'KOTA BEKASI' else r['branch']
            w.writerow(['INNER JAKARTA', br, hoa.get(r['micro_cluster'], ''), r['micro_cluster'], dso.get(r['micro_cluster'], ''), li, '', li, r['login_3id'].strip(), '', '', '', '', ''])
            have.add(li.upper()); n += 1
    return n


def main():
    path = find_workbook()
    S = read_sheets(path)
    T = {n: table(r) for n, r in S.items() if r}
    ym = re.search(r'(\d{1,2})_([A-Za-z]+)_(\d{4})', os.path.basename(path))
    months = {'jan': '01', 'feb': '02', 'mar': '03', 'apr': '04', 'may': '05', 'mei': '05', 'jun': '06', 'jul': '07', 'aug': '08', 'agu': '08', 'sep': '09', 'oct': '10', 'okt': '10', 'nov': '11', 'dec': '12', 'des': '12'}
    tag = (ym.group(3) + months.get(ym.group(2)[:3].lower(), '00')) if ym else '202611'
    out = os.path.join(CAT, 'master_hierarchy_' + tag)
    os.makedirs(out, exist_ok=True)
    rep = {'workbook': os.path.basename(path)}
    rows = []
    for brand in ('IM3', '3ID'):
        recs = T[brand]
        cnt = Counter(nid(r['Outlet Code']) for r in recs)
        seen = set()
        # for a duplicated code the primary row = the one with a CSO and valid coordinates, else the first
        score = lambda r: (bool(ncode(r['CSO Code'])) * 2 + coord_ok(r['LATITUDE'], r['LONGITUDE']))
        best = {}
        for r in recs:
            k = nid(r['Outlet Code'])
            if k not in best or score(r) > score(best[k]):
                best[k] = r
        for r in recs:
            k = nid(r['Outlet Code'])
            br = str(r['Branch Name']).strip()
            rows.append([brand, k, str(r['Outlet Name']).strip(), ncode(r['CSO Code']), br, str(r['Sub Area Name']).strip(), str(r['Micro Cluster Name']).strip(), str(r['MPC Name']).strip(),
                         str(r['MPC Short Code']).strip(), str(r['Partner Territory Name']).strip(), str(r['Kecamatan Name']).strip(), str(r['Outlet_category']).strip(),
                         r['LATITUDE'] if coord_ok(r['LATITUDE'], r['LONGITUDE']) else '', r['LONGITUDE'] if coord_ok(r['LATITUDE'], r['LONGITUDE']) else '', str(r['Organisation Group']).strip(),
                         ncode(r['CHECK']), cnt[k], 1 if best[k] is r and k not in seen else 0])
            if best[k] is r:
                seen.add(k)
        rep['%s_rows' % brand] = len(recs)
        rep['%s_dup_codes' % brand] = sum(1 for v in cnt.values() if v > 1)
    flat = find_flat_feed(path)
    if flat:
        rows = overlay_flat_feed(rows, flat, rep)
    dfb_path = find_dse_feedback(flat or path)
    dfb = read_dse_feedback(dfb_path) if dfb_path else None
    if dfb:
        rows = overlay_dse_feedback(rows, dfb, rep)
        rep['dse_feedback'] = os.path.basename(dfb_path)
    with open(os.path.join(out, 'outlet_hierarchy.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['brand', 'outlet_id', 'outlet_name', 'cso_code', 'branch', 'sub_area', 'micro_cluster', 'mpc_name', 'mpc_code', 'partner_territory', 'kecamatan', 'category', 'lat', 'long', 'org_group', 'dual_check', 'dup_count', 'primary'])
        w.writerows(rows)
    # dual pairs
    pairs = feedback_pairs(dfb) if dfb else [(nid(r['Outlet Code']), nid(r['Outlet Code_2']), ncode(r['CSO Code']), ncode(r['cso_code']), ncode(r['CHECK'])) for r in T['dual_brand']]
    c_i, c_t = Counter(p[0] for p in pairs), Counter(p[1] for p in pairs)
    with open(os.path.join(out, 'dual_pairs.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['id_im3', 'id_3id', 'cso_im3', 'cso_3id', 'check', 'im3_pairs', 'id3_pairs'])
        for a, b, ca, cb, ck in pairs:
            w.writerow([a, b, ca, cb, ck, c_i[a], c_t[b]])
    rep['pairs'] = len(pairs)
    rep['pairs_check1'] = sum(1 for p in pairs if p[4] == '1')
    rep['id3_in_several_pairs'] = sum(1 for v in c_t.values() if v > 1)
    # DSE sheet with names
    names = {}
    for p in (os.path.join(CAT, 'dse_catalogue.csv'),):
        if os.path.exists(p):
            for r in csv.DictReader(open(p, encoding='utf-8')):
                for k in ('login_im3', 'login_3id', 'master_file_login_im3', 'master_file_login_3id'):
                    if r.get(k):
                        names[r[k].strip().upper()] = r['dse_name']
    for p in sorted(glob.glob(os.path.join(CAT, 'catalogue_[0-9]*', 'dse_logins.csv'))):
        for r in csv.DictReader(open(p, encoding='utf-8-sig')):
            for k in ('login_im3', 'login_3id'):
                if r.get(k):
                    names.setdefault(ncode(r[k]).upper(), r['dse_name'])
    tgt_p = os.path.join(CAT, 'dse_target_202611.csv')     # numeric logins of the November DSE target file name their DSE (owner 18 Nov 2026)
    if os.path.exists(tgt_p):
        for r in csv.DictReader(open(tgt_p, encoding='utf-8')):
            for k in ('userid_im3_file', 'userid_3id_file'):
                if r.get(k):
                    names.setdefault(ncode(r[k]).upper(), r['dse_name'])
    # monthly catalogue sheet DSE (owner, 16 Dec 2026): its names win over every earlier source (scripts/dse_names.py)
    prev_names = dict(names)
    rep['dse_names_file'] = dse_names.build(lambda lg: prev_names.get(lg, ''))
    for lg, r in dse_names.load().items():
        names[lg] = r['dse_name']
    new_logins, assumed = [], {}
    # persons of the DSE catalogue whose logins are no longer in the DSE sheet ("gone"); a new login in the same micro cluster is assumed to replace the single gone person there
    # (owner question 4 of 10 Nov 2026 is open: the assumption is flagged DSE_BARU_LOGIN and listed in report.json; edit dse_login_replacement.csv to override)
    sheet_logins = set()
    dse_rows = feedback_roster(dfb) if dfb else T['DSE']
    for r in dse_rows:
        sheet_logins.add(ncode(r['USERID_IM3']).upper()); sheet_logins.add(ncode(r['USERID_3ID']).upper())
    gone = defaultdict(list)
    cat_p = os.path.join(CAT, 'dse_catalogue.csv')
    if os.path.exists(cat_p):
        for r in csv.DictReader(open(cat_p, encoding='utf-8')):
            if r['login_im3'].strip().upper() not in sheet_logins and r['login_3id'].strip().upper() not in sheet_logins:
                gone[r['micro_cluster']].append(r['dse_name'])
    override = {}
    op = os.path.join(out, 'dse_login_replacement.csv')
    if os.path.exists(op):
        for r in csv.DictReader(open(op, encoding='utf-8')):
            override[ncode(r['login']).upper()] = r['dse_name']
    with open(os.path.join(out, 'dse_sheet.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['branch', 'micro_cluster', 'partner_territory', 'login_im3', 'login_3id', 'dse_name', 'dual', 'single_im3', 'single_3id', 'total', 'pct_dual', 'login_baru'])
        for r in dse_rows:
            li, l3 = ncode(r['USERID_IM3']), ncode(r['USERID_3ID'])
            if l3 in ('0', '0.0'):
                l3 = li + '3ID' if re.match(r'^\d+$', li) else ''     # the sheet leaves the 3ID login blank for new logins: it is the IM3 login + 3ID (the form used on the outlet rows)
            nm = names.get(li.upper()) or names.get(l3.upper())
            if not nm:
                cand = gone.get(r['Micro Cluster Name'], [])
                nm = override.get(li.upper()) or (li if dfb else (cand[0] if len(cand) == 1 else 'DSE BARU ' + li))     # December mapping: a new login is a new DSE named by its login (no assumed replacement)
                new_logins.append(li)
                assumed[li] = nm
            w.writerow([r['Branch Name'], r['Micro Cluster Name'], r['Partner Territory Name'], li, l3, nm, r['DUAL BRAND_2'], r['SINGLE IM3'], r['SINGLE 3ID'], r['TOTAL'], r['% ACH DUAL BRAND'], '1' if li in assumed else ''])
    # numeric logins of the DSE target file (userid_im3_file / userid_3id_file, owner 18 Nov 2026) that the DSE sheet lacks: aliases of the DSE the target file names (the flat feed uses them as CSO code)
    alias_p = os.path.join(CAT, 'dse_target_202611.csv')
    aliases = []
    if flat and os.path.exists(alias_p):
        have = {c.upper() for c in sheet_logins}
        with open(os.path.join(out, 'dse_sheet.csv'), 'a', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            for r in csv.DictReader(open(alias_p, encoding='utf-8')):
                li, l3 = ncode(r['userid_im3_file']), ncode(r['userid_3id_file'])
                miss = [c for c in (li, l3) if c and c.upper() not in have]
                if not miss:
                    continue
                whole = all(c.upper() not in have for c in (li, l3) if c)           # both logins unknown = a new login (flag DSE_BARU_LOGIN), else a second login of a known DSE
                w.writerow([r['branch'], r['micro_cluster'], r['partner_territory'], li, l3, r['dse_name'], '', '', '', '', '', '1' if whole else ''])
                have.update(c.upper() for c in miss); aliases.append([li, l3, r['dse_name']])
    rep['dse_alias_logins_from_target_file'] = aliases
    rep['dse_rows'] = len(T['DSE'])
    rep['dse_new_logins_without_name'] = new_logins
    rep['dse_new_login_assumed_replacement'] = assumed
    rep['outlets_with_cso'] = sum(1 for r in rows if r[3])
    if dfb:
        rep['roster_rows_added'] = add_roster_rows(out)
    rep['roster_names_synced'] = sync_roster_names()
    json.dump(rep, open(os.path.join(out, 'report.json'), 'w'), indent=2)
    print(os.path.relpath(out, ROOT), rep)


if __name__ == '__main__':
    main()
