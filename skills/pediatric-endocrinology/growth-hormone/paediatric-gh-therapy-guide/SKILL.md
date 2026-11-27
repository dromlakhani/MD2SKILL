---
name: paediatric-gh-therapy-guide
description: End-to-end guide to growth hormone treatment in children with GH deficiency — choosing daily somatropin (Eutropin, Norditropin, Genotropin) vs weekly long-acting GH (somatrogon/Genryzon, somapacitan, lonapegsomatropin), weight-based starting dose (calculator script, mg and IU), IGF-1-based dose titration (target 0 to +2 SD), judging growth response, work-up of poor response, pubertal dosing, when to stop and retest for transition, and adjuncts (GnRH agonist, aromatase inhibitor). Use when a clinician asks "start growth hormone", "GH dose for X kg", "daily vs weekly GH", "IGF-1 low/high on GH", "child not growing on GH", "increase GH in puberty", "when to stop GH", or "letrozole with GH".
---

# Paediatric GH Deficiency — Treatment Guide

**Treat every child with confirmed GHD and open epiphyses** (Grade 1B). Start **as early as possible** — younger age, greater bone-age delay and more severe GHD predict a bigger response.

## Step 1 — Before starting
- Confirmed GHD; bone age; height SDS vs **mid-parental target**; height velocity (HV)
- MPHD? → fT4 (not TSH alone) and 8–9 am cortisol; replace first
- After cancer/craniopharyngioma: guidelines suggest **12 months** off cancer therapy, tumour inactive
- Safety baseline and contraindications: `gh-therapy-safety-monitor`

## Step 2 — Choose formulation and dose
Run: `python3 scripts/gh_dose.py <kg> [--severe] [--adjust ±PCT]`
| Product | Dose | Notes |
|---|---|---|
| **Daily somatropin** (Eutropin etc.) | **0.16–0.24 mg/kg/week** ÷ 7 = **20–35 mcg/kg/day** SC | Usual start ~35 mcg/kg/day; **severe GHD ~20** (very sensitive). Daily beats 3×/week; evening optional |
| **Somatrogon** (Genryzon) | 0.66 mg/kg/week | ≥ 3 y — `somatrogon-prescribing-guide` (pens, cost) |
| Somapacitan | 0.16 mg/kg/week | ≥ 2.5 y |
| Lonapegsomatropin | 0.24 mg/kg/week | ≥ 1 y and ≥ 11.5 kg |
**Eutropin (LG Chem) in practice:** 4 IU (1.33 mg) vial + 1 mL water for injection → **4 IU/mL**.
| Dose | Volume | U-40 insulin syringe | U-100 insulin syringe |
|---|---|---|---|
| 1 IU | 0.25 mL | 10 units | 25 units |
| Any dose | IU ÷ 4 mL | **IU × 10** units | **IU × 25** units |
Price: **Rs 162 per IU** (LG direct-to-consumer, Nov 2026) = Rs 648/vial; box MRP Rs 1,700 (2019). Script prints volume, syringe units and cost.
Confirm the syringe type with the family — U-40 vs U-100 mix-ups give a 2.5-fold dose error.

Weekly products give similar HV and height SDS gain to daily GH (meta-analysis), but **more BMI gain** and more IGF-1 > +2 SD. Choose by adherence, cost (`somatrogon-prescribing-guide`) and family preference. 1 mg = 3 IU.

## Step 3 — Titrate by IGF-1 (first 4–6 months)
Check IGF-1 **~4–5 weeks after starting or any dose change**. Use IGF-1 SDS for **bone age**.
| Sampling | Daily GH: any time · Somatrogon: day 4 (96 h) · Somapacitan: day 2 or 4 · Lonapeg: day 4.5 |
|---|---|

| IGF-1 SDS | Action |
|---|---|
| **> +2** | **Reduce 10–20 %** (PES guideline; somatrogon label: 15 %) |
| **0 to +2** (target: upper half) | Keep dose |
| **< 0** | Daily GH: **increase 10–20 %** (author practice, not PES-endorsed; somatrogon label allows no increase) |
| < −1 SD on > 0.3 mg/kg/week with good adherence | Suspect **GH insensitivity** |

After 4–6 months, **HV — not IGF-1 — is the main benchmark**. Then IGF-1 every 6–12 months.

## Step 4 — Judge growth response
- Height every **4–6 months** (2–3 months in infants); calculate HV
- Adequate catch-up: **HV > 75th centile for age and sex**, until height reaches the mid-parental centile
- Re-dose by weight at each visit

## Step 5 — Poor response: sort by IGF-1
| IGF-1 | Causes to check |
|---|---|
| **Low (< 0 SD)** | Missed doses/technique/storage · dose too low · mild GH insensitivity · **neutralising antibodies** (good 3–6 months then HV falls; GH1 deletion, IGHD IA → mecasermin) · **central hypothyroidism** (fT4) · coeliac, IBD, chronic disease |
| **Normal/high (> 0 SD)** | Wrong diagnosis (not GHD) · IGF-1 receptor defect (rare) |

## Step 6 — Puberty
High-dose GH in puberty (70–100 mcg/kg/day) gave ~3.6 cm extra in one trial but **guidelines advise against routine use** (IGF-1 excess, ankle swelling, hip pain, cost). Treating well **before** puberty is better.
**GnRH agonist / aromatase inhibitor** to delay fusion: **not generally recommended**; AIs never in girls.

## Step 7 — When to stop and transition
- Stop when **HV < 2–2.5 cm/year** (or epiphyses fused; somatrogon label: bone age > 14 girls / > 16 boys)
- **Retest GH** off treatment: > 2/3 with **isolated idiopathic GHD are normal** as adults
- Usually **permanent**: genetic, structural (e.g. optic nerve hypoplasia), organic (tumour, surgery, cranial irradiation), MPHD → adult-dose GH for bone, body composition, lipids
- Consider continuing until skeletal maturity to maximise peak bone mass

## Guardrails
- Never judge long-acting GH IGF-1 without the **day since last dose**.
- Never increase somatrogon above 0.66 mg/kg/week.
- Hip/knee pain or headache on GH → `gh-therapy-safety-monitor`.

## Example
7-year-old girl, 20 kg, isolated GHD, peak GH 4, family prefers daily injections.
→ `gh_dose.py 20` → **0.7 mg (2.1 IU) SC daily** = Eutropin 0.52 mL = **21 units on a U-40** or **52 units on a U-100** syringe. IGF-1 at 5 weeks = +2.4 SD → reduce 15 % → 0.6 mg daily. HV 9.5 cm/year at 6 months (> 75th centile) → continue; IGF-1 yearly.

---
Source: Rogol AD, Richmond Padilla EJ. Growth hormone deficiency in children: Treatment. UpToDate (topic updated 10 Jul 2026); Grimberg A et al. PES guidelines, Horm Res Paediatr 2016;86:361; Genryzon LPD (Pfizer India); Eutropin 4 IU carton (LG Chem) and Dr Lakhani's teaching notes.
