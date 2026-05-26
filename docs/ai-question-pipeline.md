# CFA Level I — AI Question Generation & Validation Pipeline

**Version:** 1.0  
**Date:** April 28, 2026  
**Scope:** End-to-end pipeline for AI-assisted generation, validation, and deployment of CFA Level I MCQ items  
**Companion documents:** CFA MCQ Authoring Guide v2 (authoring doctrine), CFA Practice Engine Guideline v2 (product spec), Data Model & Event Schema (developer blueprint), How It Works Student Guide (student-facing transparency)

---

## 1. Purpose

This document defines the quality-control machine that prevents AI from quietly filling the practice engine with plausible garbage. The authoring guide defines *what* a good question looks like. This document defines *how* to ensure AI-generated questions meet that standard at scale, and *what happens when they don't*.

The core problem: AI can generate CFA-like content that is educationally useful but not fully curriculum-faithful. It can produce confident explanations of wrong formulas, plausible-but-fabricated real-world examples, and metadata that looks correct but isn't. Every stage of this pipeline exists to catch a specific failure mode.

---

## 2. Pipeline Overview

```
┌─────────────┐    ┌──────────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────┐
│  1. INPUT    │───▶│ 2. GENERATE  │───▶│ 3. VALIDATE  │───▶│ 4. REVIEW   │───▶│ 5. DEPLOY│
│  Assembly    │    │  (AI Draft)  │    │  (Auto QA)   │    │  (Human QA) │    │          │
└─────────────┘    └──────────────┘    └──────────────┘    └─────────────┘    └──────────┘
                                              │                    │
                                              ▼                    ▼
                                        ┌──────────┐        ┌──────────┐
                                        │  REJECT  │        │  REJECT  │
                                        │  (Auto)  │        │  (Human) │
                                        └──────────┘        └──────────┘
```

Each item passes through all five stages sequentially. Rejection at any stage returns the item to the generation queue with the specific failure reason attached, enabling the AI to learn from its mistakes on retry.

---

## 3. Stage 1: Input Assembly

Before the AI generates anything, it must receive a structured input package. The AI does not decide what to generate — the pipeline tells it.

### 3.1 Required Inputs

| Input | Source | Description |
|-------|--------|-------------|
| **LOS** | CFA Topic Outline | The exact Learning Outcome Statement being tested, verbatim |
| **Reading** | CFA Curriculum | Reading number and name |
| **Source text** | CFA Curriculum | The relevant curriculum section (500–2000 words) covering the concept being tested |
| **Command word** | CFA Command Word Reference | The specific command word for this item |
| **Layer** | Pipeline assignment | L1, L2, L3, or L4 — assigned by the pipeline based on item bank needs |
| **Target tier** | Pipeline assignment | Easy, Medium, or Difficult |
| **Error catalog entries** | MCQ Authoring Guide, Section 9 | The 2–5 most relevant error entries for this reading/LOS |
| **Allowed formulas** | CFA Curriculum | The specific formulas that apply to this LOS, exactly as stated in the curriculum |
| **Existing items** | Item bank | All existing items on this LOS at this layer (to avoid duplication) |
| **Stem length range** | MCQ Authoring Guide, Section 4 | Word count target for this layer |
| **Exhibit expectation** | MCQ Authoring Guide, Section 5 | Whether an exhibit is expected and what type |

### 3.2 Input Validation

Before passing inputs to the AI, the pipeline validates:

- LOS text matches the official CFA Topic Outline exactly (character-level comparison).
- Source text is from the correct reading and section.
- Command word is from the approved 17-word taxonomy.
- Layer assignment is consistent with command word (see Authoring Guide, Section 4 mapping).
- Error catalog entries are from the correct reading.
- Allowed formulas are present in the source text.

**If input validation fails, the item is not generated.** Bad inputs produce bad questions regardless of AI quality.

---

## 4. Stage 2: AI Generation

The AI receives the validated input package and produces a complete item draft following the authoring guide's structure.

### 4.1 Generation Sequence

The AI generates each component in a specific order. This order matters because later components depend on earlier ones.

| Step | Component | Depends on | Key constraint |
|------|-----------|------------|----------------|
| 1 | **Item brief** | All inputs | Records LOS, layer, tier, command word, micro-skill, planned exhibit type, planned error modes |
| 2 | **Canonical solution** | Source text, allowed formulas | Solve the problem completely before writing the stem. All intermediate values must be computed. |
| 3 | **Exhibit** | Canonical solution | Design the data presentation. All exhibit values must be traceable to the solution. |
| 4 | **Stem** | Exhibit, canonical solution | Write the question text. Must be solvable using only the stem + exhibit + candidate knowledge. |
| 5 | **Correct option** | Canonical solution | The unambiguously correct answer. |
| 6 | **Distractor 1** | Error catalog, canonical solution | Re-execute the solution applying the first error. Record error ID/code or CT description. |
| 7 | **Distractor 2** | Error catalog, canonical solution | Re-execute applying the second error. Record error ID/code or CT description. |
| 8 | **Feedback — correct answer** | Canonical solution, source text | 80–150 word explanation. Must reference the source concept. |
| 9 | **Feedback — visual** | Feedback, canonical solution | Structured JSON matching the visual schema (see Authoring Guide, Section 13.1). |
| 10 | **Feedback — distractor diagnoses** | Distractors, error catalog | 30–60 words per distractor. Plain language, no error codes. |
| 11 | **Feedback — concrete example** | Source text | 2–3 sentences. Classified as fictional-realistic (default), source-backed real, or CFA-style generic. |
| 12 | **Feedback — takeaway** | Core concept | One sentence. |
| 13 | **Complete metadata** | All above | All fields from Authoring Guide Section 13 populated. |

### 4.2 AI Generation Constraints

The AI must follow these hard rules during generation:

1. **No formula invention.** Every formula used must appear in the `allowed_formulas` input. If the AI needs a formula not in the input, the item is flagged for review, not generated with an invented formula.
2. **No fact invention.** Every factual claim in the stem, feedback, or concrete example must be traceable to the source text or be a clearly fictional-realistic scenario.
3. **Solve before writing.** The canonical solution must be complete and correct before the stem is drafted. The stem is reverse-engineered from the solution, not the other way around.
4. **Distractor derivation, not distractor invention.** Each distractor must result from applying a specific, named error to the canonical solution. The AI shows its work: "Applying error RR-005 (arithmetic vs. geometric mean): 10% + 5% + 8% / 3 = 7.67% instead of (1.10 × 1.05 × 1.08)^(1/3) − 1 = 7.58%."
5. **Visual schema compliance.** The `feedback_visual_data` field must contain valid JSON matching the declared `feedback_visual_type` schema.
6. **Executable solution required for numeric items.** Every item that involves a calculation must include a `calculation_spec` — a machine-executable specification that enables deterministic validation without LLM involvement.

### 4.3 Calculation Spec Schema (Numeric Items)

For any item where the correct answer involves a numeric computation, the AI must produce a `calculation_spec` alongside the canonical solution:

```json
{
  "calculation_spec": {
    "solver_type": "formula",
    "formula_id": "geometric_mean_return",
    "inputs": {
      "r1": 0.10,
      "r2": -0.05,
      "r3": 0.08
    },
    "expression": "((1+r1)*(1+r2)*(1+r3))^(1/3)-1",
    "expected_answer": 0.0417,
    "rounding_rule": "nearest_0.01_percent",
    "tolerance": 0.0001,
    "distractor_specs": [
      {
        "error_id": "RR-005",
        "expression": "(r1+r2+r3)/3",
        "expected_answer": 0.0433,
        "maps_to_option": "A"
      },
      {
        "error_id": "CT",
        "ct_description": "Student uses simple average of absolute values",
        "expression": "(abs(r1)+abs(r2)+abs(r3))/3",
        "expected_answer": 0.0767,
        "maps_to_option": "C"
      }
    ]
  }
}
```

**Fields:**

| Field | Required | Description |
|---|---|---|
| `solver_type` | Yes | `formula` (single expression), `multi_step` (sequential computations), or `lookup` (table/distribution lookup) |
| `formula_id` | Yes | Identifier from the formula registry (see Section 5.2) |
| `inputs` | Yes | Named numeric inputs with exact values |
| `expression` | Yes | Machine-parseable mathematical expression using the named inputs |
| `expected_answer` | Yes | The correct numeric result |
| `rounding_rule` | Yes | How the final answer should be rounded |
| `tolerance` | Yes | Acceptable deviation for floating-point comparison |
| `distractor_specs` | Yes | One spec per distractor, each with its own expression and expected answer |

**For multi-step items:**
```json
{
  "solver_type": "multi_step",
  "steps": [
    {"label": "Calculate PV of coupons", "expression": "C * (1 - (1+r)^(-n)) / r", "inputs": {"C": 50, "r": 0.06, "n": 10}, "result": 368.004},
    {"label": "Calculate PV of par", "expression": "FV / (1+r)^n", "inputs": {"FV": 1000, "r": 0.06, "n": 10}, "result": 558.395},
    {"label": "Sum", "expression": "step1 + step2", "result": 926.399}
  ]
}
```

**For conceptual (non-numeric) items:** No `calculation_spec` is required. V1 validation falls back to a 2-LLM consensus check: two independent LLM instances evaluate the item against a rubric and must agree on the correct answer. Disagreement triggers a human review flag.

This separation is critical: numeric validation must be deterministic and executable, not LLM-judged. A second LLM confirming a wrong formula is not validation.

---

## 5. Stage 3: Automated Validation

Every AI-generated item passes through a battery of automated checks before any human sees it. Each check produces a pass/fail/flag result. Any single fail triggers automatic rejection. Flags are passed to the human review stage.

### 5.1 Validation Checks

| # | Check | What it does | Pass / Fail / Flag |
|---|-------|-------------|-------------------|
| **V1** | **Mathematical correctness** | For numeric items: executes the `calculation_spec` deterministically (no LLM involved). Compares the computed answer against the declared correct answer. For conceptual items: uses a 2-LLM consensus check with rubric. Tolerance: ±0.01 for percentages, ±1 for whole numbers. | **FAIL** if answers don't match. |
| **V2** | **Distractor derivation** | For each distractor, re-executes the canonical solution applying the stated error. Verifies the distractor value matches the re-execution result. | **FAIL** if distractor value doesn't match its stated derivation. |
| **V3** | **LOS alignment (5-layer check)** | Validates alignment through a stack: (1) exact LOS ID match in metadata, (2) source excerpt relevance to the declared LOS, (3) command word matches layer-appropriate set, (4) semantic entailment check — does the stem test the skill described by the LOS?, (5) LLM judge with rubric if layers 1–4 are inconclusive. Keyword matching alone is insufficient — valid items may use different wording, and invalid items may reuse the right keywords. | **FLAG** if alignment confidence < 80% across the stack. **FAIL** if LOS ID is missing or source excerpt doesn't mention the concept. |
| **V4** | **CFA format compliance** | Validates: exactly 3 options, no prohibited language ("except," "true/false," "all of the above"), qualifier used when needed, option ordering correct (alphabetical for text, ascending for numbers). | **FAIL** on any format violation. |
| **V5** | **Stem length** | Word count of stem (excluding exhibit data) within the target range for the declared layer. | **FLAG** if outside range by > 10 words. **FAIL** if outside by > 25 words. |
| **V6** | **Source grounding** | Verifies that `source_excerpt` contains the concept being tested. Uses semantic similarity between source excerpt and stem+feedback. | **FLAG** if similarity score < 0.7. **FAIL** if < 0.5. |
| **V7** | **Hallucination check — formulas** | Every formula in the stem and feedback is cross-referenced against the **formula registry** (see Section 5.2). The registry includes formulas from the current source excerpt, prerequisite readings, and an approved master formula list. This is broader than source-text-only checking because formulas introduced in earlier readings (e.g., TVM formulas from R2) are valid in later readings (e.g., portfolio math in R5). | **FAIL** if any formula is not in the formula registry. |
| **V8** | **Hallucination check — concrete examples** | If `concrete_example_type` is "source_backed_real," verifies the cited source exists and supports the claim. If "fictional_realistic," verifies no real company names or specific real-world dates are used. | **FAIL** if source-backed claim is unverifiable. **FLAG** if fictional-realistic contains real entity names. |
| **V9** | **Visual schema validation** | Parses `feedback_visual_data` as JSON. Validates against the schema for the declared `feedback_visual_type`. | **FAIL** if JSON is invalid or schema mismatch. |
| **V10** | **Anti-signaling** | Checks option length parity (within 25% character count), parallel grammatical structure, and correct-answer position distribution across the batch. | **FLAG** on any signaling indicator. |
| **V11** | **Feedback-answer consistency** | Verifies the feedback explanation arrives at the same answer marked as correct. Checks that distractor diagnoses reference the actual distractor values, not swapped values. | **FAIL** if feedback contradicts the marked correct answer. |
| **V12** | **Metadata completeness** | All mandatory fields from Authoring Guide Section 13 are populated. Enum fields contain valid values. Cross-field consistency (e.g., if `generation_method` is "ai_generated," then `source_excerpt` is populated). | **FAIL** on any missing mandatory field. |
| **V13** | **Duplication check (semantic + structural)** | Two-layer check: (1) Semantic similarity against existing items on the same LOS/layer (catches surface-level duplicates). (2) Structural fingerprint comparison — checks whether the item shares the same LOS + layer + exhibit type + formula + error pair + solution path skeleton with any existing item. This catches parameterized clones where the AI generates near-identical questions with different names and numbers. The `item_structure_fingerprint` is a hash of: `{los_id, layer, formula_id, error_1_id, error_2_id, exhibit_type, solution_step_count}`. | **REJECT** if semantic similarity > 0.85 OR structural fingerprint match. **FLAG** if semantic similarity > 0.70. |
| **V14** | **Exhibit data consistency** | All values in the exhibit are used in the solution or are necessary context. No orphan data that could confuse students. Solution values trace back to exhibit inputs. | **FLAG** if orphan data detected or if solution references values not in the exhibit. |

### 5.2 Formula Registry

The formula registry is a master list of all valid formulas organized by reading, with prerequisite inheritance. V7 checks formulas against this registry, not just the source excerpt for the current reading.

**Structure:**

| Reading | Formula ID | Formula | Prerequisite readings |
|---|---|---|---|
| R1 | `holding_period_return` | HPR = (P₁ − P₀ + D) / P₀ | None |
| R1 | `geometric_mean_return` | G = [(1+r₁)(1+r₂)...(1+rₙ)]^(1/n) − 1 | None |
| R2 | `pv_single_cashflow` | PV = FV / (1+r)^n | None |
| R2 | `pv_annuity` | PV = C × [1 − (1+r)^(−n)] / r | None |
| R5 | `portfolio_variance_2asset` | σ²ₚ = w₁²σ₁² + w₂²σ₂² + 2w₁w₂Cov(1,2) | R1, R3 |
| ... | ... | ... | ... |

**Inheritance rule:** A formula from Reading X is valid in any item for Reading Y if Reading X is a prerequisite of Reading Y (directly or transitively). For example, the PV-of-annuity formula (R2) is valid in a portfolio math item (R5) because R2 is a prerequisite for R5.

**Maintenance:** The formula registry is updated whenever the CFA curriculum changes. Each formula entry includes the curriculum section where it is defined, enabling traceability.

### 5.3 Validation Outcome

| Result | Action |
|--------|--------|
| All checks pass | Item advances to Stage 4 (Human Review) |
| Any check FAILs | Item is **auto-rejected**. Failure reason is logged. Item returns to generation queue with failure context attached — the AI uses this to avoid the same mistake on retry. |
| One or more FLAGs, no FAILs | Item advances to Stage 4 with flags highlighted for the human reviewer. |

### 5.3 Auto-Reject Log

Every auto-rejection is logged with:

| Field | Description |
|-------|-------------|
| `item_id` | The rejected item's draft ID |
| `los` | LOS being tested |
| `layer` | Declared layer |
| `failed_checks` | List of check IDs that failed (e.g., ["V1", "V7"]) |
| `failure_details` | Per-check explanation (e.g., "V1: AI computed 7.67%, independent computation yielded 7.58%") |
| `generation_attempt` | Which attempt this was (1st, 2nd, 3rd) |
| `timestamp` | When the rejection occurred |

This log serves two purposes: (1) the AI receives the failure details on retry, and (2) the team can analyze systematic failure patterns to improve the generation prompts.

---

## 6. Stage 4: Human Review

Human review is the final quality gate before an item enters the item bank.

### 6.1 Review Strategy

Review intensity scales along two dimensions: AI pipeline maturity (phases) and item risk (tiers). Both apply simultaneously.

**Phase scaling (pipeline maturity):**

| Phase | Condition | Effect on review |
|-------|-----------|-----------------|
| **Phase 1: Launch** | First 500 AI-generated items | All items reviewed regardless of tier |
| **Phase 2: Calibration** | Items 501–2000, auto-reject rate < 15% | L1/L2 procedural items sampled at 50%; all others reviewed |
| **Phase 3: Steady state** | Items 2000+, auto-reject rate < 10% | Tiered review rules apply fully (see below) |
| **Regression trigger** | Auto-reject rate > 20% for 50+ consecutive items | Revert to Phase 1 until root cause is fixed |

**Tiered review (item risk) — applies from Phase 2 onward:**

| Item type | Review requirement |
|---|---|
| L1 / L2 procedural items (unflagged) | 1 SME; sampled at 25% in Phase 3 |
| L3 items | 1 SME + all automated validation passed |
| L4 items | 2 SMEs (always, even in Phase 3) |
| Items with source-backed real examples | Always 1 SME |
| Flagged items (any automated flag) | Always 1 SME |
| Disputed / ambiguous items | 3-reviewer panel |

**Angoff calibration** is a separate exercise conducted per batch (not per item). 3–5 CFA charterholders independently estimate item difficulty for a batch of 20–30 items. This calibrates tier assignments and difficulty targets, not individual item acceptance. See MCQ Authoring Guide, Section 11 for Angoff methodology.

### 6.2 Human Review Checklist

The reviewer sees the complete item with all validation results (pass/flag) pre-populated. They evaluate:

| # | Check | Description |
|---|-------|-------------|
| H1 | **Concept validity** | Is the question testing what it claims to test? Does the cognitive demand match the declared layer? |
| H2 | **CFA fidelity** | Would this question be defensible if it appeared on the actual CFA exam? Is the content consistent with the current curriculum? |
| H3 | **Distractor quality** | Are the distractors genuinely plausible? Would a real student choose them for the stated reason? |
| H4 | **Feedback clarity** | Is the explanation clear, complete, and accurate? Does it address the specific errors that lead to each distractor? |
| H5 | **Visual accuracy** | Does the visual explanation correctly represent the solution? Is it helpful, not just decorative? |
| H6 | **Concrete example quality** | Is the example memorable and appropriate? If source-backed real, is the source credible? |
| H7 | **Student experience** | Would a student at the target layer understand this question? Is the cognitive load appropriate? |
| H8 | **Flag resolution** | For each automated flag, the reviewer confirms: false positive (override) or true positive (reject/revise). |

### 6.3 Review Outcomes

| Decision | Action |
|----------|--------|
| **Accept** | Item enters the item bank at status "pilot" (see Section 7). |
| **Accept with edits** | Reviewer makes specific edits. Item re-runs Stage 3 validation on edited fields only, then enters the bank. |
| **Reject** | Item is logged with rejection reason. Does not re-enter the generation queue automatically — rejected items at human review indicate a subtler quality issue that automated checks missed. These are analyzed monthly to improve the validation checks. |

### 6.4 Reviewer Qualifications

- Must hold CFA charter or be actively pursuing CFA designation.
- Must have subject-matter expertise in the relevant reading area.
- Must complete a calibration exercise (review 20 pre-scored items and achieve ≥ 85% agreement with the scoring key) before reviewing live items.

---

## 7. Stage 5: Deployment

### 7.1 Exposure Ladder

Items progress through a 4-stage exposure ladder. This ladder is harmonized across all documents (see also MCQ Authoring Guide, Section 11, Step 13).

| Stage | Exposures | Status | Serving weight | Psychometric reliability |
|---|---:|---|---|---|
| **Pilot** | 0–30 | `pilot` | 50% (reduced) | Provisional. Early red flags (p < 0.20 or > 0.90, r-pbis < 0.10) trigger review flag. |
| **Provisional operational** | 30–100 | `operational_provisional` | 100% (normal) | Monitored but not statistically stable. Item can be served normally. |
| **Statistically reviewable** | 100+ | `operational` | 100% | p-value, r-pbis, and distractor rates are reliable. First full item-health analysis. |
| **Fully analyzed** | 200+ | `operational` | 100% | Reliable tier confirmation. Included in quarterly bank-level analytics. |

### 7.3 Continuous Monitoring

Even operational items are monitored. The following triggers send an item back to review:

| Trigger | Threshold | Action |
|---------|-----------|--------|
| p-value drift | Outside 0.30–0.85 for 50+ exposures | Flag for review |
| r-pbis drop | Below 0.15 for 50+ exposures | Flag for review |
| Distractor death | Any distractor selected < 3% for 50+ exposures | Flag for review |
| High dispute rate | 3+ student disputes | Auto-quarantine (per Practice Engine Guideline, Section 13.4, Scenario 10) |
| High-confidence error rate | > 50% of wrong answers are high-confidence | Flag — item may be misleading |

---

## 8. Reject Rules — Complete Reference

These are the hard-stop conditions that prevent an item from entering the item bank. They apply across all validation stages.

| # | Reject Rule | Stage | Rationale |
|---|-------------|-------|-----------|
| R1 | **Answer mismatch.** Independent computation does not match the declared correct answer. | V1 (Auto) | A wrong answer destroys student trust and teaches incorrect procedures. |
| R2 | **Unsupported formula.** Item uses a formula not present in the source text or allowed formulas list. | V7 (Auto) | CFA curriculum fidelity — students must only be tested on curriculum-defined formulas. |
| R3 | **Ambiguous correct option.** More than one option is defensible without a qualifier. | H2 (Human) | Violates the single-defensible-answer rule. |
| R4 | **Distractor not traceable.** A distractor cannot be derived by applying the stated error to the canonical solution. | V2 (Auto) | Breaks the error catalog analytics. Students selecting this distractor generate meaningless error data. |
| R5 | **Explanation contradicts solution.** The feedback explanation arrives at a different answer than the one marked correct. | V11 (Auto) | Most dangerous failure mode — student reads correct answer, then reads an explanation for a different answer. |
| R6 | **Visual does not match solution.** The visual explanation shows different values, steps, or conclusions than the verbal explanation. | V9 (Auto) + H5 (Human) | Dual coding requires both channels to reinforce the same information. Contradictory visuals create confusion, not learning. |
| R7 | **Source evidence missing.** AI-generated item has no `source_excerpt` or `source_correct_answer_evidence`. | V12 (Auto) | Without source grounding, the item cannot be verified against the curriculum. |
| R8 | **Fabricated real-world claim.** Concrete example claims a real company did X in year Y, but no source supports this. | V8 (Auto) + H6 (Human) | Hallucinated facts erode credibility. |
| R9 | **Format violation.** Item violates CFA format rules (wrong option count, prohibited language, missing qualifier). | V4 (Auto) | Non-negotiable CFA conventions. |
| R10 | **Near-duplicate.** Semantic similarity > 0.85 with an existing item on the same LOS/layer. | V13 (Auto) | Duplicates waste item bank capacity and create recognition-memory shortcuts for students. |
| R11 | **Metadata incomplete.** Any mandatory field missing or enum field has invalid value. | V12 (Auto) | Incomplete metadata breaks analytics, serving logic, and dashboard reporting. |
| R12 | **Cognitive overload.** Stem + exhibit requires more than 3 minutes of processing time for the target layer, as assessed by the human reviewer. | H7 (Human) | CFA items are timed. Items that require excessive processing create frustration, not learning. |

---

## 9. Retry Logic

When an item is auto-rejected (Stage 3), the pipeline can retry generation with the failure context attached.

### 9.1 Retry Rules

| Attempt | Context provided to AI | Max retries |
|---------|----------------------|-------------|
| 1st retry | Original inputs + specific failure reason (e.g., "V1 FAIL: Your answer was 7.67%, correct answer is 7.58%. You used arithmetic mean instead of geometric mean.") | — |
| 2nd retry | Original inputs + failure reasons from attempts 1 and 2 | — |
| 3rd retry | Not attempted. Item is flagged as "generation failure" and escalated to human authoring. | 3 total attempts |

### 9.2 Retry Exclusions

Some failures should not be retried — they indicate a systemic issue, not a one-off error:

- **V6 FAIL (source grounding < 0.5):** The AI may be generating content outside the provided source material. Escalate to review the input package, not retry with the same inputs.
- **V7 FAIL (formula hallucination):** The AI invented a formula. Retrying often produces the same hallucination with different wording. Escalate.
- **R10 (near-duplicate):** The item bank may be saturated for this LOS/layer. Check item bank coverage before retrying.

---

## 10. Batch Generation Workflow

Items are generated in batches, not individually. This enables batch-level quality analysis.

### 10.1 Batch Composition

A typical batch targets one reading and generates items across all LOS and layers for that reading:

| Component | Specification |
|-----------|--------------|
| Batch size | 50–100 items per batch |
| Scope | All LOS within one reading |
| Layer distribution | Follows the context-dependent authoring order (see MCQ Authoring Guide, Section 4). Minimum 8 L1 items per LOS before any LOS goes live. |
| Diversity constraint | No more than 3 items per LOS per layer per batch (prevents the AI from producing slight variations of the same question) |

### 10.2 Batch-Level Analytics

After each batch completes the full pipeline, analyze:

| Metric | Target | Action if missed |
|--------|--------|-----------------|
| Auto-reject rate | < 15% | If > 15%, review generation prompts and input quality |
| Human reject rate | < 10% | If > 10%, review automated validation gaps |
| Most common fail reason | — | If one check accounts for > 40% of failures, it indicates a systematic generation weakness. Fix the prompt, not the individual items. |
| Layer distribution of rejects | Proportional | If L4 items fail at 3x the rate of L2 items, the AI may need more structured guidance for complex items. |
| Visual schema failures | < 5% | If higher, the visual generation prompt needs tightening. |

---

## 11. Failure Mode Catalog

This section documents the known ways AI generation can fail, organized by severity. Each failure mode maps to the validation check that catches it.

### 11.1 Critical Failures (Answer-Level)

| Failure Mode | Example | Caught by |
|-------------|---------|-----------|
| **Wrong answer marked correct** | AI computes PV incorrectly, marks wrong value as correct | V1 |
| **Feedback explains wrong answer** | Feedback walks through calculation for Option A but Option B is marked correct | V11 |
| **Formula from wrong topic** | Item tests TVM but uses a hypothesis testing formula | V7 |
| **Distractor is actually correct** | Error applied incorrectly — the "wrong" path produces the right answer | V2 |

### 11.2 Fidelity Failures (Curriculum-Level)

| Failure Mode | Example | Caught by |
|-------------|---------|-----------|
| **Concept not in curriculum** | Tests a concept that is Level II material, not Level I | V6 + H2 |
| **Outdated formula** | Uses a formula from a previous curriculum year that has been updated | V7 (if source text is current) |
| **Wrong reading attribution** | Item is tagged as R3 but actually tests a R5 concept | V3 + H1 |
| **Fabricated CFA convention** | "CFA Institute recommends using the geometric mean for all return calculations" — this is not an official recommendation | V6 + H2 |

### 11.3 Quality Failures (Student Experience)

| Failure Mode | Example | Caught by |
|-------------|---------|-----------|
| **Hallucinated real-world example** | "In 2023, Goldman Sachs switched to using geometric mean for all client reports" — fabricated | V8 |
| **Visual contradicts text** | Formula breakdown shows n−1 in denominator but text explains using n | V9 + H5 |
| **Distractor not plausible** | Distractor value is 10x the correct answer — no realistic error path produces it | V2 + H3 |
| **Cognitive overload** | L2 item has a 150-word stem with a complex multi-panel exhibit | V5 + H7 |
| **Signaling** | Correct option is always the longest, or always B | V10 |

### 11.4 Metadata Failures (System-Level)

| Failure Mode | Example | Caught by |
|-------------|---------|-----------|
| **Wrong layer tag** | Item requires interpretation (L3 cognitive demand) but tagged L1 | V3 + H1 |
| **Missing source evidence** | `source_excerpt` is empty or contains generic text not from the curriculum | V6, V12 |
| **Visual schema invalid** | `feedback_visual_data` contains free text instead of structured JSON | V9 |
| **Error code mismatch** | Distractor is tagged FM but the actual error is a sign/basis error (SB) | H3 |

---

## 12. Monitoring & Continuous Improvement

### 12.1 Weekly Pipeline Health Report

| Metric | Source | Purpose |
|--------|--------|---------|
| Items generated | Generation log | Volume tracking |
| Auto-reject rate | Stage 3 log | AI quality trend |
| Human reject rate | Stage 4 log | Validation gap detection |
| Top 3 failure modes | Reject log | Prompt improvement targeting |
| Items entering pilot | Deployment log | Bank growth tracking |
| Items reaching operational | Psychometric monitoring | Quality throughput |
| Items quarantined | Student dispute log | Content issue detection |

### 12.2 Monthly Calibration

- **Validation accuracy audit:** Sample 50 auto-passed items and have a human reviewer score them. If the reviewer would have rejected > 5%, tighten the relevant automated checks.
- **False rejection audit:** Sample 50 auto-rejected items and have a human reviewer score them. If the reviewer would have accepted > 20%, the automated checks are too aggressive — recalibrate thresholds.
- **Source grounding audit:** For 25 randomly selected items, trace the source excerpt back to the actual curriculum. Verify the excerpt is real, from the correct section, and supports the item.

### 12.3 Prompt Evolution

The AI generation prompt is versioned and tracked. Changes to the prompt are treated like code changes:

- Each prompt version is tagged (e.g., v1.0, v1.1, v2.0).
- Before deploying a new prompt version, generate a test batch of 50 items and compare reject rates against the previous version.
- Prompt changes that increase the auto-reject rate by > 5 percentage points are rolled back.

---

## 13. Data Flow Summary

```
CFA Curriculum Text ──┐
LOS & Command Words ──┤
Error Catalog ────────┤──▶ INPUT ASSEMBLY ──▶ AI GENERATION ──▶ AUTO VALIDATION
Allowed Formulas ─────┤         │                   │                  │
Existing Items ───────┘         │                   │                  │
                                │                   │            ┌─────┴─────┐
                                │                   │            │           │
                                │                   │          PASS        FAIL
                                │                   │            │           │
                                │                   │     HUMAN REVIEW    RETRY
                                │                   │            │        (max 3)
                                │                   │      ┌─────┴─────┐
                                │                   │      │           │
                                │                   │   ACCEPT      REJECT
                                │                   │      │           │
                                │                   │   PILOT       LOGGED
                                │                   │      │
                                │                   │  30+ exposures
                                │                   │      │
                                │                   │  OPERATIONAL
                                │                   │      │
                                │                   │  CONTINUOUS
                                │                   │  MONITORING
```

---

## 14. Integration with Companion Documents

| This Pipeline | References | In Companion Document |
|--------------|------------|----------------------|
| Input assembly (Section 3) | LOS list, command words, layer definitions, stem length ranges | MCQ Authoring Guide, Sections 1–4 |
| Generation sequence (Section 4) | Authoring workflow steps, error catalog, feedback template | MCQ Authoring Guide, Sections 9, 10, 11 |
| Visual schema validation (V9) | Visual schema reference | MCQ Authoring Guide, Section 13.1 |
| Source grounding validation (V6, V7) | Source evidence fields | MCQ Authoring Guide, Section 11 (Step 1) |
| Concrete example validation (V8) | Example classification | MCQ Authoring Guide, Section 10.2 |
| Deployment & monitoring (Section 7) | Item bank management, psychometric targets | Practice Engine Guideline, Section 11.4 |
| Student dispute handling | Dispute scenario | Practice Engine Guideline, Section 13.4, Scenario 10 |
| Error code taxonomy | FM/SB/MS/OI/AV/DF/WM/CT codes | Both documents (harmonized) |

---

## 15. Summary of Design Principles

1. **Validate everything the AI produces.** Trust nothing by default. Even a 95% reliable AI produces 1 wrong question in 20 — at 4,000+ items, that's 200 wrong questions in the bank.
2. **Structured inputs produce structured outputs.** The AI receives a constrained input package, not an open-ended prompt. This reduces hallucination surface area.
3. **Solve before writing.** The canonical solution must be independently verifiable. Every downstream component (stem, distractors, feedback, visual) traces back to this solution.
4. **Source grounding is non-negotiable for AI content.** Every AI-generated item must cite the curriculum source. "CFA-flavored" is not the same as "CFA-faithful."
5. **Fictional-realistic examples by default.** Do not claim real entities did real things unless you can prove it.
6. **Structured visuals, not free-text descriptions.** JSON schemas ensure frontend consistency and enable automated validation.
7. **Human review scales down, never disappears.** Even at steady state, L4 items and flagged items always get human review. The regression trigger ensures review ramps back up if quality degrades.
8. **Failure context improves retries.** When the AI fails, it receives the specific failure reason. This prevents the same mistake on retry.
9. **Batch-level analysis catches systematic issues.** Individual item fixes are band-aids. Batch analytics identify the generation prompt weaknesses that need structural fixes.
10. **The pipeline is the product.** A beautiful learning engine filled with 5% wrong questions is worse than a simpler engine filled with correct ones. Quality control is not overhead — it is the core value proposition.

---

*This document should be read alongside four companion documents: the CFA MCQ Authoring Guide v2 (what a correct question looks like), the CFA Practice Engine Guideline v2 (how questions are served to students), the Data Model & Event Schema (database tables, indexes, and event mappings), and the How It Works Student Guide (student-facing terminology and transparency). The five documents form a complete system: the authoring guide is the doctrine, the practice engine is the product, this pipeline is the quality machine, the data model is the developer blueprint, and the student guide is the trust layer.*
