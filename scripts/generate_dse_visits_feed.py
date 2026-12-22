#!/usr/bin/env python3
"""
generate_dse_visits_feed.py  ·  PJP (Permanent Journey Plan) execution feed

Aggregates the MOBI "Journey Plan Summary Detail Report" exports in
raw/MOBI VISIT DSE/ against the master catalogue (website/data/territory_feed.js
and data/catalogues/dse_master_hierarchy.csv) and writes
website/data/dse_visits_feed.js for the "DSE Visits & Beat Plans" view.

Data contract: docs/assessments/pjp_journey_plan_report.md

Grain and definitions
  * One PJP stop            = (brand, schedule date, BEATPLANID, ORG. ID).
                              The raw file has one row per activity (15–23 per stop).
  * Planned stops           = distinct PJP stops.
  * Executed stops (actual) = stops with at least one "Check In" / "Completed" row.
  * Productive stops        = executed stops whose "Sell In" row carries SP or VC quantity > 0, or whose
                              "Balance Transfer" row carries saldo >= Rp 75,000 (SALDO_MIN_RP; Hybrid outlets combine IM3 + 3ID, owner 13 Nov 2026). The older
                              status-only rule ("Sell In" or "Balance Transfer" = Completed) is kept as
                              "flow completed" because the app marks those steps Completed on nearly every
                              check-in (97%) regardless of whether anything was sold.
  * Target hit rate         = executed / planned.
  * Branch and MC           = taken from the MASTER catalogue through the raw MICRO CLUSTER
                              (raw BRANCH uses different names: KOTA BEKASI, SOUTH JAKARTA,
                              NORTH/SOUTH KARAWANG). Stops whose MC is not in the master
                              fall back to a branch alias, otherwise they are kept in an
                              explicit "OUTSIDE MASTER TERRITORY" bucket so totals reconcile.
  * DSE view                = per field operator (OPERATOR ID), folded to one person when the
                              IM3 and 3ID logins belong to the same master DSE.
  * Outlet / site inactivity= master outlets only, matched on SALDOMOBO ORG ID / ORG. ID.
Pure stdlib, no pandas. Run from the project root.
"""

import contextlib
import csv
import hashlib
import io
import json
import os
import re
import statistics
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import entity_map            # shared outlet entity resolver: a Hybrid outlet (IM3 + 3ID ids) is one entity (owner, 23 Oct 2026)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MASTER_PATH = "website/data/territory_feed.js"
DSE_MASTER_PATH = "data/catalogues/dse_master_hierarchy.csv"
SELLIN_PATH = "data/processed/sellin_feed.json"
OUTPUT_PATH = "website/data/dse_visits_feed.js"
VISIT_ZIP_RE = re.compile(r"^(3id|im3)_visit_dse_(\d{6})__(\d{2})_(\d{2})(?:_\d+)?\.(?:zip|csv)$", re.I)   # copy suffix allowed (im3_..._19_19_1.zip); exact copies are folded by md5, the PERIOD line of the content gives the days


PERIOD_RE = re.compile(r"PERIOD\s*->\s*(\d{2}-[A-Za-z]{3}-\d{4})\s+(\d{2}-[A-Za-z]{3}-\d{4})")


def content_period(path):
    """(first, last) schedule date named by the report's own 'PERIOD ->' line. The file NAME can be wrong
    (15 Oct 2026: `*__14_14.zip` held 15-Oct), so coverage is taken from the content, not the name."""
    try:
        with contextlib.ExitStack() as st:
            if path.lower().endswith(".csv"):
                fh = st.enter_context(open(path, "rb"))
            else:
                z = st.enter_context(zipfile.ZipFile(path, "r"))
                fh = st.enter_context(z.open(z.namelist()[0]))
            for i, line in enumerate(io.TextIOWrapper(fh, encoding="utf-8", errors="replace")):
                m = PERIOD_RE.search(line)
                if m:
                    return datetime.strptime(m.group(1), "%d-%b-%Y"), datetime.strptime(m.group(2), "%d-%b-%Y")
                if i > 15:
                    break
    except Exception:  # noqa: BLE001
        pass
    return None


def file_md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def discover_visit_zips():
    """Every MOBI journey-plan zip under raw/ named <brand>_visit_dse_YYYYMM__DD_DD.zip.
    The same export is often copied into a OneDrive_* folder; copies are folded by (name, size).
    VISIT_ZIPS (os.pathsep-separated) overrides the discovery."""
    env = os.environ.get("VISIT_ZIPS")
    paths = [p for p in env.split(os.pathsep) if p] if env else []
    if not paths:
        for dp, _dn, fn in os.walk("raw"):
            paths += [os.path.join(dp, f) for f in fn if VISIT_ZIP_RE.match(f)]
    found, seen = [], set()
    for p in sorted(paths):
        m = VISIT_ZIP_RE.match(os.path.basename(p))
        if not m:
            continue
        sig = (m.group(1).lower(), file_md5(p))          # same report copied or renamed (e.g. 14_14 -> 15_15) counts once
        if sig in seen:
            print(f"  NOTE: {os.path.basename(p)} is an exact copy of a file already read; skipped")
            continue
        seen.add(sig)
        y, mo, d1, d2 = int(m.group(2)[:4]), int(m.group(2)[4:]), int(m.group(3)), int(m.group(4))
        per = content_period(p)
        if per:
            if (per[0].year, per[0].month, per[0].day, per[1].day) != (y, mo, d1, d2):
                print(f"  WARNING: {os.path.basename(p)} is named {d1:02d}-{d2:02d} but its PERIOD is {per[0]:%d-%b-%Y} to {per[1]:%d-%b-%Y}; using the content")
            y, mo, d1, d2 = per[0].year, per[0].month, per[0].day, per[1].day
        found.append((m.group(1).upper(), p, y, mo, d1, d2))
    return found


VISIT_ZIPS = discover_visit_zips()
if not VISIT_ZIPS:
    raise SystemExit("No *_visit_dse_*.zip found under raw/")
FILES = [(b, p) for b, p, *_ in VISIT_ZIPS]
_year, _month = VISIT_ZIPS[0][2], VISIT_ZIPS[0][3]
_last_day = max(z[5] for z in VISIT_ZIPS)
_covered = {d for z in VISIT_ZIPS for d in range(z[4], z[5] + 1)}   # day numbers named by the export files
_fmt = lambda d: datetime(_year, _month, d).strftime("%d-%b-%Y")

PERIOD_START, PERIOD_END = _fmt(1), _fmt(_last_day)
# "Not visited in the last 3 / 7 days" windows count working days (owner, 27 Oct 2026): Sundays (no PJP) and days no export covers are skipped.
_work_days = [d for d in range(1, _last_day + 1) if d in _covered and datetime(_year, _month, d).weekday() != 6]
DATES_LAST_3D = {_fmt(d) for d in _work_days[-3:]}
DATES_LAST_7D = {_fmt(d) for d in _work_days[-7:]}
W1_DAYS = [_fmt(d) for d in range(1, min(4, _last_day) + 1)]
W2_DAYS = [_fmt(d) for d in range(max(1, _last_day - 6), _last_day + 1)]   # calendar last 7 days (run-rate week 2)
PREV7_DAYS = [_fmt(d) for d in range(max(1, _last_day - 13), max(1, _last_day - 6))] if _last_day >= 14 else W1_DAYS   # the 7 days before the last 7: true week over week
DAYS = [_fmt(d) for d in range(1, _last_day + 1)]   # every calendar day counts
# Days inside the period that no export file covers: shown as "data not available", never as a zero-execution day.
MISSING_DAYS = [_fmt(d) for d in range(1, _last_day + 1) if d not in _covered]
N_BUSINESS_DAYS = sum(1 for d in range(1, _last_day + 1) if d in _covered and datetime(_year, _month, d).weekday() != 6)   # Sundays and days without data excluded

OUTSIDE = "OUTSIDE MASTER TERRITORY"
SALDO_MIN_RP = 75000          # owner 13 Nov 2026: a balance transfer counts as effective from this amount (was > 50,000 per stop); a Hybrid outlet combines the IM3 and 3ID saldo of the day
SALDO_MIN_RP_V1 = 50000       # previous rule, kept only to report the old count (regional_summary.productive_visits_old_rule)
# Raw BRANCH names that are the same territory as a master branch (used only when the raw MC is unknown).
BRANCH_ALIAS = {
    "KOTA BEKASI": "BEKASI",
    "SOUTH JAKARTA": "SOUTH JAKARTA DEPOK",
    "NORTH KARAWANG": "KARAWANG",
    "SOUTH KARAWANG": "KARAWANG",
}
PLACEHOLDER_NAME = re.compile(r"^(\d+(\.0)?|0\.0|DSEIN\d+|N/?A|UNASSIGNED|)$", re.I)


def norm_id(v):
    v = str(v or "").strip().upper()
    return v[:-2] if v.endswith(".0") else v


def num(x):
    """MOBI numbers come as '143.000,00' or '52000'."""
    x = str(x or "").strip()
    if not x:
        return 0.0
    if "," in x:
        x = x.replace(".", "").replace(",", ".")
    try:
        return float(x)
    except ValueError:
        return 0.0


def format_dur(sec):
    if not sec or sec <= 0:
        return "0m 00s"
    return f"{int(sec // 60)}m {int(sec % 60):02d}s"


def parse_d(d):
    try:
        return datetime.strptime(d, "%d-%b-%Y")
    except Exception:
        return None


# --------------------------------------------------------------------------------------
print("Step 1: Loading master catalogue...")
with open(MASTER_PATH, "r", encoding="utf-8") as f:
    for line in f:
        if "var feed = " in line:
            feed = json.loads(line.split("var feed = ", 1)[1].rstrip(";\n "))
            break
master_outlets = feed["outlets"]

hoa_map, dso_map, mc_branch = {}, {}, {}
for h in feed.get("hierarchy", []):
    if h.get("branch") and h.get("hoa_leader"):
        hoa_map[h["branch"]] = h["hoa_leader"]
    for m in h.get("micro_clusters", []):
        if m.get("micro_cluster"):
            mc_branch[m["micro_cluster"]] = h.get("branch")
            if m.get("dso_leader"):
                dso_map[m["micro_cluster"]] = m["dso_leader"]

im3_to_key, thrid_to_key, out_meta = {}, {}, {}
site_outlets, branch_outlets, mc_outlets, dse_outlets = defaultdict(set), defaultdict(set), defaultdict(set), defaultdict(set)
code_outlets = defaultdict(set)          # DSE login code (IM3 or 3ID) -> assigned master outlets
code_pairs = {}                          # IM3 code -> 3ID code seen on the same outlet
code_name = {}                           # login code -> dse_name from the territory feed
ADHOC_KEYS = set()                       # master outlets with no DSE: ad-hoc visits, outside the PJP base (owner, 15 Oct 2026)
for o in master_outlets:
    k = o["outlet_key"]
    br = str(o.get("branch") or "").strip()
    mc = str(o.get("micro_cluster") or "").strip()
    site = str(o.get("site_nbs") or "").strip()
    dse = norm_id(o.get("dse_name") or "UNASSIGNED")
    if br and o.get("hoa_leader"):
        hoa_map.setdefault(br, o["hoa_leader"])
    if mc and o.get("dso_leader"):
        dso_map.setdefault(mc, o["dso_leader"])
    if mc and br:
        mc_branch.setdefault(mc, br)
    if dse == "UNASSIGNED":
        ADHOC_KEYS.add(k)
        for _id, _map in ((norm_id(o.get("outlet_id_im3")), im3_to_key), (norm_id(o.get("outlet_id_3id")), thrid_to_key)):
            if _id:
                _map[_id] = k
                _map[_id.lstrip("0")] = k
        continue                          # not in out_meta / sites / branch / MC / DSE bases: not measured as PJP
    out_meta[k] = {
        "outlet_key": k, "name": o.get("outlet_name") or "", "site": site, "branch": br, "mc": mc, "dse": dse,
        "kec": str(o.get("kecamatan") or "").strip() or "—",
        "hoa": str(o.get("hoa_leader") or "").strip() or "—",
        "dso": str(o.get("dso_leader") or "").strip() or "—",
    }
    im3 = norm_id(o.get("outlet_id_im3"))
    thrid = norm_id(o.get("outlet_id_3id"))
    if im3:
        im3_to_key[im3] = k
        im3_to_key[im3.lstrip("0")] = k
    if thrid:
        thrid_to_key[thrid] = k
        thrid_to_key[thrid.lstrip("0")] = k
    if site and site != "PENDING-NBS" and mc:
        site_outlets[f"{site}::{mc}"].add(k)
    if br:
        branch_outlets[br].add(k)
    if mc:
        mc_outlets[mc].add(k)
    dse_outlets[dse].add(k)
    c_im3, c_3id = norm_id(o.get("dse_code_im3")), norm_id(o.get("dse_code_3id"))
    for c in (c_im3, c_3id):
        if c:
            code_outlets[c].add(k)
            if not PLACEHOLDER_NAME.match(str(o.get("dse_name") or "")):
                code_name.setdefault(c, str(o["dse_name"]).strip())
    if c_im3 and c_3id:
        code_pairs.setdefault(c_im3, c_3id)
print(f"  {len(ADHOC_KEYS):,} master outlets without a DSE are treated as ad-hoc (non-PJP) and left out of the PJP base.")
master_branches = set(branch_outlets)
master_mcs = set(mc_outlets)
print(f"Catalogue indexed: {len(out_meta):,} outlets, {len(site_outlets):,} DSO-mapped sites, "
      f"{len(master_branches)} branches, {len(master_mcs)} MCs, {len(code_outlets)} DSE login codes.")

# DSE master hierarchy: login code -> person
persons = {}                 # person_id -> dict
code_person = {}             # login code -> person_id


def add_person(pid, **kw):
    if pid not in persons:
        persons[pid] = {"person_id": pid, "dse_name": "", "dso_leader": "—", "hoa_leader": "—",
                        "branch_master": "", "mc_master": "", "in_master": False, "codes": set()}
    persons[pid].update({k: v for k, v in kw.items() if v})
    return persons[pid]


# Master Hierarchy (owner, 10 Nov 2026): the micro cluster / branch of a DSE follows the DSE sheet of data/catalogues/master_hierarchy_<YYYYMM>/dse_sheet.csv (DSE who swapped MC)
import glob as _g0
_sheet_mc = {}
for _p0 in sorted(_g0.glob("data/catalogues/master_hierarchy_[0-9]*/dse_sheet.csv"))[-1:]:
    with open(_p0, encoding="utf-8") as f:
        for _h in csv.DictReader(f):
            for _l in (_h["login_im3"], _h["login_3id"]):
                if _l:
                    _sheet_mc[_l.strip().upper()] = (_h["micro_cluster"], "BEKASI" if _h["branch"] == "KOTA BEKASI" else _h["branch"])
            _sheet_mc.setdefault("N:" + _h["dse_name"].strip().upper(), []).append((_h["micro_cluster"], "BEKASI" if _h["branch"] == "KOTA BEKASI" else _h["branch"]))
_dso_of_mc = {}
if os.path.exists(DSE_MASTER_PATH):
    with open(DSE_MASTER_PATH, encoding="utf-8") as f:
        _rows0 = list(csv.DictReader(f))
    for r in _rows0:
        _dso_of_mc.setdefault(r["micro_cluster"].strip(), r["nama_dso"].strip())
if os.path.exists(DSE_MASTER_PATH):
    with open(DSE_MASTER_PATH, encoding="utf-8") as f:
        for i, r in enumerate(csv.DictReader(f)):
            pid = f"M{i:03d}"
            _mc, _br, _dso = r["micro_cluster"].strip(), r["branch"].strip(), r["nama_dso"].strip()
            _hit = _sheet_mc.get(norm_id(r["dse_id_im3"]).upper()) or _sheet_mc.get(norm_id(r["dse_id_3id"]).upper())
            _nm_hit = _sheet_mc.get("N:" + r["nama_dse"].strip().upper(), [])
            if not _hit and len(_nm_hit) == 1 and sum(1 for x in _rows0 if x["nama_dse"].strip().upper() == r["nama_dse"].strip().upper()) == 1:      # a DSE whose login changed in the catalogue: matched by name (names unique in the sheet and in the roster only)
                _hit = _nm_hit[0]
            if _hit and _hit[0] != _mc:
                _mc, _br, _dso = _hit[0], _hit[1], _dso_of_mc.get(_hit[0], _dso)
            add_person(pid, dse_name=r["nama_dse"].strip(), dso_leader=_dso, hoa_leader=r["nama_hoa"].strip(),
                       branch_master=_br, mc_master=_mc, in_master=True)
            for c in (norm_id(r["dse_id_im3"]), norm_id(r["dse_id_3id"])):
                if c:
                    code_person[c] = pid
                    persons[pid]["codes"].add(c)
                    if c.endswith("3ID"):
                        code_person.setdefault(c[:-3], pid)       # raw 3ID logins sometimes omit the suffix
# DSEs that the outlet master maps outlets to (login codes of the governed catalogue, e.g. DSEIN101 for a DSE whose hierarchy row
# still carries the old login): the new logins become aliases of the hierarchy person with the same name, so one DSE stays one person.
# Logins the owner keeps apart (data/catalogues/dse_login_sementara.csv, flag LOGIN_SEMENTARA) are never merged.  A name the hierarchy
# does not list at all still becomes a temporary person.
LOGIN_ONLY = set()
if os.path.exists("data/catalogues/dse_login_sementara.csv"):
    with open("data/catalogues/dse_login_sementara.csv", encoding="utf-8-sig") as f:
        LOGIN_ONLY = {norm_id(r["login"]) for r in csv.DictReader(f)}
name_pids = defaultdict(list)
for _pid, _p in persons.items():
    if _p["in_master"]:
        name_pids[_p["dse_name"].strip().upper()].append(_pid)
_by_name = defaultdict(lambda: {"codes": set(), "outlets": []})
for o in master_outlets:
    nm = str(o.get("dse_name") or "").strip()
    if not nm or nm.upper().startswith("UNASSIGNED"):
        continue
    # a name shared by two people (SUSANTO of MC-CIMANGGIS and of MC-PONDOK GEDE) is grouped per micro cluster, so a new login (2613053633) attaches to the right person (owner, 24 Nov 2026)
    _key = (nm, str(o.get("micro_cluster") or "") if len(name_pids.get(nm.upper(), [])) > 1 else "")
    for c in (norm_id(o.get("dse_code_im3")), norm_id(o.get("dse_code_3id"))):
        if c:
            _by_name[_key]["codes"].add(c)
    _by_name[_key]["outlets"].append(o["outlet_key"])
_added = _aliased = 0


def _attach(pid, codes):
    for c in codes:
        if c in LOGIN_ONLY or c in code_person:
            continue
        code_person[c] = pid
        persons[pid]["codes"].add(c)
        if c.endswith("3ID"):
            code_person.setdefault(c[:-3], pid)


# logins of the governed catalogue (sheet DSE): every login of a DSE listed there is attached to the hierarchy person of the same name (and MC)
import glob as _glob
for _pth in sorted(_glob.glob("data/catalogues/catalogue_[0-9]*/dse_logins.csv"))[-1:]:
    with open(_pth, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            _c = name_pids.get(r["dse_name"].strip().upper(), [])
            if len(_c) > 1:
                _c = [x for x in _c if persons[x]["mc_master"] == r["mc"]] or _c
            if _c:
                _attach(_c[0], [norm_id(r["login_im3"]), norm_id(r["login_3id"])]); _aliased += 1
for (nm, _mck), e in sorted(_by_name.items()):
    if not e["codes"]:
        continue
    mode = lambda key: max(set(out_meta[k][key] for k in e["outlets"]), key=[out_meta[k][key] for k in e["outlets"]].count)
    known = {code_person[c] for c in e["codes"] if c in code_person}
    if known:                                   # at least one login already belongs to a person: its other logins are aliases of that person
        if len(known) == 1 and any(c not in code_person and c not in LOGIN_ONLY for c in e["codes"]):
            _attach(next(iter(known)), e["codes"]); _aliased += 1
        continue
    cands = name_pids.get(nm.upper(), [])
    if len(cands) > 1:
        cands = [c for c in cands if persons[c]["mc_master"] == mode("mc")] or cands
    if cands:
        _attach(cands[0], e["codes"]); _aliased += 1
        continue
    if all(c in LOGIN_ONLY for c in e["codes"]):
        continue
    pid = f"T{_added:03d}"
    add_person(pid, dse_name=nm, dso_leader=mode("dso"), hoa_leader=mode("hoa"), branch_master=mode("branch"), mc_master=mode("mc"), in_master=True)
    _attach(pid, e["codes"])
    _added += 1
print(f"DSE master: {len(persons)} people ({_added} added from the outlet master, {_aliased} with new logins attached), {len(code_person)} login codes.")


# DSE / login flags (scripts/apply_final_dse_mapping.py -> data/catalogues/dse_flags.csv)
FLAGS_BY_KEY = defaultdict(list)
if os.path.exists("data/catalogues/dse_flags.csv"):
    with open("data/catalogues/dse_flags.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            FLAGS_BY_KEY[r["key"].strip().upper()].append(r)


def person_for(brand, op):
    """Return the person id for a raw operator login, creating one if the master does not know it."""
    u = norm_id(op)
    cands = [u, u + "3ID"] if brand == "3ID" else [u]
    for c in cands:
        if c in code_person:
            return code_person[c]
    # Pair IM3/3ID logins through outlets that carry both codes
    partner = code_pairs.get(u) or next((a for a, b in code_pairs.items() if b == u), None)
    if partner and partner in code_person:
        pid = code_person[partner]
    else:
        pid = f"O:{brand}:{u or 'BLANK'}"
        add_person(pid, dse_name="" if u in LOGIN_ONLY else code_name.get(u, ""))   # a login kept apart (flag LOGIN_SEMENTARA) shows as its login
    code_person[u] = pid
    persons[pid]["codes"].add(u)
    return pid


# --------------------------------------------------------------------------------------
print("Step 2: Streaming MOBI journey plan logs...")


def is_promo(op, optype):
    """Promotors (operator type Promotor, login PRJAYAIN##) are not measured as DSE PJP productivity."""
    return str(optype).strip().lower().startswith("promotor") or norm_id(op).startswith("PRJAYAIN")


def new_stat():
    return {"planned": 0, "actual": 0, "productive": 0, "prod_phys": 0, "prod_saldo": 0, "flow": 0, "im3": 0, "3id": 0,
            "planned_im3": 0, "planned_3id": 0, "sellin": 0, "balance": 0, "sp_qty": 0, "vc_qty": 0, "saldo_rp": 0.0,
            "durations": [], "deviations": [],
            "ah": 0, "ah_im3": 0, "ah_3id": 0, "ah_prod": 0}      # ad-hoc visits = stops without BEATPLANID (owner, 23 Oct 2026); they stay inside planned / actual and are split out for the heatmap (P = total - ad-hoc)


x_stats = {"promo": None, "adhoc": None}      # visits left out of the PJP measures: promotors and ad-hoc visits at unassigned outlets
daily_stats = defaultdict(new_stat)
branch_stats = defaultdict(new_stat)
mc_stats = defaultdict(new_stat)
op_stats = defaultdict(new_stat)             # person_id -> stat
op_brand = defaultdict(lambda: defaultdict(new_stat))   # person_id -> brand -> stat
op_info = {}                                 # person_id -> {types, raw_branch, mc, ...}
op_days_planned = defaultdict(set)
op_days_active = defaultdict(set)
op_outlets_planned = defaultdict(set)        # person -> (brand, org id)
op_outlets_visited = defaultdict(set)
op_master_visited = defaultdict(set)         # person -> master outlet keys visited
x_stats["promo"], x_stats["adhoc"] = new_stat(), new_stat()
adhoc_outlets_visited = set()                # unassigned master outlets with a check-in
adhoc_by_person = defaultdict(lambda: {"planned": 0, "actual": 0})
promo_persons = set()


def stat_sets(s, sched, brand, brand_level=False):
    """Which stat blocks a stop feeds: PJP measures (day, branch, MC) only for normal stops; the person block unless it is an
    ad-hoc stop (a DSE's visit at an unassigned outlet); the excluded-visits block for the two excluded kinds."""
    x = s["x"]
    t = []
    if not x:
        t += [daily_stats[sched], branch_stats[s["br"]], mc_stats[s["mc"]]]
    else:
        t.append(x_stats[x])
    if x != "adhoc":
        t.append(op_stats[s["pid"]])
        if brand_level:
            t.append(op_brand[s["pid"]][brand])
    return t

# Daily series per entity for the calendar heatmap: [planned, executed, planned_im3, exec_im3, planned_3id, exec_3id, productive, adhoc, adhoc_im3, adhoc_3id, adhoc_productive] (+ entity-day planned, executed, adhoc at 11..13, appended by daily_series)
# (planned / executed / productive are totals incl. ad-hoc stops, i.e. the T view; P = total - ad-hoc)
daily_by = {lvl: defaultdict(lambda: defaultdict(lambda: [0] * 11)) for lvl in ("br", "mc", "op")}
op_outlet_days = defaultdict(dict)           # person -> (brand, org id) -> {n, mc, k, d: {date: 'p' planned | 'x' executed}}

stops = {}                                   # stop key -> dict(flags)
raw_branch_counter = Counter()
outside_rows = Counter()                     # (raw branch, raw mc) -> planned
outlet_visit_dates = defaultdict(set)
outlet_visit_brands = defaultdict(set)
outlet_checkin_count = Counter()
skipped_region = Counter()                   # rows of other regionals in a Circle-wide export, dropped (Inner Jakarta only)

for brand, zpath in FILES:
    print(f"  Reading {brand} from {zpath}...")
    with contextlib.ExitStack() as stack:
        if zpath.lower().endswith(".csv"):
            fh = stack.enter_context(open(zpath, "rb"))
        else:
            z = stack.enter_context(zipfile.ZipFile(zpath, "r"))
            fh = stack.enter_context(z.open(z.namelist()[0]))
        if True:
            text = io.TextIOWrapper(fh, encoding="utf-8", errors="replace")
            col = None
            for line in text:
                if line.startswith("SCHEDULE DATE"):
                    header = [c.strip() for c in line.rstrip("\n").split("|")]
                    col = {c: i for i, c in enumerate(header)}
                    break
            if col is None:
                raise SystemExit(f"Header not found in {zpath}")
            c_sched, c_br, c_mc, c_bp = col["SCHEDULE DATE"], col["BRANCH"], col["MICRO CLUSTER"], col["BEATPLANID"]
            c_org, c_mobo, c_optype, c_op = col["ORG. ID"], col["SALDOMOBO ORG ID"], col["OPERATOR TYPE"], col["OPERATOR ID"]
            c_act, c_st, c_dev, c_dur = col["ACTIVITY NAME"], col["ACTIVITY STATUS"], col["DEVIATION DISTANCE(IN KM)"], col["VISIT DURATION"]
            c_name = col["ORG NAME"]
            c_sp, c_vc, c_oth = col["TOTAL SALES SP QTY"], col["TOTAL SALES VC  QTY"], col["TOTAL SALES OTHER PRODUCT"]
            c_reg = col.get("REGIONAL")             # a Circle-wide export (30 Oct 2026) also holds OUTER JAKARTA / WEST JAVA rows
            need = max(c_sched, c_br, c_mc, c_bp, c_org, c_mobo, c_optype, c_op, c_act, c_st, c_reg if c_reg is not None else 0)
            for line in text:
                r = line.rstrip("\n").split("|")
                if len(r) <= need:
                    continue
                if c_reg is not None and r[c_reg].strip().upper() != "INNER JAKARTA":
                    skipped_region[r[c_reg].strip() or "(blank)"] += 1
                    continue
                sched = r[c_sched].strip()
                if not parse_d(sched):
                    continue
                raw_br, raw_mc = r[c_br].strip(), r[c_mc].strip()
                org, mobo, op = r[c_org].strip(), r[c_mobo].strip(), r[c_op].strip()
                act, st = r[c_act].strip().lower(), r[c_st].strip().lower()
                skey = (brand, sched, r[c_bp].strip(), org)

                if skey not in stops:
                    # Territory normalisation through the master MC
                    if raw_mc in master_mcs:
                        mc, br = raw_mc, mc_branch.get(raw_mc) or BRANCH_ALIAS.get(raw_br, raw_br)
                    else:
                        mc = OUTSIDE
                        br = raw_br if raw_br in master_branches else BRANCH_ALIAS.get(raw_br, OUTSIDE)
                    if br not in master_branches:
                        br = OUTSIDE
                    if mc == OUTSIDE:
                        outside_rows[(raw_br or "(blank)", raw_mc or "(blank)")] += 1
                    pid = person_for(brand, op)
                    info = op_info.setdefault(pid, {"types": Counter(), "mcs": Counter(), "brs": Counter(), "raw_brs": Counter(), "logins": set()})
                    info["types"][r[c_optype].strip() or "Canvasser"] += 1
                    info["mcs"][mc] += 1
                    info["brs"][br] += 1
                    info["raw_brs"][raw_br] += 1
                    info["logins"].add(f"{brand}:{norm_id(op)}")
                    # Master outlet match: 3ID logs carry the 3ID outlet id in ORG. ID, IM3 logs the IM3 id;
                    # SALDOMOBO ORG ID is tried as well because the master keys are MOBO ids for 3ID.
                    if brand == "IM3":
                        k = im3_to_key.get(norm_id(org)) or im3_to_key.get(norm_id(mobo)) or im3_to_key.get(org.lstrip("0"))
                    else:
                        k = thrid_to_key.get(norm_id(mobo)) or thrid_to_key.get(norm_id(org)) or thrid_to_key.get(mobo.lstrip("0"))
                    xk = "promo" if is_promo(op, r[c_optype]) else ("adhoc" if k in ADHOC_KEYS else None)
                    stops[skey] = {"br": br, "mc": mc, "pid": pid, "k": k, "ci": False, "si": False, "bt": False, "sp": 0.0, "vc": 0.0, "saldo": 0.0, "x": xk, "ah": not r[c_bp].strip()}
                    raw_branch_counter[raw_br] += 1
                    if xk == "promo":
                        promo_persons.add(pid)
                    pbk = "planned_im3" if brand == "IM3" else "planned_3id"
                    for S in stat_sets(stops[skey], sched, brand, True):
                        S["planned"] += 1
                        S[pbk] += 1
                    if xk == "adhoc":
                        adhoc_by_person[pid]["planned"] += 1
                    else:
                        op_days_planned[pid].add(sched)
                        op_outlets_planned[pid].add((brand, org))
                        bi = 2 if brand == "IM3" else 4
                        for lvl, key in ((("br", br), ("mc", mc)) if not xk else ()) + (("op", pid),):
                            cell = daily_by[lvl][key][sched]
                            cell[0] += 1
                            cell[bi] += 1
                        od = op_outlet_days[pid].setdefault((brand, org), {"n": r[c_name].strip() if len(r) > c_name else "", "mc": mc, "k": k, "d": {}})
                        od["d"].setdefault(sched, "p")
                        if not stops[skey]["ah"]:
                            od.setdefault("pl", set()).add(sched)

                s = stops[skey]
                if st != "completed":
                    continue
                if act == "check in":
                    if not s["ci"]:
                        s["ci"] = True
                        bk = "im3" if brand == "IM3" else "3id"
                        for S in stat_sets(s, sched, brand, True):
                            S["actual"] += 1
                            S[bk] += 1
                            if s["ah"]:
                                S["ah"] += 1
                                S["ah_" + bk] += 1
                        k = s["k"]
                        if s["x"] == "adhoc":
                            adhoc_by_person[s["pid"]]["actual"] += 1
                            if k:
                                adhoc_outlets_visited.add(k)
                        else:
                            op_days_active[s["pid"]].add(sched)
                            op_outlets_visited[s["pid"]].add((brand, org))
                            bi = 2 if brand == "IM3" else 4
                            for lvl, key in ((("br", s["br"]), ("mc", s["mc"])) if not s["x"] else ()) + (("op", s["pid"]),):
                                cell = daily_by[lvl][key][sched]
                                cell[1] += 1
                                cell[bi + 1] += 1
                                if s["ah"]:
                                    cell[7] += 1
                                    cell[8 if brand == "IM3" else 9] += 1
                            op_outlet_days[s["pid"]][(brand, skey[3])]["d"][sched] = "x"
                            if s["ah"]:
                                op_outlet_days[s["pid"]][(brand, skey[3])].setdefault("ah", set()).add(sched)
                            if k and not s["x"]:            # a promotor visit does not count as PJP coverage of the outlet
                                outlet_visit_dates[k].add(sched)
                                outlet_visit_brands[k].add(brand)
                                outlet_checkin_count[k] += 1
                                op_master_visited[s["pid"]].add(k)
                        dev_str = r[c_dev].strip() if len(r) > c_dev else ""
                        dur_str = r[c_dur].strip() if len(r) > c_dur else ""
                        if dev_str:
                            try:
                                dev = float(dev_str.replace(",", ".")) * 1000.0
                                if 0 <= dev <= 100000:
                                    for S in stat_sets(s, sched, brand):
                                        S["deviations"].append(dev)
                            except ValueError:
                                pass
                        if dur_str and ":" in dur_str:
                            try:
                                p = [int(x) for x in dur_str.split(":")]
                                secs = p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]
                                if 0 < secs < 28800:
                                    for S in stat_sets(s, sched, brand):
                                        S["durations"].append(secs)
                            except ValueError:
                                pass
                elif act == "sell in":
                    s["si"] = True
                    s["sp"] += num(r[c_sp] if len(r) > c_sp else "")
                    s["vc"] += num(r[c_vc] if len(r) > c_vc else "")
                elif act == "balance transfer":
                    s["bt"] = True
                    s["saldo"] += num(r[c_oth] if len(r) > c_oth else "")

# Productivity is decided per stop once all its activity rows are in.
if skipped_region:
    print(f"  Rows of other regionals skipped (Inner Jakarta only): {sum(skipped_region.values()):,} {dict(skipped_region)}")
prod_without_ci = 0
# Effective Call, hybrid approach (owner, 13 Nov 2026): one physical outlet per day. Effective = SP / Voucher pcs > 0 or saldo >= SALDO_MIN_RP; for a Hybrid outlet the IM3 and 3ID
# saldo of the day are COMBINED (one brand or both can make the outlet effective); otherwise every sale counts on its own. A stop is productive when its outlet-day is effective and
# the stop carried Sell-In itself (Hybrid) or met the rule alone (not Hybrid).
_EM0 = entity_map.get()
_acc = {}
for (_b, _sc, _bp, _og), _s in stops.items():
    if not _s["ci"]:
        continue
    _a = _acc.setdefault((_s["k"] or _EM0.entity_of(_b, _og), _sc), {"phys": False, "sal": 0, "own": False, "hy": False})
    _a["phys"] = _a["phys"] or _s["sp"] > 0 or _s["vc"] > 0
    _a["sal"] += _s["saldo"]
    _a["own"] = _a["own"] or _s["saldo"] >= SALDO_MIN_RP
    _a["hy"] = _a["hy"] or _EM0.brand_flag_of(_b, _og) == "HYBRID"
def _ent_eff(a):
    return a["phys"] or ((a["sal"] >= SALDO_MIN_RP) if a["hy"] else a["own"])
old_rule_productive = 0
for (brand, sched, _bp, _org), s in stops.items():
    if s["ci"] and not s["x"] and (s["sp"] > 0 or s["vc"] > 0 or s["saldo"] > SALDO_MIN_RP_V1):
        old_rule_productive += 1
    _a = _acc.get((s["k"] or _EM0.entity_of(brand, _org), sched))
    _tx = s["sp"] > 0 or s["vc"] > 0 or s["saldo"] > 0
    if _a is not None and _a["hy"]:
        _pf = _ent_eff(_a) and _tx
    else:
        _pf = s["sp"] > 0 or s["vc"] > 0 or s["saldo"] >= SALDO_MIN_RP
    phys = _pf and (s["sp"] > 0 or s["vc"] > 0)
    sal = _pf and not phys
    flow = s["si"] or s["bt"]
    s["pf"] = bool(phys or sal)
    if not s["ci"]:
        if phys or sal:
            prod_without_ci += 1
        continue
    _od = op_outlet_days[s["pid"]].get((brand, _org))
    if _od is not None and (s["sp"] or s["vc"] or s["saldo"]):    # Sell-In transacted during the visit, per outlet and day (13 Nov 2026: Effective Call per outlet)
        _e = _od.setdefault("e", {}).setdefault(sched, [0, 0, 0])
        _e[0] += s["sp"]; _e[1] += s["vc"]; _e[2] += s["saldo"]
    if phys or sal:       # productive visit per day for branch / MC / person (Effective Call D-1)
        for lvl, key in ((("br", s["br"]), ("mc", s["mc"])) if not s["x"] else ()) + ((("op", s["pid"]),) if s["x"] != "adhoc" else ()):
            daily_by[lvl][key][sched][6] += 1
            if s["ah"]:
                daily_by[lvl][key][sched][10] += 1
    for S in stat_sets(s, sched, brand, True):
        if flow: S["flow"] += 1
        if s["si"]: S["sellin"] += 1
        if s["bt"]: S["balance"] += 1
        if phys: S["prod_phys"] += 1
        if sal: S["prod_saldo"] += 1
        if phys or sal: S["productive"] += 1
        if s["ah"] and (phys or sal): S["ah_prod"] += 1
        S["sp_qty"] += s["sp"]; S["vc_qty"] += s["vc"]; S["saldo_rp"] += s["saldo"]

# Entity-day view (owner, 23 Oct 2026): one physical outlet per day is ONE planned / executed / productive visit, whatever the number of brands.
# A Hybrid outlet planned under IM3 and 3ID is one entity-day; a Hybrid is credited to the DSE of its IM3 login. Counted on the same stops as the PJP measures (promotors and
# ad-hoc visits at unassigned outlets are left out). T = every entity-day; P = entity-days with a beat-plan stop; A = entity-days with ad-hoc check-ins only (no beat-plan stop that day).
EM = entity_map.get()
ent_days = {}
for (brand, sched, _bp, org), s in stops.items():
    if s["x"]:
        continue
    ek = s["k"] or EM.entity_of(brand, org)
    d = ent_days.setdefault((ek, sched), {"br": s["br"], "mc": s["mc"], "pid": {}, "brands": set(), "exb": set(), "pl": False, "ex": False, "prod": False})
    d["brands"].add(brand)
    d["pid"].setdefault(brand, s["pid"])
    if not s["ah"]:
        d["pl"] = True
    if s["ci"]:
        d["ex"] = True
        d["exb"].add(brand)
        if s["pf"]:
            d["prod"] = True
ent_stats = {lvl: defaultdict(Counter) for lvl in ("day", "br", "mc", "op")}
ent_daily = {lvl: defaultdict(lambda: defaultdict(Counter)) for lvl in ("br", "mc", "op")}      # level -> key -> day -> counts, for the entity heatmap cells
for (ek, sched), d in ent_days.items():
    pid = d["pid"].get("IM3") or d["pid"].get("3ID")
    for lvl, key in (("br", d["br"]), ("mc", d["mc"]), ("op", pid)):
        cd = ent_daily[lvl][key][sched]
        cd["pl"] += 1
        cd["ac"] += d["ex"]
        cd["ah"] += (not d["pl"]) and d["ex"]
        cd["prod"] += d["prod"]
    for lvl, key in (("day", sched), ("br", d["br"]), ("mc", d["mc"]), ("op", pid)):
        c = ent_stats[lvl][key]
        c["pl"] += 1
        c["ac"] += d["ex"]
        c["prod"] += d["prod"]
        c["p_pl"] += d["pl"]
        c["p_ac"] += d["pl"] and d["ex"]
        c["ah"] += (not d["pl"]) and d["ex"]
        c["dual"] += len(d["brands"]) == 2
        c["dual_ac"] += len(d["exb"]) == 2


def ent_fields(c):
    pl, ac = c["pl"], c["ac"]
    return {"entity_planned": pl, "entity_actual": ac, "entity_hit_rate": round(ac / pl * 100, 1) if pl else 0.0, "entity_productive": c["prod"],
            "entity_p_planned": c["p_pl"], "entity_p_actual": c["p_ac"], "entity_adhoc": c["ah"],
            "entity_dual": c["dual"], "entity_dual_visited": c["dual_ac"]}


pjp_stops = {k_: v_ for k_, v_ in stops.items() if not v_["x"]}      # promotor and ad-hoc visits are not PJP measures
total_planned = len(pjp_stops)
total_actual = sum(1 for s in pjp_stops.values() if s["ci"])
total_productive = sum(1 for s in pjp_stops.values() if s["ci"] and s["pf"])
total_flow = sum(1 for s in pjp_stops.values() if s["ci"] and (s["si"] or s["bt"]))
print(f"  Stops: planned={total_planned:,} executed={total_actual:,} ({total_actual / total_planned * 100:.1f}%), "
      f"productive={total_productive:,} (qty/saldo rule), flow-completed={total_flow:,}, sales-without-check-in={prod_without_ci:,}")
print(f"  Outside master territory: {sum(outside_rows.values()):,} planned stops in {len(outside_rows)} raw branch/MC pairs")

# --------------------------------------------------------------------------------------
print("Step 3: Recency of master outlets and DSO-mapped sites...")
total_master_outlets = len(out_meta)
visited_keys_mtd = set(outlet_visit_dates)
visited_keys_7d = {k for k, d in outlet_visit_dates.items() if d & DATES_LAST_7D}
visited_keys_3d = {k for k, d in outlet_visit_dates.items() if d & DATES_LAST_3D}
sites_with_visit = {"mtd": set(), "7d": set(), "3d": set()}
for s, outs in site_outlets.items():
    if outs & visited_keys_mtd: sites_with_visit["mtd"].add(s)
    if outs & visited_keys_7d: sites_with_visit["7d"].add(s)
    if outs & visited_keys_3d: sites_with_visit["3d"].add(s)
total_sites = len(site_outlets)


def daily_series(lvl, key):
    # cell = [planned, executed, planned_im3, exec_im3, planned_3id, exec_3id, productive, adhoc, adhoc_im3, adhoc_3id, adhoc_productive, entity planned, entity executed, entity adhoc]
    inner = daily_by[lvl].get(key, {})
    ent = ent_daily[lvl].get(key, {})
    return [(list(inner[d]) if d in inner else [0] * 11) + ([ent[d]["pl"], ent[d]["ac"], ent[d]["ah"], ent[d]["prod"]] if d in ent else [0, 0, 0, 0]) for d in DAYS]


def hybrid(keys):
    return sum(1 for k in keys if outlet_visit_brands[k] >= {"IM3", "3ID"})


def stat_block(S):
    pl, ac = S["planned"], S["actual"]
    return {
        "planned_visits": pl, "actual_visits": ac, "target_hit_rate": round(ac / pl * 100, 1) if pl else 0.0,
        "planned_im3": S["planned_im3"], "planned_3id": S["planned_3id"], "im3_visits": S["im3"], "3id_visits": S["3id"],
        "productive_visits": S["productive"], "productive_rate": round(S["productive"] / ac * 100, 1) if ac else 0.0,
        "productive_phys": S["prod_phys"], "productive_saldo": S["prod_saldo"],
        "flow_completed": S["flow"], "flow_rate": round(S["flow"] / ac * 100, 1) if ac else 0.0,
        "sellin_visits": S["sellin"], "balance_visits": S["balance"],
        "sp_qty": int(S["sp_qty"]), "vc_qty": int(S["vc_qty"]), "saldo_rp": int(S["saldo_rp"]),
        "adhoc_visits": S["ah"], "adhoc_im3": S["ah_im3"], "adhoc_3id": S["ah_3id"], "adhoc_productive": S["ah_prod"],
        "avg_duration": format_dur(statistics.mean(S["durations"]) if S["durations"] else 0),
        "avg_duration_sec": round(statistics.mean(S["durations"]), 0) if S["durations"] else 0,
        "median_deviation_m": round(statistics.median(S["deviations"]), 0) if S["deviations"] else 0,
    }


def coverage_block(outs, mc_for_site=None):
    tot = len(outs)
    vis = len(outs & visited_keys_mtd)
    sites = {f"{out_meta[k]['site']}::{mc_for_site or out_meta[k]['mc']}" for k in outs
             if out_meta[k]["site"] and out_meta[k]["site"] != "PENDING-NBS" and (mc_for_site or out_meta[k]["mc"])}
    return {
        "total_outlets": tot, "visited_outlets_mtd": vis, "not_visited_mtd": tot - vis,
        "not_visited_7d": tot - len(outs & visited_keys_7d), "not_visited_3d": tot - len(outs & visited_keys_3d),
        "coverage_rate": round(vis / tot * 100, 1) if tot else 0.0, "hybrid_outlets": hybrid(outs & visited_keys_mtd),
        "total_sites": len(sites), "sites_zero_mtd": len(sites) - len(sites & sites_with_visit["mtd"]),
        "sites_zero_7d": len(sites) - len(sites & sites_with_visit["7d"]), "sites_zero_3d": len(sites) - len(sites & sites_with_visit["3d"]),
    }


# --------------------------------------------------------------------------------------
print("Step 4: Daily timeline, Area (branch) and Micro Cluster views...")
daily_timeline = []
for _d in DAYS:                      # a covered day with no Inner Jakarta stop (a Sunday) is a 0 / 0 day, not a vanished one
    if _d not in MISSING_DAYS:
        daily_stats[_d]
for d in sorted(daily_stats, key=lambda x: parse_d(x)):
    row = {"date": d, "day": parse_d(d).strftime("%a"), "available": True}
    sb = stat_block(daily_stats[d])
    row.update({"planned": sb["planned_visits"], "actual": sb["actual_visits"], "target_hit_rate": sb["target_hit_rate"],
                "planned_im3": sb["planned_im3"], "planned_3id": sb["planned_3id"], "im3": sb["im3_visits"], "3id": sb["3id_visits"],
                "productive": sb["productive_visits"], "productive_rate": sb["productive_rate"], "productive_phys": sb["productive_phys"], "productive_saldo": sb["productive_saldo"], "flow_rate": sb["flow_rate"],
                **ent_fields(ent_stats["day"][d]),
                "adhoc": sb["adhoc_visits"], "adhoc_im3": sb["adhoc_im3"], "adhoc_3id": sb["adhoc_3id"], "adhoc_productive": sb["adhoc_productive"],
                "avg_duration": sb["avg_duration"], "median_deviation_m": sb["median_deviation_m"]})
    daily_timeline.append(row)
for d in MISSING_DAYS:
    daily_timeline.append({"date": d, "day": parse_d(d).strftime("%a"), "available": False})
daily_timeline.sort(key=lambda r: parse_d(r["date"]))

branch_list = []
for br, outs in sorted(branch_outlets.items(), key=lambda x: len(x[1]), reverse=True):
    row = {"branch": br, "hoa_leader": hoa_map.get(br, "N/A"), "outside": False}
    row.update(coverage_block(outs))
    row.update(stat_block(branch_stats[br]))
    row.update(ent_fields(ent_stats["br"][br]))
    row["daily"] = daily_series("br", br)
    branch_list.append(row)
if branch_stats[OUTSIDE]["planned"]:
    row = {"branch": OUTSIDE, "hoa_leader": "—", "outside": True}
    row.update(coverage_block(set()))
    row.update(stat_block(branch_stats[OUTSIDE]))
    row.update(ent_fields(ent_stats["br"][OUTSIDE]))
    row["daily"] = daily_series("br", OUTSIDE)
    branch_list.append(row)

mc_list = []
for mc, outs in sorted(mc_outlets.items(), key=lambda x: len(x[1]), reverse=True):
    row = {"micro_cluster": mc, "branch": mc_branch.get(mc, "N/A"), "dso_leader": dso_map.get(mc, "N/A"), "outside": False}
    row.update(coverage_block(outs, mc_for_site=mc))
    row.update(stat_block(mc_stats[mc]))
    row.update(ent_fields(ent_stats["mc"][mc]))
    row["daily"] = daily_series("mc", mc)
    mc_list.append(row)
if mc_stats[OUTSIDE]["planned"]:
    row = {"micro_cluster": OUTSIDE, "branch": OUTSIDE, "dso_leader": "—", "outside": True}
    row.update(coverage_block(set()))
    row.update(stat_block(mc_stats[OUTSIDE]))
    row.update(ent_fields(ent_stats["mc"][OUTSIDE]))
    row["daily"] = daily_series("mc", OUTSIDE)
    mc_list.append(row)

# --------------------------------------------------------------------------------------
print("Step 5: DSE (field operator) view...")
dse_list = []
for pid, S in op_stats.items():
    P = persons[pid]
    info = op_info[pid]
    mc = info["mcs"].most_common(1)[0][0]
    br = info["brs"].most_common(1)[0][0]
    if mc == OUTSIDE and P["mc_master"] in master_mcs:
        mc, br = P["mc_master"], mc_branch.get(P["mc_master"], br)
    codes = sorted(c for c in P["codes"] if c)
    assigned = set()
    for c in codes:
        assigned |= code_outlets.get(c, set())
        if c.endswith("3ID"):
            assigned |= code_outlets.get(c[:-3], set())
    name = P["dse_name"] or ("" if any(c in LOGIN_ONLY for c in codes) else next((code_name[c] for c in codes if c in code_name), "")) or (codes[0] if codes else pid)
    types = [t for t, _ in info["types"].most_common()]
    row = {
        "person_id": pid, "dse_name": name, "in_master": bool(P["in_master"]),
        "flags": [], "flag_notes": [],
        "is_promotor": pid in promo_persons,        # promotor (PRJAYAIN##): visits are shown but not measured as PJP productivity
        "adhoc_planned": adhoc_by_person[pid]["planned"], "adhoc_actual": adhoc_by_person[pid]["actual"],   # ad-hoc visits at unassigned outlets (not PJP)
        "logins": sorted(info["logins"]), "operator_type": types[0], "operator_types": types,
        "branch": br, "micro_cluster": mc, "raw_branch": info["raw_brs"].most_common(1)[0][0],
        "dso_leader": P["dso_leader"] if P["in_master"] else dso_map.get(mc, "—"),
        "hoa_leader": P["hoa_leader"] if P["in_master"] else hoa_map.get(br, "—"),
        "days_planned": len(op_days_planned[pid]), "days_active": len(op_days_active[pid]),
        "outlets_planned": len(op_outlets_planned[pid]), "outlets_visited": len(op_outlets_visited[pid]),
        "visits_per_active_day": round(S["actual"] / len(op_days_active[pid]), 1) if op_days_active[pid] else 0.0,
        "assigned_outlets": len(assigned), "assigned_visited_mtd": len(assigned & visited_keys_mtd),
        "assigned_not_visited_mtd": len(assigned - visited_keys_mtd),
        "assigned_not_visited_7d": len(assigned - visited_keys_7d), "assigned_not_visited_3d": len(assigned - visited_keys_3d),
        "assigned_coverage_rate": round(len(assigned & visited_keys_mtd) / len(assigned) * 100, 1) if assigned else None,
        "brands": {b: {"planned": bs["planned"], "actual": bs["actual"], "productive": bs["productive"]} for b, bs in op_brand[pid].items()},
    }
    for _k in [name.upper()] + [norm_id(l.split(":", 1)[-1]) for l in row["logins"]]:
        for _r in FLAGS_BY_KEY.get(_k, ()):
            if _r["flag"] not in row["flags"]:
                row["flags"].append(_r["flag"])
            row["flag_notes"].append((_r["note"] + (" · dugaan pemilik: " + _r["dugaan_pemilik"] if _r.get("dugaan_pemilik") else "")).strip())
    row.update(stat_block(S))
    row.update(ent_fields(ent_stats["op"][pid]))
    row["role"] = "DSE" if row["in_master"] else "PROMOTOR TOKO"          # owner, 23 Oct 2026: the 272 DSE of the MASTER file are DSE (AKTIF); every operator outside the master is PROMOTOR TOKO
    row["dse_status"] = "AKTIF" if row["in_master"] else ""
    row["total_checkins"] = row["actual_visits"]
    row["daily"] = daily_series("op", pid)
    row["outlets"] = sorted(
        [{"id": f"{b}:{org}", "b": b, "n": od["n"], "mc": od["mc"], "k": od["k"], "d": "".join(od["d"].get(d, ".") for d in DAYS),
          **({"hy": 1} if entity_map.brand_flag_of(b, org) == "HYBRID" else {}),
          **({"a": "".join("a" if (d in od["ah"] and d not in od.get("pl", ())) else "." for d in DAYS)} if od.get("ah") and any(d in od["ah"] and d not in od.get("pl", ()) for d in DAYS) else {})}      # a = ad-hoc visit (no BEATPLANID) on a day the outlet had no planned stop
         for (b, org), od in op_outlet_days[pid].items()],
        key=lambda o: (o["n"].upper(), o["id"]))
    for _o, ((_b, _org), _od) in zip(row["outlets"], sorted(op_outlet_days[pid].items(), key=lambda kv: (kv[1]["n"].upper(), f"{kv[0][0]}:{kv[0][1]}"))):
        if _od.get("e"):   # e = [[day index, SP pcs, voucher pcs, saldo Rp]] of the visits that carried Sell-In (feeds the per-outlet Effective Call view)
            _o["e"] = [[DAYS.index(d), int(v[0]), int(v[1]), int(v[2])] for d, v in sorted(_od["e"].items()) if d in DAYS]
    dse_list.append(row)
dse_list.sort(key=lambda r: (-r["planned_visits"], r["dse_name"]))
ops_summary = {
    "total": len(dse_list),
    "in_master": sum(1 for d in dse_list if d["in_master"]),
    "canvassers": sum(1 for d in dse_list if not d["is_promotor"]),
    "promotors": sum(1 for d in dse_list if d["is_promotor"]),
    "hybrid_logins": sum(1 for d in dse_list if len({l.split(":")[0] for l in d["logins"]}) > 1),
    "active": sum(1 for d in dse_list if d["actual_visits"]),
    "zero_execution": sum(1 for d in dse_list if d["planned_visits"] and not d["actual_visits"]),
}
print(f"  Operators: {ops_summary}")

# --------------------------------------------------------------------------------------
print("Step 6: Inactivity lists (outlets and DSO-mapped sites)...")


def last_visit_of(dates):
    ds = [x for x in (parse_d(d) for d in dates) if x]
    return max(ds).strftime("%d-%b-%Y") if ds else None


def window_of(dates):
    if not dates: return "mtd"
    if not (dates & DATES_LAST_7D): return "7d"
    if not (dates & DATES_LAST_3D): return "3d"
    return None


unvisited_outlets = []
for k, o in out_meta.items():
    w = window_of(outlet_visit_dates.get(k, set()))
    if not w:
        continue
    unvisited_outlets.append({"k": k, "n": o["name"], "br": o["branch"], "hoa": o["hoa"], "mc": o["mc"], "dso": o["dso"],
                              "kec": o["kec"], "site": o["site"] or "PENDING-NBS", "dse": o["dse"], "w": w,
                              "last": last_visit_of(outlet_visit_dates.get(k, set()))})
unvisited_outlets.sort(key=lambda r: (r["br"], r["mc"], r["n"]))

unvisited_sites = []
for s_key, s_outs in site_outlets.items():
    all_dates = set()
    for k in s_outs:
        all_dates |= outlet_visit_dates.get(k, set())
    w = window_of(all_dates)
    if not w:
        continue
    site_id, mc = s_key.split("::", 1)
    sample = [out_meta[k] for k in s_outs]
    unvisited_sites.append({"site": site_id, "mc": mc, "br": sample[0]["branch"], "hoa": sample[0]["hoa"], "dso": sample[0]["dso"],
                            "kec": Counter(o["kec"] for o in sample).most_common(1)[0][0],
                            "dse": Counter(o["dse"] for o in sample).most_common(1)[0][0],
                            "outlets": len(s_outs), "w": w, "last": last_visit_of(all_dates)})
unvisited_sites.sort(key=lambda r: (r["br"], r["mc"], r["site"]))

group_totals = {"br": {}, "mc": {}, "kec": {}, "dse": {}}
for dim in group_totals:
    outs_by, sites_by = defaultdict(set), defaultdict(set)
    for k, o in out_meta.items():
        g = o["branch"] if dim == "br" else o[dim]
        outs_by[g].add(k)
        if o["site"] and o["site"] != "PENDING-NBS" and o["mc"]:
            sites_by[g].add(f"{o['site']}::{o['mc']}")
    for g in outs_by:
        group_totals[dim][g] = {"outlets": len(outs_by[g]), "sites": len(sites_by[g])}

# --------------------------------------------------------------------------------------
print("Step 7: Sell-In link (computed from data/processed/sellin_feed.json when present)...")
sellin_link = None
if os.path.exists(SELLIN_PATH):
    with open(SELLIN_PATH, encoding="utf-8") as f:
        sf = json.load(f)
    days = sf["metadata"].get("days") or []
    day_lbl = [datetime.strptime(d, "%Y-%m-%d").strftime("%d-%b-%Y") for d in days]
    phys, bal = defaultdict(set), defaultdict(set)      # outlet_key -> set of dates with supply
    for fct in sf["facts"]:
        di, src, okey = fct[0], fct[2], fct[7]
        if okey not in out_meta or di >= len(day_lbl):
            continue
        (phys if src == "P" else bal)[okey].add(day_lbl[di])

    def link(d):
        outl = set(d)
        vis = {k for k in outl if k in outlet_visit_dates}
        same = {k for k in outl if d[k] & outlet_visit_dates.get(k, set())}
        return {"outlets": len(outl), "visited_mtd": len(vis), "same_day": len(same),
                "pct_visited": round(len(vis) / len(outl) * 100, 1) if outl else 0.0,
                "pct_same_day": round(len(same) / len(outl) * 100, 1) if outl else 0.0}
    sellin_link = {"physical": link(phys), "balance": link(bal), "period": f"{days[0]} to {days[-1]}" if days else "",
                   "note": f"Master outlets only; 'visited' = at least one completed check-in {PERIOD_START} to {PERIOD_END}; 'same day' = check-in on a supply day."}
    print(f"  Sell-In link: {sellin_link}")
else:
    print("  sellin_feed.json not found; card will say so.")

# --------------------------------------------------------------------------------------
all_dur = [x for d in daily_stats.values() for x in d["durations"]]
all_dev = [x for d in daily_stats.values() for x in d["deviations"]]
w1_pl = sum(daily_stats[d]["planned"] for d in W1_DAYS); w1_ac = sum(daily_stats[d]["actual"] for d in W1_DAYS)
w2_pl = sum(daily_stats[d]["planned"] for d in W2_DAYS); w2_ac = sum(daily_stats[d]["actual"] for d in W2_DAYS)
W1_AVAIL = [d for d in W1_DAYS if d not in MISSING_DAYS]; W2_AVAIL = [d for d in W2_DAYS if d not in MISSING_DAYS]
w1_rate, w2_rate = w1_ac / max(len(W1_AVAIL), 1), w2_ac / max(len(W2_AVAIL), 1)
PREV7_AVAIL = [d for d in PREV7_DAYS if d not in MISSING_DAYS]
p7_rate = sum(daily_stats[d]["actual"] for d in PREV7_DAYS) / max(len(PREV7_AVAIL), 1)

regional_summary = {
    "total_planned_visits": total_planned, "total_actual_visits": total_actual, "adhoc_visits_no_beatplan": sum(1 for s_ in pjp_stops.values() if s_["ah"] and s_["ci"]),
    "entity": {**ent_fields(sum(ent_stats["day"].values(), Counter())), "entities": len({ek for ek, _ in ent_days}), "rule": "entity-day = one physical outlet per day (Hybrid IM3 + 3ID counted once, credited to the IM3 login's DSE); T = all entity-days, P = days with a beat-plan stop, A = days with ad-hoc check-ins only"},
    "target_hit_rate": round(total_actual / total_planned * 100, 1) if total_planned else 0.0,
    "planned_im3": sum(d["planned_im3"] for d in daily_stats.values()), "planned_3id": sum(d["planned_3id"] for d in daily_stats.values()),
    "im3_visits": sum(d["im3"] for d in daily_stats.values()), "3id_visits": sum(d["3id"] for d in daily_stats.values()),
    "productive_visits": total_productive, "productive_rate": round(total_productive / total_actual * 100, 1) if total_actual else 0.0,
    "productive_phys": sum(d["prod_phys"] for d in daily_stats.values()), "productive_saldo": sum(d["prod_saldo"] for d in daily_stats.values()),
    "productive_rule": f"Effective Call per outlet-day: Sell In SP or VC qty > 0, or Balance Transfer saldo >= Rp {SALDO_MIN_RP:,} (Hybrid outlet: IM3 + 3ID saldo of the day combined; otherwise each sale on its own)", "saldo_min_rp": SALDO_MIN_RP,
    "productive_visits_old_rule": old_rule_productive, "productive_old_rule": f"previous rule (until 12 Nov 2026): SP or VC qty > 0, or saldo > Rp {SALDO_MIN_RP_V1:,} per brand stop",
    "flow_completed": total_flow, "flow_rate": round(total_flow / total_actual * 100, 1) if total_actual else 0.0,
    "sp_qty": int(sum(d["sp_qty"] for d in daily_stats.values())), "vc_qty": int(sum(d["vc_qty"] for d in daily_stats.values())), "saldo_rp": int(sum(d["saldo_rp"] for d in daily_stats.values())),
    "sellin_visits": sum(d["sellin"] for d in daily_stats.values()), "balance_visits": sum(d["balance"] for d in daily_stats.values()),
    "sales_without_checkin": prod_without_ci,
    "total_master_outlets": total_master_outlets, "visited_outlets_mtd": len(visited_keys_mtd),
    "not_visited_mtd": total_master_outlets - len(visited_keys_mtd), "not_visited_7d": total_master_outlets - len(visited_keys_7d),
    "not_visited_3d": total_master_outlets - len(visited_keys_3d),
    "coverage_rate_mtd": round(len(visited_keys_mtd) / total_master_outlets * 100, 1),
    "im3_only_outlets": sum(1 for k in visited_keys_mtd if outlet_visit_brands[k] == {"IM3"}),
    "3id_only_outlets": sum(1 for k in visited_keys_mtd if outlet_visit_brands[k] == {"3ID"}),
    "hybrid_outlets": hybrid(visited_keys_mtd),
    "avg_duration": format_dur(statistics.mean(all_dur) if all_dur else 0), "avg_duration_sec": round(statistics.mean(all_dur), 0) if all_dur else 0,
    "median_duration": format_dur(statistics.median(all_dur) if all_dur else 0),
    "median_deviation_m": round(statistics.median(all_dev), 0) if all_dev else 0,
    "pct_within_100m": round(sum(1 for d in all_dev if d <= 100) / len(all_dev) * 100, 1) if all_dev else 0,
    "pct_within_250m": round(sum(1 for d in all_dev if d <= 250) / len(all_dev) * 100, 1) if all_dev else 0,
    "total_sites": total_sites, "sites_zero_mtd": total_sites - len(sites_with_visit["mtd"]),
    "sites_zero_7d": total_sites - len(sites_with_visit["7d"]), "sites_zero_3d": total_sites - len(sites_with_visit["3d"]),
    "sites_active_mtd": len(sites_with_visit["mtd"]),
    "outside_territory": {"planned": branch_stats[OUTSIDE]["planned"], "actual": branch_stats[OUTSIDE]["actual"],
                          "raw_pairs": len(outside_rows),
                          "top": [{"branch": b, "mc": m, "planned": n} for (b, m), n in outside_rows.most_common(8)]},
    "raw_branch_names": [{"raw": b, "mapped_to": (b if b in master_branches else BRANCH_ALIAS.get(b, OUTSIDE)), "planned": n}
                         for b, n in raw_branch_counter.most_common()],
    "operators": ops_summary,
    "excluded_from_pjp": {
        "rule": "Promotor visits (PRJAYAIN## logins, operator type Promotor) and ad-hoc visits at master outlets without a DSE are shown separately and are not counted as PJP planned / executed / productive visits or as outlet coverage.",
        "promotor": {"persons": len(promo_persons), "planned": x_stats["promo"]["planned"], "actual": x_stats["promo"]["actual"], "productive": x_stats["promo"]["productive"]},
        "adhoc_unassigned": {"master_outlets": len(ADHOC_KEYS), "outlets_visited": len(adhoc_outlets_visited), "planned": x_stats["adhoc"]["planned"],
                             "actual": x_stats["adhoc"]["actual"], "productive": x_stats["adhoc"]["productive"]},
    },
    "sellin_link": sellin_link,
    "growth_wow": {"w1_actual": w1_ac, "w2_actual": w2_ac, "w1_planned": w1_pl, "w2_planned": w2_pl, "w1_days": len(W1_AVAIL), "w2_days": len(W2_AVAIL),
                   "w1_compliance": round(w1_ac / w1_pl * 100, 1) if w1_pl else 0, "w2_compliance": round(w2_ac / w2_pl * 100, 1) if w2_pl else 0,
                   "w1_per_day": round(w1_rate), "w2_per_day": round(w2_rate),
                   "run_rate_growth_pct": round((w2_rate - w1_rate) / w1_rate * 100, 1) if w1_rate else 0.0,
                   "wow_prev_per_day": round(p7_rate), "wow_prev_days": len(PREV7_AVAIL), "wow_pct": round((w2_rate - p7_rate) / p7_rate * 100, 1) if p7_rate else 0.0,
                   "mom_note": "Baseline month (Oct 2026). MoM populates when Sep 2026 logs are ingested."},
}

feed_data = {
    "metadata": {"generated_at": datetime.now().isoformat(timespec="seconds"), "period_start": PERIOD_START, "period_end": PERIOD_END,
                 "days_count": len(DAYS), "business_days": N_BUSINESS_DAYS, "days": DAYS, "missing_days": MISSING_DAYS,
                 "daily_columns": ["planned", "executed", "planned_im3", "executed_im3", "planned_3id", "executed_3id", "productive"], "dates_last_3d": sorted(DATES_LAST_3D), "dates_last_7d": sorted(DATES_LAST_7D),
                 "grain": "PJP stop = (brand, schedule date, BEATPLANID, ORG. ID); executed = Check In Completed; productive = Sell In SP/VC qty > 0 or Balance Transfer saldo > Rp 50,000 (flow_completed = status-only rule)",
                 "contract": "docs/assessments/pjp_journey_plan_report.md"},
    "regional_summary": regional_summary, "daily_timeline": daily_timeline, "branches": branch_list, "micro_clusters": mc_list,
    "dses": dse_list, "unvisited_outlets": unvisited_outlets, "unvisited_sites": unvisited_sites, "group_totals": group_totals,
    # Last completed check-in per master outlet (all visited outlets) so the view can bucket every outlet by days since last visit.
    "last_visit": {k: last_visit_of(d) for k, d in outlet_visit_dates.items()},
}

print(f"Writing {OUTPUT_PATH}...")
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write("// Auto-generated PJP (DSE journey plan) execution feed. Contract: docs/assessments/pjp_journey_plan_report.md\n")
    f.write("var dseVisitsFeed = ")
    json.dump(feed_data, f, ensure_ascii=False)
    f.write(";\n")
print(f"SUCCESS: {OUTPUT_PATH} ({os.path.getsize(OUTPUT_PATH) / 1024:.0f} KB). "
      f"Branch sum planned={sum(b['planned_visits'] for b in branch_list):,} vs regional {total_planned:,}; "
      f"MC sum={sum(m['planned_visits'] for m in mc_list):,}; DSE sum={sum(d['planned_visits'] for d in dse_list if not d['is_promotor']):,} (promotor rows excluded, as in the regional total).")
