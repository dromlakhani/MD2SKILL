#!/usr/bin/env python3
"""Somatrogon (Genryzon) weekly dose + cost calculator.
Usage: dose.py <weight_kg> [--reduce N] [--price60 36000] [--price24 RUPEES]
Label: 0.66 mg/kg once weekly SC. 24 mg pen = 0.2-12 mg in 0.2 mg steps;
60 mg pen = 0.5-30 mg in 0.5 mg steps; >30 mg -> two injections at different sites.
A pen must be discarded 28 days after first use -> max 4 weekly doses per pen.
Price: 60 mg pen Rs 36,000 (Dr Lakhani, 25 Nov 2026). 24 mg pen price not known yet.
Source: Genryzon LPD, Pfizer India (LPDGEN092022)."""
import argparse, math

PEN_STEP = {24: 0.2, 60: 0.5}
MAX_DOSES_PER_PEN = 4   # weekly doses on day 0, 7, 14, 21 — pen expires 28 d after first use

def rnd(x, step):
    return round(round(x / step) * step, 2)

def pen_plan(raw, pen):
    step = PEN_STEP[pen]
    dose = max(step, rnd(raw, step))
    if pen == 24 and dose > 12:
        return None                      # 24 mg pen delivers max 12 mg per injection
    shots = [dose] if dose <= 30 else [rnd(dose / 2, step), rnd(dose - rnd(dose / 2, step), step)]
    if dose > pen:
        return None
    per_pen = min(math.floor(pen / dose), MAX_DOSES_PER_PEN)
    pens_year = math.ceil(52 / per_pen)
    return dict(pen=pen, dose=dose, shots=shots, per_pen=per_pen, pens_year=pens_year,
                mg_wasted_pct=round(100 * (1 - dose * per_pen / pen)))

def rs(x):
    """Indian grouping: 1872000 -> Rs 18,72,000"""
    n = str(int(round(x)))
    if len(n) > 3:
        head, tail = n[:-3], n[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        n = ",".join(parts) + "," + tail
    return "Rs " + n

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("weight", type=float)
    ap.add_argument("--reduce", type=int, default=0, help="number of 15%% reductions already applied")
    ap.add_argument("--price60", type=float, default=36000, help="price of one 60 mg pen (Rs)")
    ap.add_argument("--price24", type=float, default=None, help="price of one 24 mg pen (Rs), if known")
    a = ap.parse_args()
    raw = 0.66 * a.weight * (0.85 ** a.reduce)
    print(f"Weight {a.weight} kg -> calculated {raw:.2f} mg/week" + (f" (after {a.reduce} x 15% reduction)" if a.reduce else ""))
    preferred = 24 if raw <= 12 else 60
    for pen in (preferred, 60 if preferred == 24 else None):
        if pen is None:
            continue
        p = pen_plan(raw, pen)
        if not p:
            continue
        tag = "PREFERRED" if pen == preferred else "alternative"
        print(f"\n[{tag}] {pen} mg/1.2 mL pen ({PEN_STEP[pen]} mg steps)")
        print(f"  Prescribe: {p['dose']} mg SC once weekly"
              + (f" as {' + '.join(str(s) + ' mg' for s in p['shots'])} at two sites" if len(p['shots']) > 1 else ""))
        print(f"  Weekly doses per pen: {p['per_pen']} (~{p['mg_wasted_pct']}% of pen discarded) -> {p['pens_year']} pens/year")
        price = a.price60 if pen == 60 else a.price24
        if price:
            yr = p['pens_year'] * price
            print(f"  Cost: {rs(price)}/pen -> {rs(price / p['per_pen'])}/week, {rs(yr / 12)}/month, {rs(yr)}/year")
        else:
            print("  Cost: 24 mg pen price not known — pass --price24")
