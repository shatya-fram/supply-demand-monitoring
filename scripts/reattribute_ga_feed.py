#!/usr/bin/env python3
"""Re-attribute the GA feed to the current territory master WITHOUT the MSISDN files (owner request 15 Dec 2026; docs/assessments/dse_mapping_dec11_assessment.md).

The GA feed (data/processed/ga_feed.json, website/data/ga_feed.js) carries per outlet row the DSE, micro cluster, branch, kecamatan, site and segment of the master at the time it was
built from raw/GA (build_ga_feed_month.py). When the DSE mapping changes while the GA files are not delivered (15 Dec 2026: December MSISDN files missing, GA at D9), the quantities stay and
only the attributes are refreshed here from website/data/territory_feed.json, with the rules of build_ga_feed_month.py: DSE = master DSE or UNASSIGNED, segment PJP = has a DSE, else NON;
an outside-master row (t = G) whose id is now in the master becomes a master row (t = M, key of the master outlet). Run after apply_final_dse_mapping.py, before build_kro_feed.py;
a normal GA build (build_ga_feed.py with the new files) makes this step unnecessary and overwrites it.
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT_JSON, OUT_JS = 'data/processed/ga_feed.json', 'website/data/ga_feed.js'


def nid(x):
    x = str(x if x is not None else '').strip()
    return x.lstrip('0') if x.isdigit() else x


def main():
    terr = json.load(open('website/data/territory_feed.json', encoding='utf-8'))['outlets']
    by_key = {o['outlet_key']: o for o in terr}
    by_id = {}
    for o in terr:
        for b, f in (('IM3', 'outlet_id_im3'), ('3ID', 'outlet_id_3id')):
            i = nid(o.get(f))
            if i:
                by_id.setdefault((b, i), o)
    d = json.load(open(OUT_JSON, encoding='utf-8'))
    ch = Counter()
    for r in d['outlets']:
        m = by_key.get(r['k']) if r['t'] == 'M' else None
        if m is None:
            m = by_id.get((r['b'], nid(r['i'])))      # the key of a master outlet can change with a new hierarchy: the id finds it
        if m is None:
            if r['t'] == 'M':                          # the outlet is no longer in the master: no DSE (non-PJP), the row stays
                r.update({'dse': 'UNASSIGNED', 'sg': 'NON'}); ch['master_without_match'] += 1
            continue
        if r['t'] != 'M':
            r['t'] = 'M'; r.pop('lk', None); ch['outside_to_master'] += 1
        if r['k'] != m['outlet_key']:
            r['k'] = m['outlet_key']; ch['key'] += 1      # the key of the master outlet (it can change with a new hierarchy)
        dse = (m.get('dse_name') or '').strip() or 'UNASSIGNED'
        new = {'mc': m['micro_cluster'], 'br': m['branch'], 'dse': dse, 'sg': 'PJP' if dse != 'UNASSIGNED' else 'NON', 'kec': m.get('kecamatan') or r.get('kec', ''), 'site': m.get('site_name') or r.get('site', '')}
        for k_, v in new.items():
            if r.get(k_) != v:
                ch[k_] += 1
            r[k_] = v
        if not r.get('n'):
            r['n'] = m.get('outlet_name') or ''
    d['metadata']['reattributed'] = {'at': __import__('datetime').datetime.now().isoformat(timespec='seconds'), 'source': 'website/data/territory_feed.json', 'changes': dict(ch)}
    d['outlets'].sort(key=lambda r: (r['br'], r['mc'], r['dse'], r['k'], r['b']))
    txt = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    json.dump(d, open(OUT_JSON, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    old = open(OUT_JS, encoding='utf-8').read().split('\n')
    head = old[0]; tail = [x for x in old[1:] if x.strip().startswith('if (typeof window')]
    with open(OUT_JS, 'w', encoding='utf-8') as f:
        f.write(head + '\nvar GA_FEED = ' + txt + ';\n' + (tail[0] if tail else "if (typeof window !== 'undefined') window.GA_FEED = GA_FEED;") + '\n')
    print('GA feed re-attributed:', dict(ch))


if __name__ == '__main__':
    main()
