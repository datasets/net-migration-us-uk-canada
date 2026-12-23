"""Build the net migration CSVs from the frozen official files in archive/.

Run from the repo root: python3 scripts/build.py  (needs openpyxl)
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
MONTH_END = {3: 31, 6: 30, 9: 30, 12: 31}


def per_1000(net, pop):
    return f"{net / pop * 1000:.2f}"


def us_rows():
    rows = []
    for fname, vintage, years in [
        ("nst-est2020-alldata.csv", "Vintage 2020", range(2011, 2021)),
        ("NST-EST2026-ALLDATA.csv", "Vintage 2026", range(2021, 2027)),
    ]:
        with open(A / fname, encoding="latin-1") as f:
            us = next(r for r in csv.DictReader(f) if r["NAME"] == "United States")
        for y in years:
            net = int(us[f"INTERNATIONALMIG{y}"])
            pop = int(us[f"POPESTIMATE{y}"])
            rows.append(dict(
                country="United States", year_ending=f"{y}-06-30",
                period=f"Jul {y - 1} to Jun {y}", net_migration=net,
                population=pop, net_migration_per_1000=per_1000(net, pop),
                source=f"US Census Bureau, population estimates {vintage}",
                status="estimate"))
    return rows


def uk_table1():
    ws = openpyxl.load_workbook(A / "ons-ltim-ye-jun2026.xlsx", read_only=True, data_only=True)["1"]
    out = defaultdict(dict)
    for r in ws.iter_rows(values_only=True):
        if r[0] not in ("Immigration", "Emigration", "Net migration") or not r[1]:
            continue
        m = re.match(r"YE (\w{3}) (\d{2})\s*(.*)", r[1])
        mon, yy, flags = MONTHS[m.group(1)], 2000 + int(m.group(2)), m.group(3).split()
        key = f"{yy}-{mon:02d}-{MONTH_END[mon]}"
        flow = {"Immigration": "immigration", "Emigration": "emigration", "Net migration": "net"}[r[0]]
        out[key].update({f"{flow}_all": r[2], f"{flow}_british": r[3], f"{flow}_eu": r[4], f"{flow}_non_eu": r[5]})
        out[key]["status"] = "provisional" if "P" in flags else "estimate"
    return dict(sorted(out.items()))


def uk_pop():
    with open(A / "ons-ukpop.csv") as f:
        return {int(r[0]): int(r[1]) for r in csv.reader(f) if re.fullmatch(r"\d{4}", r[0])}


def uk_rows(t1):
    pop = uk_pop()
    rows = []
    for key, v in t1.items():
        y, mon = int(key[:4]), int(key[5:7])
        if mon != 6:
            continue
        rows.append(dict(
            country="United Kingdom", year_ending=key, period=f"Jul {y - 1} to Jun {y}",
            net_migration=v["net_all"], population=pop[y],
            net_migration_per_1000=per_1000(v["net_all"], pop[y]),
            source="ONS long-term international migration, provisional, YE June 2026 (Table 1)",
            status=v["status"]))
    return rows


def statcan(fname):
    with open(A / fname, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def canada_net(recs):
    """Net international migration = immigrants - net emigration + net non-permanent residents."""
    by = defaultdict(dict)
    for r in recs:
        by[r["REF_DATE"]][r["Components of population growth"]] = int(r["VALUE"]) if r["VALUE"] else None
    out = {}
    for k, c in by.items():
        if None in (c.get("Immigrants"), c.get("Net emigration"), c.get("Net non-permanent residents")):
            continue
        out[k] = dict(c, net=c["Immigrants"] - c["Net emigration"] + c["Net non-permanent residents"])
    return out


def ca_status(year_ending):
    """Statistics Canada table notes (Dec 2026): components final to 2022/2023, updated for 2023/2024 and 2024/2025, preliminary from 2025/2026."""
    return "preliminary" if year_ending >= 2026 else "updated" if year_ending >= 2024 else "final"


def ca_quarter_status(quarter):
    """Table 17-10-0040 notes (16 Dec 2026): final to June 2023, updated to March 2026, preliminary from April 2026."""
    return "preliminary" if quarter >= "2026-04" else "updated" if quarter >= "2023-07" else "final"


def ca_rows():
    pop = {r["REF_DATE"]: int(r["VALUE"]) for r in statcan("statcan-17100009-canada.csv")}
    rows = []
    for k, c in sorted(canada_net(statcan("statcan-17100008-canada.csv")).items()):
        y = int(k.split("/")[1])
        p = pop[f"{y}-07-01"]
        rows.append(dict(
            country="Canada", year_ending=f"{y}-06-30", period=f"Jul {y - 1} to Jun {y}",
            net_migration=c["net"], population=p, net_migration_per_1000=per_1000(c["net"], p),
            source="Statistics Canada, table 17-10-0008-01", status=ca_status(y)))
    return rows


def ca_quarterly():
    rows = []
    for k, c in sorted(canada_net(statcan("statcan-17100040-canada.csv")).items()):
        rows.append(dict(
            quarter_start=f"{k}-01", immigrants=c["Immigrants"], net_emigration=c["Net emigration"],
            net_non_permanent_residents=c["Net non-permanent residents"],
            net_international_migration=c["net"],
            status=ca_quarter_status(k)))
    return rows


def write(name, rows):
    with open(D / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))


if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    t1 = uk_table1()
    write("net-migration-annual.csv", us_rows() + uk_rows(t1) + ca_rows())
    cols = [f"{fl}_{g}" for fl in ("immigration", "emigration", "net") for g in ("all", "british", "eu", "non_eu")]
    write("uk-rolling-by-nationality.csv",
          [dict(year_ending=k, **{c: v[c] for c in cols}, status=v["status"]) for k, v in t1.items()])
    write("canada-quarterly.csv", ca_quarterly())
