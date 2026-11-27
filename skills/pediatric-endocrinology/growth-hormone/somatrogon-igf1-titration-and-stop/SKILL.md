---
name: somatrogon-igf1-titration-and-stop
description: Follow-up and titration rules for weekly somatrogon (Genryzon) in paediatric GHD — when to draw IGF-1 (day 4 after the dose), interpreting IGF-1 SDS, the 15% dose-reduction rule, 6–12 monthly growth reviews, poor-response check, and when to stop growth treatment (epiphyseal closure, height velocity < 2 cm/year, bone age > 14 girls / > 16 boys). Use when a clinician asks "IGF-1 high on Genryzon", "when to check IGF-1 on weekly GH", "reduce somatrogon dose", "child not growing on somatrogon", or "when to stop growth hormone".
---

# Somatrogon — IGF-1 Titration and Stopping Rules

## Step 1 — Time the IGF-1 correctly
Weekly GH makes IGF-1 rise and fall over the week. **Draw IGF-1 on day 4 after the previous dose** (≈ weekly mean).
- Day 1–2 sample → falsely high; day 6–7 → falsely low. Record the dose day and the sample day.
- Report as **IGF-1 SDS** (use **bone age** for the reference range; same lab where possible).
- Recheck **~4–5 weeks** after starting or after any dose change.

## Step 2 — Act on IGF-1 SDS
| IGF-1 SDS (day 4) | Action |
|---|---|
| < −2 | Check adherence, injection technique, storage, timing of sample; confirm weight-based dose is current |
| 0 to +2 (target: upper half of normal) | **Continue**; recalculate 0.66 mg/kg for new weight |
| −2 to 0 | Continue at label dose if growing well — no up-titration above 0.66 mg/kg/week |
| **> +2** | **Reduce dose by 15 %** → recheck IGF-1 (day 4) after a few weeks; more than one reduction may be needed |
| Persistently > +2 despite reductions, or GH-excess symptoms | Reassess; consider stopping temporarily |

Use `somatrogon-prescribing-guide/scripts/dose.py <kg> --reduce N` for the reduced dose rounded to pen steps.

## Step 3 — Review height every 4–6 months; labs every 6–12 months
- After 4–6 months **height velocity, not IGF-1, is the benchmark**: target **HV > 75th centile** for age/sex during catch-up
- Height, weight, HV (cm/year), height SDS vs mid-parental target
- IGF-1 (day 4), TSH/fT4, cortisol if MPHD, glucose/HbA1c, puberty stage
- Bone age yearly; spine (scoliosis); hip/knee symptoms (SCFE)
- Re-dose by current weight

## Step 4 — Poor response (HV below 75th centile)
IGF-1 low → adherence, technique, storage, sample day, dose for weight, central hypothyroidism (fT4), coeliac/IBD, neutralising antibodies (GH1 deletion). IGF-1 normal/high → wrong diagnosis or IGF-1 resistance. Full table: `paediatric-gh-therapy-guide`.

## Step 5 — Stop growth-promoting treatment when
- **Epiphyses closed**, or
- **Height velocity < 2 cm/year**, or
- **Bone age > 14 years (girls) / > 16 years (boys)** (UpToDate/PES: HV < 2–2.5 cm/year)
Then re-test GH status (> 2/3 with isolated GHD are normal as adults) for **transition**: persistent severe GHD (organic/MPHD, genetic) may need adult-dose GH — somatrogon is not labelled for adults in India; switch to an adult daily somatropin regimen.

## Guardrails
- Never titrate **up** above 0.66 mg/kg/week (not studied).
- Oral oestrogen raises GH needs; the effect is on IGF-1 — titrate by IGF-1, not by oestrogen dose.
- Anti-drug antibodies occur in ~77 % but have **no effect on growth** — don't test or act on them.
- IGF-1 from a non-day-4 sample: interpret only qualitatively.

## Example
11-year-old girl, 32 kg on 21 mg weekly (dose Sunday). IGF-1 drawn Thursday = +2.6 SDS, growing 8 cm/year.
→ Day-4 sample valid; SDS > +2 → **reduce 15 %**: `dose.py 32 --reduce 1` → 18 mg weekly. Recheck day-4 IGF-1 in 4–8 weeks.

---
Source: Genryzon (somatrogon) LPD, Pfizer India, LPDGEN092022 (4.2, 4.4, 4.8, 5.1); UpToDate, Growth hormone deficiency in children: Treatment (updated 10 Jul 2026).
