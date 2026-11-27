---
name: somatrogon-prescribing-guide
description: Bedside prescribing guide for somatrogon (Genryzon, Pfizer — once-weekly long-acting growth hormone, 24 mg and 60 mg pre-filled pens) in children ≥3 years with growth hormone deficiency — eligibility, contraindications, weight-based 0.66 mg/kg/week dose with pen choice and rounding (calculator script), switching from daily somatropin (Eutropin, Norditropin, Genotropin), missed dose, changing the injection day, storage and injection teaching. Use when a clinician asks "start somatrogon", "Genryzon dose for X kg", "switch daily GH to weekly", "which Genryzon pen", "missed weekly GH dose", or "how to store Genryzon".
---

# Somatrogon (Genryzon) — Prescribing Guide

Long-acting GH (hGH fused to CTP), **once weekly SC**. Indication (India LPD): **children and adolescents ≥ 3 years with growth disturbance due to insufficient GH secretion (GHD)**. Specialist-initiated.

## Step 1 — Confirm eligibility
- GHD confirmed (stimulation tests ± MRI pituitary), age **≥ 3 years**, **epiphyses open** (bone age)
- Baseline: height, weight, height velocity, bone age, IGF-1, TSH/fT4, morning cortisol (if MPHD), HbA1c/glucose, puberty stage, spine exam (scoliosis), **fundoscopy**
- No data: < 3 years, renal or hepatic impairment, > 65 years

## Step 2 — Rule out (do NOT start)
| Contraindication | Note |
|---|---|
| Active tumour | Intracranial lesion must be inactive; antitumour therapy completed |
| Closed epiphyses | Not for growth promotion |
| Acute critical illness | After open-heart / abdominal surgery, multiple trauma, acute respiratory failure |
| Hypersensitivity to somatrogon or excipients (incl. metacresol) | |
| Prader-Willi with severe obesity, airway obstruction / sleep apnoea, or respiratory infection | Not a label indication; sudden-death risk — assess first |

## Step 3 — Calculate the dose
**0.66 mg/kg body weight once weekly SC.** Run the calculator:
```
python3 scripts/dose.py <weight_kg> [--reduce N]
```
| Weekly dose | Pen | Steps |
|---|---|---|
| ≤ 12 mg | **24 mg/1.2 mL** | 0.2 mg (0.2–12 mg) |
| > 12 – 30 mg | **60 mg/1.2 mL** | 0.5 mg (0.5–30 mg) |
| > 30 mg (weight > ~45 kg) | 60 mg pen | **Two injections, different sites** |

Recalculate as the child gains weight (each review).

## Step 3b — Cost of therapy (same script)
**60 mg pen = Rs 36,000** (Dr Lakhani, Nov 2026); 24 mg pen price not yet known (`--price24`).
A pen is discarded **28 days after first use → at most 4 weekly doses per pen**, so cost depends on
how many whole doses fit in a pen, not on mg used. Leftover drug is wasted.
| Weight | Weekly dose | Doses/pen (60 mg) | Pens/year | Cost/year |
|---|---|---|---|---|
| 15 kg | 10 mg | 4 | 13 | Rs 4,68,000 |
| 24 kg | 16 mg | 3 | 18 | Rs 6,48,000 |
| 32 kg | 21 mg | 2 | 26 | Rs 9,36,000 |
| 50 kg | 33 mg (2 shots) | 1 | 52 | Rs 18,72,000 |
Cost jumps at thresholds (15, 20, 30 mg/week) — tell families the cost **rises as the child grows**.

## Step 4 — Switching from daily somatropin
Stop daily GH (e.g. Eutropin, Norditropin). **Start somatrogon 0.66 mg/kg/week the day after the last daily injection.** Do not convert from the daily dose — always weight-based.

## Step 5 — Teach the family
- Same day each week, any time of day; **abdomen, thighs, buttocks or upper arms** — rotate sites
- **Missed dose:** give within **3 days** of the scheduled day, then resume the usual day. If > 3 days, skip and give the next dose on schedule
- **Changing the weekly day:** keep **≥ 3 days** between two doses
- Injection-site pain/redness is common (mostly first 6 months) — not a reason to stop
- Report limp / hip or knee pain, severe headache or vision change, abdominal pain, excessive thirst

## Step 6 — Storage
- Fridge **2–8 °C**, never freeze, keep cap on (light). Unopened shelf life 3 years
- After first use: **28 days**, back in fridge after each dose
- May stay ≤ 32 °C for ≤ 4 h per injection, **max 5 times**; discard if > 32 °C, > 4 h out, or used 5 times
- Solution clear to slightly light yellow; don't shake; one pen per patient — never shared

## Guardrails
- Not interchangeable dose-for-dose with daily GH; not studied above 0.66 mg/kg/week
- Glucocorticoid-treated hypoadrenal patients may need a **higher hydrocortisone dose** after starting GH
- Check thyroid function after starting (central hypothyroidism may be unmasked)
- Girls on **oral oestrogen** may need higher doses — use IGF-1 (see `somatrogon-igf1-titration-and-stop`)
- Safety follow-up: `gh-therapy-safety-monitor`; daily GH and overall plan: `paediatric-gh-therapy-guide`

## Example
8-year-old boy, 24 kg, isolated GHD, bone age 6.5, on Eutropin 0.8 mg daily.
→ `dose.py 24` → 15.84 mg → **16 mg SC weekly, 60 mg pen** (3 doses per pen). Last daily dose Sunday → first weekly dose **Monday**. IGF-1 at 4 days post-dose at 3 months; review height velocity at 6 months.

---
Source: Genryzon (somatrogon) Local Product Document, Pfizer India, LPDGEN092022 (sections 4.1–4.9, 6, 8.4).
