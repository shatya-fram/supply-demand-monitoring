"""DSE names per login from the monthly catalogue (owner, 16 Dec 2026; docs/assessments/catalogue_202612_assessment.md).

raw/Catalogue/CATALAGUE_INNER_<YYYYMM>.xlsb, sheet DSE -> data/catalogues/dse_names.csv (governed; builders read the CSV).
A name that is only spelled differently keeps the spelling of the system (one person stays one person); a login whose name is a
different person is flagged `pindah_dari` = the previous name; DSE targets keep following the login (the seat)."""
import csv, difflib, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, 'data', 'catalogues', 'dse_names.csv')
COMMON = {'MUHAMMAD', 'MUHAMAD', 'MOHAMMAD', 'AHMAD', 'ACHMAD'}


def norm(v):
    v = str(v if v is not None else '').strip().upper()
    return v[:-2] if v.endswith('.0') else v


def same_person(a, b):
    a, b = ' '.join(norm(a).split()), ' '.join(norm(b).split())
    ta, tb = ({t for t in x.split() if len(t) >= 4} - COMMON for x in (a, b))
    return a == b or bool(ta & tb) or difflib.SequenceMatcher(None, a, b).ratio() >= 0.8


def load():
    """{login: row} of dse_names.csv; {} when no catalogue has been read yet."""
    out = {}
    if os.path.exists(CSV):
        for r in csv.DictReader(open(CSV, encoding='utf-8')):
            for k in ('login_im3', 'login_3id'):
                if r[k]:
                    out[r[k]] = r
    return out


def build(previous_name_of):
    """Read the newest monthly catalogue and write dse_names.csv; previous_name_of(login) -> name the system used before (or '')."""
    files = sorted(f for f in glob.glob(os.path.join(ROOT, 'raw', 'Catalogue', 'CATALAGUE_INNER_*.xlsb')) if re.search(r'CATALAGUE_INNER_\d{6}\.xlsb$', f))
    if not files:
        return None
    from xlsb_reader import read_sheets
    rows = read_sheets(files[-1], {'DSE'})['DSE']
    hi = next(i for i, r in enumerate(rows) if 'DSE NAME' in r.values())
    col = {str(v).strip(): k for k, v in rows[hi].items()}
    before = load()
    out = []
    for r in rows[hi + 1:]:
        li, l3 = norm(r.get(col['USERNAME IM3'])), norm(r.get(col['USERNAME 3ID']))
        name = ' '.join(str(r.get(col['DSE NAME']) or '').split())
        if not li or not name:
            continue
        prev = previous_name_of(li) or previous_name_of(l3) or ''
        old = before.get(li) or {}
        moved = old.get('pindah_dari', '')
        if prev and prev.upper() not in (li, l3):
            if same_person(prev, name):
                name = prev
            else:
                moved = prev
        out.append({'login_im3': li, 'login_3id': l3, 'dse_name': name, 'micro_cluster': norm(r.get(col['MICRO CLUSTER'])), 'pindah_dari': moved})
    with open(CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, ['login_im3', 'login_3id', 'dse_name', 'micro_cluster', 'pindah_dari'])
        w.writeheader(); w.writerows(out)
    return os.path.basename(files[-1])
