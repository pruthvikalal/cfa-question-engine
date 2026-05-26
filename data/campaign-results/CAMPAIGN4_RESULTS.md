# Campaign 4: Plan Quality — Results

**Date:** 2026-05-20
**Status:** Complete — Winner integrated into skill v2.4

---

## Experiment Design

Tested 5 question planning variants on Financial Reporting & Analysis (pension accounting under IFRS). Each variant produced a 4-question vignette. Scored on 6 dimensions measuring both plan quality and downstream generation quality.

### Scoring Dimensions

| Dimension | Weight | What it measures |
|-----------|--------|-----------------|
| D1: Plan completeness | 10% | All plan fields present (LOS, Bloom's, solution path, distractors, data reqs, etc.) |
| D2: Solution-first | 15% | Full solution derived before vignette construction |
| D3: Distractor planning | 20% | Archetypes, error catalog IDs, adversarial checks in plan |
| D4: Data mapping | 15% | Required/Trap/Noise mapped, zero orphans, noise in 10–15% range |
| D5: Cross-question coherence | 15% | Concept diversity, Bloom's spread, stem variety, position distribution |
| D6: Downstream quality | 25% | Reviewer composite score of the resulting vignette (the ultimate signal) |

## Results

| Rank | Variant | Composite | D1 | D2 | D3 | D4 | D5 | D6 (Reviewer↓) |
|------|---------|-----------|----|----|----|----|----|----|
| 1 | **V5_plan_datamap_coherence** | **9.75** | 10.00 | 10.00 | 10.00 | 10.00 | 9.50 | **9.30** |
| 2 | V4_plan_plus_datamap | 9.71 | 10.00 | 10.00 | 10.00 | 10.00 | 9.70 | 9.00 |
| 3 | V3_current_template | 9.37 | 10.00 | 10.00 | 9.50 | 9.00 | 9.70 | 8.65 |
| 4 | V2_minimal_plan | 5.68 | 3.00 | 9.25 | 3.00 | 1.25 | 8.30 | 7.85 |
| 5 | V1_no_plan | 3.16 | 0.00 | 3.88 | 1.25 | 0.00 | 3.50 | 7.20 |

### Downstream Impact

| Variant | Reviewer Score | Delta vs No-Plan |
|---------|---------------|-----------------|
| V5_plan_datamap_coherence | 9.30 | **+2.10** |
| V4_plan_plus_datamap | 9.00 | +1.80 |
| V3_current_template | 8.65 | +1.45 |
| V2_minimal_plan | 7.85 | +0.65 |
| V1_no_plan | 7.20 | — |

## Variant Descriptions

- **V1_no_plan:** Direct generation — "write a vignette with 4 questions." No planning step.
- **V2_minimal_plan:** Brief plan with only LOS and correct answer per question.
- **V3_current_template:** Full structured plan with all 12 fields (LOS, Bloom's, difficulty, stem pattern, full solution, 2 distractors with archetypes + error IDs + adversarial checks, data requirements, exhibit dependency, genome refs).
- **V4_plan_plus_datamap:** V3 + explicit Vignette Data Map table listing every data point, its category (Required/Trap/Noise), which question uses it, and where it appears.
- **V5_plan_datamap_coherence:** V4 + Cross-Question Coherence Audit (7 checks: concept diversity, Bloom's distribution, difficulty spread, stem variety, archetype diversity, answer positions, narrative arc).

## Key Insights

1. **Planning has the largest downstream impact of any campaign.** The +2.10 reviewer composite improvement (V5 vs V1) exceeds Campaign 1's +4.82 in distractor score but on a broader measure. Planning affects everything — style, accuracy, difficulty, coherence — not just one dimension.

2. **The jump from no plan to any plan is massive.** V1→V2 improves reviewer composite by +0.65 from just knowing the LOS and correct answer. This confirms the "solution-first" principle: knowing the answer before writing the vignette prevents data inconsistencies and orphan information.

3. **The current template (V3) is strong but leaves value on the table.** V3's 8.65 reviewer composite is good, but V4's data map pushes it to 9.00 by eliminating orphan data and tightening the trap/noise split. The data map is a simple table — it takes 2 minutes to write but prevents the most common vignette construction errors.

4. **The coherence audit catches the subtlest failures.** V4→V5 is only +0.30 in reviewer composite, but it addresses failure modes that no other check catches: concept repetition (3 of 4 questions testing the same formula), monotonous difficulty (all moderate), and stem pattern monotony (all "closest to:"). These are the failures that make a vignette feel "machine-generated" — technically correct but lacking the variety of real CFAI exams.

5. **No-plan generation's biggest failure is concept repetition.** V1 produced 3 of 4 questions testing "pension expense components" — different numbers but the same concept. This is the single most tell-tale sign of unplanned AI generation and the primary thing the coherence audit prevents.

6. **D4 (data mapping) is the biggest discriminator between V3 and V4.** V3 scores 9.00 on data mapping (it identifies Required/Trap/Noise per question) but V4 scores 10.00 because the explicit data map catches orphan data and verifies noise ratios. V3 had 1 orphan data point; V4 had 0.

## Integration

Two additions to the skill's §Question Plan section:

**1. Vignette Data Map** — A table created after all 4 question plans, listing every data point that will appear in the vignette with its category, usage, and location. Verified against 5 checks: no orphans, Required used, Trap feeds exactly one distractor, noise at 10–15%, data sequence follows question order.

**2. Cross-Question Coherence Audit** — A 7-check audit run after the data map: concept diversity, Bloom's distribution, difficulty spread, stem variety, archetype diversity (raised from 3 to 4 minimum), answer positions, narrative arc.

The Plan Checklist has been expanded from 8 to 10 items to include both additions.

## Files

- `campaign4_results.json` — Raw scoring data
- `campaign4_plan_quality.py` — Experiment runner script
- `skill_v2/cfa-vignette-builder/SKILL.md` — Updated skill (v2.4)
