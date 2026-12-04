---
name: anc-visit-checklist
description: Antenatal care (ANC) checklist by gestational week - scans, labs, vaccines, injections, physiotherapy and postpartum items, with endocrine add-ons (thyroid, GDM, steroid cover). Use when a patient is pregnant, for "ANC checklist", "what is due at this week of pregnancy", "pregnancy tests schedule", "NT scan / anomaly scan / GTT due", "TT TDaP Anti-D timing", "antenatal plan", "pregnant on levothyroxine", "Betnesol in diabetes".
---

# ANC Visit Checklist (week-by-week)

Use to tell the patient (and the obstetric team) what is due now and next. Endocrine items are **our additions** - the obstetrician owns the obstetric plan.

## Step 1 - Date the pregnancy
- GA from LMP (or EDD / early scan). EDD = LMP + 280 days.
- Run `scripts/anc_due.py --lmp YYYY-MM-DD` (or `--edd`, or `--ga 6+3`), add `--rh-neg` / `--high-risk` as applicable. It prints GA, EDD, items due now and the next block with its date.

## Step 2 - Checklist (Nimaaya Women's Center ANC checklist)

| Weeks | Item | Notes / who |
|---|---|---|
| 10 | High vaginal swab | Multiple gestation, high-risk pregnancy |
| 11-13 | NT scan | |
| 11-13 | Double marker / NIPT | |
| 11-13 | ANC profile | CBC, blood group, TSH, HbA1c/FPG, HIV, HBsAg, VDRL, urine |
| 11-13 | Inj TT (Td) 1st and 2nd dose | 2nd dose 4 weeks after 1st |
| 11-13 | OS tightening (cerclage) | Only if twins, short cervix, precious pregnancy, polyhydramnios |
| 11-13 | Physiotherapy session | |
| 20-22 | Anomaly scan; physiotherapy | |
| 24 | Influvac (influenza) vaccine | |
| 26-28 | GTT (75 g OGTT) | |
| 26-28 | Inj Betnesol (antenatal steroid) | Per obstetrician - see endocrine cover below |
| 26-28 | ICT + Inj Anti-D | Rh-negative mother only |
| 26-28 | Physiotherapy session | |
| 30-32 | Doppler scan; Inj TDaP | |
| 32-40 | NST; DFMC (daily fetal movement count); birth planning; labour physiotherapy | |
| Postpartum | Parenteral iron; Anti-D (Rh-negative); physiotherapy; HPV vaccine | |

## Step 3 - Endocrine add-ons (our layer)

| Situation | Action |
|---|---|
| Known hypothyroid on LT4 | Increase LT4 ~25-30% (≈2 extra doses/week) as soon as pregnancy confirmed; TSH every 4 weeks till 20 wk, then once at 26-32 wk. Target TSH <2.5 (trimester-specific range). Back to pre-pregnancy dose after delivery, TSH at 6 weeks |
| TSH unknown | TSH (± TPO Ab) at first visit / with ANC profile |
| High GDM risk (age ≥35, BMI ≥30 / Asian ≥25, PCOS, prior GDM, FHx, prediabetes) | Early screen at booking (HbA1c / FPG / OGTT); repeat 75 g OGTT at 24-28 wk if normal |
| Pre-existing diabetes | HbA1c <6.5% if safe; folic acid 5 mg; retinal exam each trimester; stop statin/ACEi/ARB; metformin/insulin only |
| Betnesol given and patient has diabetes/GDM | Expect hyperglycaemia for ~72 h after the course: CBG 4-7×/day, raise insulin ~20-40% (or start sliding scale), taper back by day 4-5 |
| Hypocalcaemia / vitamin D deficiency, PTH disease, adrenal insufficiency | Flag for endocrine review each trimester |

## Guardrails
- Do not schedule cerclage, NIPT, Betnesol or Anti-D yourself - list them as "per obstetrician".
- Rh status needed before Anti-D; if unknown, say "check blood group".
- Gestational windows are targets; a missed window (e.g. NT after 13+6) means discuss with obstetrician, not skip silently.
- Live vaccines (MMR, varicella) are contraindicated in pregnancy; HPV is postpartum only.

## Example
Pregnant 6+3 weeks on 125 mcg LT4, TSH 3.86 →
- Thyroid: TSH above 2.5 - increase LT4 (e.g. 150 mcg daily or 125 mcg + 2 extra tablets/week); repeat TSH in 4 weeks.
- `anc_due.py --ga 6+3` → nothing due yet; from 11 wk: NT scan, double marker/NIPT, ANC profile, TT doses, physiotherapy.
- Add early GDM screen if any risk factor.

Source: Nimaaya Women's Center ANC Checklist (White Lotus Medicare); endocrine layer per ATA 2017 thyroid-in-pregnancy and ADA Standards of Care (pregnancy section).
