# Campaign 3: Difficulty Calibration — Results

**Date:** 2026-05-20
**Status:** Complete — Winner integrated into skill v2.3

---

## Experiment Design

Tested 5 difficulty calibration instruction variants on Economics (covered interest rate parity). Each variant generated questions at 3 target difficulties: Easy (p=0.75), Moderate (p=0.60), Hard (p=0.40). Scored on 5 dimensions measuring how well the generated question matches its target difficulty.

### Scoring Dimensions

| Dimension | Weight | What it measures |
|-----------|--------|-----------------|
| D1: Target alignment | 30% | Predicted p-value closeness to target |
| D2: Lever consistency | 20% | Internal consistency of step count, Bloom's, trap data, noise with target |
| D3: Distractor spread | 20% | Option spread appropriate for difficulty level |
| D4: Bloom's match | 15% | Cognitive level matches difficulty target |
| D5: Monotonicity | 15% | Difficulty increases monotonically across Easy < Moderate < Hard |

## Results

| Rank | Variant | Composite | Easy | Moderate | Hard | D5:Mono | Avg |p-diff| |
|------|---------|-----------|------|----------|------|---------|-----------|
| 1 | **V5_levers_plus_audit** | **8.64** | 8.20 | 8.50 | 8.50 | 10.00 | **0.013** |
| 2 | V2_lever_settings | 8.47 | 8.20 | 8.20 | 8.20 | 10.00 | 0.033 |
| 3 | V4_genome_comparative | 8.47 | 8.20 | 8.20 | 8.20 | 10.00 | 0.023 |
| 4 | V3_target_pvalue | 8.38 | 7.90 | 8.20 | 8.20 | 10.00 | 0.030 |
| 5 | V1_baseline | 7.49 | 7.90 | 7.30 | 5.94 | 10.00 | 0.090 |

### P-Value Alignment Detail

| Variant | Easy (→0.75) | Moderate (→0.60) | Hard (→0.40) | Avg |p-diff| |
|---------|------------|----------------|------------|-----------|
| V5_levers_plus_audit | 0.77 | 0.59 | 0.39 | 0.013 |
| V4_genome_comparative | 0.78 | 0.62 | 0.38 | 0.023 |
| V3_target_pvalue | 0.80 | 0.58 | 0.42 | 0.030 |
| V2_lever_settings | 0.78 | 0.55 | 0.38 | 0.033 |
| V1_baseline | 0.82 | 0.68 | 0.52 | 0.090 |

## Variant Descriptions

- **V1_baseline:** "Generate an [EASY/MODERATE/HARD] question" — label only, no lever guidance
- **V2_lever_settings:** Explicit 7-lever settings table (steps, Bloom's, distractor proximity, trap data, exhibit complexity, concept integration, noise ratio) mapped to each difficulty level
- **V3_target_pvalue:** Target p-value with a calibration table mapping p-values to lever settings
- **V4_genome_comparative:** Real CFAI question examples at each difficulty level with descriptions
- **V5_levers_plus_audit:** V2's lever settings + a mandatory 5-step post-generation difficulty audit that checks actual steps, distractor spread, trap count, Bloom's match, and estimated p-value — with a revision threshold of |diff| > 0.10

## Key Insights

1. **The post-generation audit is the differentiator.** V5 (8.64, avg |diff|=0.013) outperforms V2 (8.47, avg |diff|=0.033) despite using identical lever settings. The audit catches post-hoc drift — the model sets levers correctly in the plan but sometimes generates content that doesn't fully match. The audit step costs minimal tokens and catches the most impactful misalignments.

2. **Baseline systematically makes hard questions too easy.** V1's hard question has predicted p=0.52 vs target 0.40 — a 0.12 overshoot. Without explicit lever constraints, the model defaults to moderate difficulty regardless of label. This is the single biggest failure mode in naive difficulty calibration.

3. **Lever settings are necessary but not sufficient.** V2 gets the structure right (lever consistency = 10.00 everywhere) but still shows some p-value drift. The audit catches what the levers miss — cases where, for example, the model planned 2 steps but the solution actually requires only 1.5 reasoning operations.

4. **Genome examples match levers for second place.** V4 (8.47) ties V2 — real CFAI examples calibrate difficulty as well as abstract lever settings, but neither matches V5's audit precision.

5. **All variants achieve perfect monotonicity.** D5=10.00 across the board. Even V1 produces Easy > Moderate > Hard ordering — the model understands directional difficulty even without calibration tools. The challenge is magnitude, not direction.

## Integration

The V5 approach has been integrated into the skill workflow as **§Difficulty Audit** — a 5-item self-check that runs after drafting (step 6 of 11 in the Quick-Start Workflow). The audit includes:
1. Count actual reasoning steps vs target
2. Measure distractor spread vs target range
3. Count trap data elements vs target
4. Verify Bloom's level vs target
5. Estimate predicted p-value using the lever model; revise if |diff| > 0.10

The existing Reviewer 6 (Difficulty Calibrator) remains as a second-pass check during the reviewer council.

## Files

- `campaign3_results.json` — Raw scoring data
- `campaign3_difficulty_calibration.py` — Experiment runner script
- `skill_v2/cfa-vignette-builder/SKILL.md` — Updated skill (v2.3)
