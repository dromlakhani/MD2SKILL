#!/usr/bin/env python3
"""Antenatal checklist (Nimaaya Women's Center ANC checklist) - what is due now / next by gestational age.
Usage: anc_due.py --lmp YYYY-MM-DD | --edd YYYY-MM-DD | --ga 6+3  [--today YYYY-MM-DD] [--rh-neg] [--high-risk]"""
import argparse, datetime as dt

PLAN = [  # (from_week, to_week, item, condition)
    (10, 10.9, "High vaginal swab", "high-risk"),
    (11, 13.9, "NT scan", None), (11, 13.9, "Double marker / NIPT", None),
    (11, 13.9, "ANC profile", None), (11, 13.9, "Inj TT 1st dose (Td)", None),
    (11, 13.9, "Inj TT 2nd dose (Td, 4 weeks after 1st)", None),
    (11, 13.9, "OS tightening (cerclage) - only if twins, short cervix, precious pregnancy or polyhydramnios", "high-risk"),
    (11, 13.9, "Physiotherapy session", None),
    (20, 22.9, "Anomaly scan", None), (20, 22.9, "Physiotherapy session", None),
    (24, 24.9, "Influvac (influenza) vaccine", None),
    (26, 28.9, "GTT (75 g OGTT)", None), (26, 28.9, "Inj Betnesol (antenatal steroid) - per obstetrician", None),
    (26, 28.9, "ICT + Inj Anti-D", "rh-neg"), (26, 28.9, "Physiotherapy session", None),
    (30, 32.9, "Doppler scan", None), (30, 32.9, "Inj TDaP", None),
    (32, 40.9, "NST", None), (32, 40.9, "DFMC (daily fetal movement count)", None),
    (32, 40.9, "Birth planning", None), (32, 40.9, "Labour physiotherapy session", None),
]
POSTPARTUM = ["Iron therapy (parenteral)", "Anti-D (Rh-negative mother)", "Physiotherapy session", "HPV vaccine"]

def d(s): return dt.date.fromisoformat(s)
ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--lmp"); g.add_argument("--edd"); g.add_argument("--ga", help="weeks+days, e.g. 6+3")
ap.add_argument("--today"); ap.add_argument("--rh-neg", action="store_true"); ap.add_argument("--high-risk", action="store_true")
a = ap.parse_args()
today = d(a.today) if a.today else dt.date.today()
if a.lmp: lmp = d(a.lmp)
elif a.edd: lmp = d(a.edd) - dt.timedelta(days=280)
else:
    w, _, dd = a.ga.partition("+"); lmp = today - dt.timedelta(weeks=int(w), days=int(dd or 0))
days = (today - lmp).days; ga = days / 7
edd = lmp + dt.timedelta(days=280)
print(f"Today {today:%d %b %Y}: GA {days//7}+{days%7} weeks | EDD {edd:%d %b %Y}")
keep = lambda c: c is None or (c == "rh-neg" and a.rh_neg) or (c == "high-risk" and a.high_risk)
now = [(f, t, i) for f, t, i, c in PLAN if keep(c) and f <= ga <= t]
nxt = [(f, t, i) for f, t, i, c in PLAN if keep(c) and f > ga]
print("\nDUE NOW:" if now else "\nDUE NOW: nothing in the checklist window")
for f, t, i in now: print(f"  - {i} ({int(f)}-{int(t)} wk)")
if nxt:
    w0 = min(f for f, _, _ in nxt)
    print(f"\nNEXT ({int(w0)} wk, from {lmp + dt.timedelta(weeks=w0):%d %b %Y}):")
    for f, t, i in nxt:
        if f == w0: print(f"  - {i}")
if ga >= 37: print("\nPOSTPARTUM: " + "; ".join(POSTPARTUM))
