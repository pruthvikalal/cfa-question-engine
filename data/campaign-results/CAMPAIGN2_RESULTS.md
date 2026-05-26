# Campaign 2: CFAI Style Matching — Results

**Date:** 2026-05-20
**Status:** Complete — Winner integrated into skill v2.3

---

## Experiment Design

Tested 5 style instruction variants on a Fixed Income vignette (corporate bond credit analysis with OAS-based relative value). Each variant produced a vignette paragraph + exhibit + 2 question stems. Scored on 7 dimensions of CFAI voice compliance.

### Scoring Dimensions

| Dimension | Weight | What it measures |
|-----------|--------|-----------------|
| D1: Register | 20% | Formal-professional (no contractions, colloquialisms, intensifiers, hedging) |
| D2: Person/Tense | 15% | Third-person exclusive, present tense for scenario |
| D3: Sentence Metrics | 15% | Average 15–20 words, max ≤35, no nested subordination |
| D4: Word Choice | 15% | CFAI-preferred vocabulary |
| D5: Stem Lead-ins | 15% | Canonical CFAI phrases ("is closest to:", "is most likely:", etc.) |
| D6: Number Format | 10% | Currency $X.XX, percentages X.X%, basis points integer + bps |
| D7: Exhibit Format | 10% | Bold title, units in headers, text left / numbers right, in-text reference |

## Results

| Rank | Variant | Composite | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
|------|---------|-----------|----|----|----|----|----|----|-----|
| 1 | **V3_explicit_rules** | **9.66** | 10.00 | 10.00 | 9.50 | 8.60 | 10.00 | 10.00 | 9.50 |
| 2 | V4_genome_anchored | 9.63 | 10.00 | 10.00 | 9.50 | 8.60 | 10.00 | 9.70 | 9.50 |
| 3 | V5_rules_plus_revision | 9.63 | 10.00 | 10.00 | 9.50 | 8.60 | 10.00 | 9.70 | 9.50 |
| 4 | V2_vague | 9.05 | 10.00 | 10.00 | 9.50 | 8.50 | 6.00 | 10.00 | 9.50 |
| 5 | V1_baseline | 6.89 | 4.00 | 10.00 | 9.50 | 7.10 | 2.00 | 10.00 | 8.00 |

## Variant Descriptions

- **V1_baseline:** No style guidance at all — just "write a CFA Level II vignette"
- **V2_vague:** "Write in official CFAI exam style" — no specific rules
- **V3_explicit_rules:** Full voice guide rules inlined — register, person/tense, sentence length, word choice, stem lead-ins, number formatting, exhibit formatting
- **V4_genome_anchored:** Real CFAI vignette excerpt shown as style anchor + key features listed
- **V5_rules_plus_revision:** Same rules as V3 + mandatory 7-point self-revision pass after drafting

## Key Insights

1. **Explicit rules are the winning approach.** V3 (9.66) slightly edges out V4 (9.63) and V5 (9.63). The model needs the actual constraints spelled out — not just an example to imitate and not a vague instruction to "match CFAI style."

2. **The revision pass doesn't help.** V5 ties V4, not V3. The extra self-revision step adds token cost (longer prompt + longer generation) without measurable quality improvement. The rules themselves are sufficient — the model follows them on the first pass.

3. **D5 (stem lead-ins) is the biggest discriminator.** V1 scores 2.00 and V2 scores 6.00 on stem lead-ins, while V3/V4/V5 all score 10.00. This is because without explicit canonical phrases listed, the model invents question-format stems ("which bond has the highest...?") instead of using CFAI directives ("is closest to:", "is most likely:").

4. **D1 (register) is the second biggest discriminator.** V1 scores 4.00 due to contractions ("She's been") and colloquialisms ("pretty strong", "figure out"). All structured variants (V2-V5) achieve 10.00 — even the vague "write in CFAI style" instruction eliminates casual language.

5. **D2/D3/D6/D7 are nearly constant across variants.** The model naturally writes in third person, keeps sentences medium-length, formats numbers correctly, and produces proper exhibits. These dimensions don't need heavy instruction — they're baseline LLM behavior for formal financial content.

## Integration

The V3 explicit rules approach has been integrated into §Vignette Construction as the **Style Compliance Checklist** — a 7-point inline reference that the model applies directly during drafting. This replaces the prior approach of simply referencing `wiki/style/cfai_voice.md`.

The wiki voice guide remains available as a deeper reference, but the skill now includes the essential rules inline so the model doesn't need to read an external file for basic style compliance.

## Files

- `campaign2_results.json` — Raw scoring data
- `campaign2_style_matching.py` — Experiment runner script
- `skill_v2/cfa-vignette-builder/SKILL.md` — Updated skill (v2.3)
