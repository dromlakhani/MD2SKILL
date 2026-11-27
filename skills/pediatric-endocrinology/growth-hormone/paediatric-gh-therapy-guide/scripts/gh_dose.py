#!/usr/bin/env python3
"""Paediatric GH-deficiency dose calculator (all formulations).
Usage: gh_dose.py <weight_kg> [--severe] [--adjust PCT]
  --severe      start daily rhGH at ~20 mcg/kg/day (severe GHD) instead of ~35
  --adjust PCT  apply an IGF-1-based change, e.g. --adjust -15 or --adjust 10 (daily rhGH)
1 mg somatropin = 3 IU. Sources: UpToDate 'GHD in children: Treatment' (Jul 2026); Genryzon LPD."""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("weight", type=float)
ap.add_argument("--severe", action="store_true")
ap.add_argument("--adjust", type=float, default=0)
ap.add_argument("--eutropin-iu-price", type=float, default=162, help="Eutropin price per IU (Rs; LG direct-to-consumer, Nov 2026)")
a = ap.parse_args()
w = a.weight
mcg_day = 20 if a.severe else 35
f = 1 + a.adjust / 100
daily = w * mcg_day / 1000 * f
print(f"Weight {w} kg" + (f", dose change {a.adjust:+.0f}%" if a.adjust else ""))
print(f"\nDAILY somatropin (Eutropin, Norditropin, Genotropin...) — start {mcg_day} mcg/kg/day"
      + (" (severe GHD)" if a.severe else ""))
print(f"  {daily:.2f} mg/day  = {daily*3:.1f} IU/day  = {daily*7:.2f} mg/week ({daily*7/w:.2f} mg/kg/week)")
print(f"  Usual range 0.16-0.24 mg/kg/week = {w*0.16/7:.2f}-{w*0.24/7:.2f} mg/day")
iu = daily * 3
vol = iu / 4                     # Eutropin: 4 IU vial + 1 mL water -> 4 IU/mL
print(f"\n  EUTROPIN 4 IU vial + 1 mL water = 4 IU/mL -> draw {vol:.2f} mL")
print(f"    U-40 insulin syringe: {iu*10:.0f} units   |   U-100 insulin syringe: {iu*25:.0f} units")
import math
mrp = a.eutropin_iu_price * 4   # one 4 IU vial
single = math.ceil(iu / 4)
print(f"    Cost (Rs {a.eutropin_iu_price:,.0f}/IU = Rs {mrp:,.0f}/vial): if vial discarded after each dose -> {single} vial/day = Rs {single*mrp*30:,.0f}/month, Rs {single*mrp*365:,.0f}/year")
print(f"                          if leftover is usable next day (check leaflet) -> Rs {iu/4*mrp:,.0f}/day, Rs {iu/4*mrp*30:,.0f}/month, Rs {iu/4*mrp*365:,.0f}/year")
if daily * 7 / w > 0.3:
    print("  NOTE: >0.3 mg/kg/week — if IGF-1 still < -1 SD with good adherence, think GH insensitivity")
print("\nWEEKLY long-acting (label doses, no IGF-1 adjustment applied):")
print(f"  Somatrogon (Genryzon) 0.66 mg/kg   = {w*0.66:.1f} mg/week  (pen rounding/cost: somatrogon-prescribing-guide/scripts/dose.py)")
print(f"  Somapacitan           0.16 mg/kg   = {w*0.16:.2f} mg/week")
lona = f"{w*0.24:.2f} mg/week" if w >= 11.5 else "not for <11.5 kg"
print(f"  Lonapegsomatropin     0.24 mg/kg   = {lona}")
