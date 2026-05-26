# Campaign 1: Distractor Quality Optimization — Results

**Date:** 2026-05-19
**Status:** Complete — Winner integrated into skill v2.1

---

## Experiment Design

Tested 5 distractor generation strategies across 4 questions spanning Fixed Income, Ethics, Equity Valuation, and Derivatives. Each variant produced 2 distractors per question (8 total), scored on: archetype naming, error derivation, plausibility, adversarial resilience, and consistency.

## Results

| Rank | Variant | Mean Score | Std Dev | Delta vs Baseline |
|------|---------|-----------|---------|-------------------|
| 1 | **V5_adversarial** | **8.94** | 0.77 | **+4.82** |
| 2 | V4_genome_seeded | 8.62 | 0.74 | +4.50 |
| 3 | V2_archetype_first | 7.88 | 0.33 | +3.76 |
| 4 | V3_error_derivation | 5.94 | 0.73 | +1.82 |
| 5 | V1_baseline | 4.12 | 0.48 | — |

## Variant Descriptions

- **V1_baseline:** "Create plausible distractors" — no structure, no archetype naming
- **V2_archetype_first:** Select a named archetype BEFORE writing the distractor
- **V3_error_derivation:** Write the calculation ERROR first, then derive the distractor value
- **V4_genome_seeded:** Show 2-3 real CFAI distractors as examples before generating
- **V5_adversarial:** Generate with named archetype → stress-test (try to distinguish from correct by inspection) → iterate if too obvious

## Dimension Analysis

| Dimension | V1 | V2 | V3 | V4 | V5 |
|-----------|----|----|----|----|----|----|
| Archetype naming | 0/8 | 8/8 | 0/8 | 8/8 | 8/8 |
| Error derivation | 0/8 | 8/8 | 8/8 | 6/8 | 6/8 |
| Adversarial testing | 0/8 | 0/8 | 0/8 | 8/8 | 8/8 |
| Consistency | 8/8 | 8/8 | 5/8 | 6/8 | 8/8 |

## Key Insights

1. **Archetype naming is table stakes.** V2 (+3.76) shows that simply requiring a named archetype nearly doubles the score. This should be non-negotiable in any distractor generation approach.

2. **Error derivation alone is not enough.** V3 scores only 5.94 despite requiring specific error identification — without archetype naming, the errors lack structure and the outputs are inconsistent.

3. **Genome seeding is powerful but not the winner.** V4 shows that real CFAI examples calibrate quality effectively (8.62), but V5's adversarial loop edges it out by catching "obviously wrong" values that pass the example-matching filter.

4. **The adversarial step is the differentiator.** V5 wins because after generating with an archetype, it actively tries to break its own distractor. This catches the failure mode where a distractor is technically "derivable from an error" but is so far from the correct answer that no competent candidate would choose it.

5. **V5 has highest variance** (0.77) — the adversarial step sometimes over-tightens, producing distractors that are almost TOO close. This is a better failure mode than too-far, and the reviewer council catches it.

## Integration

The V5_adversarial protocol has been integrated into the vignette-builder skill v2.1 as the **Adversarial Generation Protocol** in §Question Engineering. It replaces the prior "select archetype then generate" approach (equivalent to V2). The 3-step protocol is: (1) Select archetype & derive the error, (2) Adversarial stress-test, (3) Iterate until tight.

Reviewer 3 (Distractor Quality) has been updated to include the adversarial test as a pass/fail criterion.

## Files

- `campaign1_results.json` — Raw scoring data
- `campaign1_distractor_quality.py` — Experiment runner script
- `skill_v2/cfa-vignette-builder/SKILL.md` — Updated skill (v2.1)
- `cfa-vignette-builder.skill` — Re-packaged skill for installation
