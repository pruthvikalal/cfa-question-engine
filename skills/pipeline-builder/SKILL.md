---
name: cfa-l1-pipeline-builder
description: >
  Generate production-ready CFA Level I MCQ items with full pipeline metadata — calculation_spec,
  structured visual JSON, error catalog mapping, source grounding, and all database fields.
  Use this skill ANY time the user asks to generate, create, draft, or write CFA Level I questions
  that need to be ready for the practice engine — especially when they mention "pipeline questions",
  "production items", "engine-ready questions", "batch generation", "items with metadata",
  "questions with calculation spec", or any CFA L1 topic paired with question-writing where the
  output needs structured JSON, error codes, visual schemas, or database-ready metadata.
  Also trigger when the user mentions generating items for specific readings (R1-R11), layers (L1-L4),
  or references the error catalog, formula registry, or distractor mapping.
  This skill produces items that pass all 14 automated validation checks (V1-V14) from the
  AI Question Generation & Validation Pipeline. Always use this instead of improvising CFA
  question formats or generating questions without structured metadata.
---

# CFA Level I Pipeline-Ready MCQ Builder

This skill generates CFA Level I MCQ items that are production-ready for the practice engine. Every item comes with complete metadata, machine-executable validation specs, structured visual feedback, source grounding, and error catalog mappings — not just a question and answer.

The difference between this skill and a generic question builder: a generic builder produces a question a student could answer. This skill produces a **complete item record** that a developer can insert into the database, the engine can serve adaptively, and the analytics pipeline can track psychometrically.

---

## When to Use This vs. the Generic MCQ Builder

| Situation | Use this skill | Use generic `cfa-l1-mcq-builder` |
|-----------|---------------|----------------------------------|
| Building the item bank for the practice engine | Yes | No |
| Generating items with full metadata for database import | Yes | No |
| Creating items with calculation_spec for automated validation | Yes | No |
| Quick practice questions for a student in conversation | No | Yes |
| Faculty reviewing question quality without engine integration | No | Yes |

---

## Required Inputs

Before generating any items, gather these. If the user hasn't provided them, ask in a single message.

| Input | Required? | Source |
|-------|-----------|--------|
| **Reading number** (R1-R11) | Yes | User specifies |
| **LOS** to target | Yes | User specifies or "all LOS in reading" |
| **Layer** (L1, L2, L3, or L4) | Yes | User specifies or "distribute across layers" |
| **Curriculum source text** | Yes | User uploads or pastes the relevant curriculum section |
| **LOS file** | Yes | User uploads — needed for exact LOS text and command words |
| **Quantity** | Yes | User specifies |
| **Difficulty tier** | Optional | Default: 30% Easy / 50% Medium / 20% Hard |

If the user says "generate 10 R3 questions at L2" — you have reading, layer, and quantity. Ask for curriculum source text and LOS file if not already uploaded.

---

## Generation Sequence

For each item, follow these 13 steps **in order**. Do not skip or reorder — later steps depend on earlier ones.

### Step 1: Item Brief

Record:
- `los_primary`: Full LOS text, verbatim from the LOS file
- `los_id`: LOS identifier (e.g., "R3.LOS.c")
- `command_word`: Extracted from the LOS (e.g., "calculate and interpret")
- `layer`: L1, L2, L3, or L4
- `tier`: Easy, Medium, or Difficult
- `micro_skill`: The specific sub-concept being tested (e.g., "sample standard deviation calculation")
- `planned_exhibit_type`: What exhibit format suits this item
- `planned_error_modes`: Which 2 error catalog entries (or CT descriptions) will drive the distractors

### Step 2: Canonical Solution

Solve the problem completely before writing anything else. For numeric items:
- Show every intermediate value
- Use the exact formula from the curriculum (reference by formula_id if in the registry)
- Record the final answer with explicit rounding

For conceptual items:
- Identify the exact curriculum statement that confirms the correct answer
- Record the source excerpt

### Step 3: Exhibit Design

Design the data presentation. Rules:
- L1: Exhibit encouraged (~60% of items) — comparison table, diagram
- L2: Exhibit expected (~80%) — data table, formula context
- L3: Exhibit strongly encouraged (~90%) — multi-variable data
- L4: Exhibit required (~95%) — complex multi-panel data

Every value in the exhibit must either: (a) be used in the correct solution, (b) support a distractor, or (c) serve the LOS's data-reading requirement. No orphan data.

### Step 4: Stem

Write the question. Layer-specific length targets:
- L1: 20-40 words
- L2: 40-70 words (excluding exhibit)
- L3: 50-90 words (excluding exhibit)
- L4: 70-120 words (excluding exhibit)

Format rules: 3 options only (A, B, C). No "except/true/false". Qualifier from approved set when needed. Cover test must pass.

### Step 5: Correct Option

The unambiguously correct answer, derived directly from Step 2.

### Step 6: Distractor 1

Re-execute the canonical solution applying the first error. Record:
- `error_id`: From the error catalog (e.g., "RR-005") — or null if CT
- `error_code`: FM, SB, MS, OI, AV, DF, WM, or CT
- `ct_description`: One-line description if CT (e.g., "Student uses simple average of absolute values")
- Show the work: "Applying error RR-005: [arithmetic] = [distractor value]"

### Step 7: Distractor 2

Same as Step 6 for the second error.

### Step 8: Feedback — Correct Answer

80-150 words. Must reference the source concept. Show full calculation steps for numeric items. Write sequentially — each logical step on its own line — because students may have just articulated their own reasoning via the elaboration prompt and need to compare step-by-step.

### Step 9: Feedback — Visual (Structured JSON)

Produce a valid JSON object matching one of the 7 visual schema types. Choose the type that best explains the solution:

| Type | Best for |
|------|----------|
| `formula_breakdown` | Calculation items — step-by-step substitution |
| `decision_diagram` | Method selection — "Is σ known? → z-test / t-test" |
| `worked_timeline` | TVM, cash flow, bond pricing |
| `annotated_exhibit` | When the stem has an exhibit to annotate |
| `comparison_panel` | Compare correct vs. incorrect approach |
| `number_line` | Hypothesis testing — critical values, rejection regions |
| `distribution_curve` | Distribution shape, areas, test statistics |

The JSON must be valid and complete. See `references/visual-schemas.md` for the exact field requirements per type.

### Step 10: Feedback — Distractor Diagnoses

30-60 words per distractor. Plain English only — no error codes, no "Formula Misuse." Describe the actual mistake: "This result comes from dividing by n (36) instead of n-1 (35), which is the correct denominator for a sample variance."

### Step 11: Feedback — Concrete Example

2-3 sentences grounding the concept in a memorable situation.

**Classification (mandatory):**
- **Fictional-realistic** (DEFAULT): Realistic but invented. No real company names, no specific years, no claimed real figures. "A portfolio manager comparing two bond allocations at different coupon rates faces exactly this PV calculation."
- **Source-backed real**: Real company/year/figure. MUST cite the source. Must pass hallucination check.
- **CFA-style generic**: Unnamed entities. "An analyst calculating expected compound growth..."

**Default to fictional-realistic for all AI-generated content.** Do not fabricate facts about real entities.

### Step 12: Feedback — Takeaway

One sentence. The single most useful thing to carry forward.

### Step 13: Complete Metadata

Assemble the full item record with ALL fields. This is what goes into the database.

---

## Output Format

For each item, produce the complete record as structured output. Present it in this order:

```
═══════════════════════════════════════
ITEM [N] — [Reading] — [LOS ID] — Layer [L] — [Tier]
═══════════════════════════════════════

ITEM BRIEF
──────────
LOS: [Full LOS text]
Command word: [verb]
Layer: [L1/L2/L3/L4]
Tier: [Easy/Medium/Difficult]
Micro-skill: [specific concept]
Error modes: [error_id_1] ([code]), [error_id_2] ([code])

CANONICAL SOLUTION
──────────────────
[Full worked solution with all intermediate values]

EXHIBIT
───────
[Exhibit content — table, timeline, etc.]

QUESTION
────────
[Stem text]

A. [Option]
B. [Option]
C. [Option]

Correct answer: [Letter]

FEEDBACK — CORRECT ANSWER
─────────────────────────
[80-150 word explanation with sequential steps]

FEEDBACK — VISUAL
─────────────────
Type: [visual_type]
```json
[Complete structured JSON matching the visual schema]
```

FEEDBACK — DISTRACTOR DIAGNOSES
────────────────────────────────
[Letter] is incorrect: [30-60 word plain-English diagnosis]
[Letter] is incorrect: [30-60 word plain-English diagnosis]

FEEDBACK — CONCRETE EXAMPLE
────────────────────────────
Type: [fictional_realistic / source_backed_real / cfa_style_generic]
[2-3 sentence scenario]

TAKEAWAY
────────
[One sentence]

CALCULATION SPEC (numeric items only)
─────────────────────────────────────
```json
[Complete calculation_spec JSON]
```

COMPLETE METADATA
─────────────────
```json
{
  "item_id": "[generate UUID]",
  "version": 1,
  "status": "draft",
  "reading": "[reading name]",
  "los_primary": "[full LOS text]",
  "los_secondary": null,
  "command_word": "[verb]",
  "layer": "[L1/L2/L3/L4]",
  "source_reading_section": "[Reading N, Section X.X]",
  "source_excerpt": "[50-200 word verbatim excerpt]",
  "source_formula": "[formula if applicable]",
  "source_correct_answer_evidence": "[curriculum statement]",
  "generation_method": "ai_generated",
  "tier": "[easy/medium/difficult]",
  "angoff_estimate": [float],
  "target_time_seconds": [int],
  "difficulty_index_score": [int 6-18],
  "stem_word_count": [int],
  "exhibit_type": "[type or null]",
  "correct_option": "[A/B/C]",
  "distractor_1_error_id": "[catalog ID or null]",
  "distractor_1_error_code": "[FM/SB/MS/OI/AV/DF/WM/CT]",
  "distractor_1_ct_description": "[description or null]",
  "distractor_2_error_id": "[catalog ID or null]",
  "distractor_2_error_code": "[FM/SB/MS/OI/AV/DF/WM/CT]",
  "distractor_2_ct_description": "[description or null]",
  "feedback_visual_type": "[type]",
  "feedback_visual_format": "structured_json",
  "feedback_visual_alt_text": "[accessibility description]",
  "concrete_example_type": "[fictional_realistic/source_backed_real/cfa_style_generic]",
  "concrete_example_source": "[citation or null]",
  "calculation_spec": { ... }
}
```
```

---

## Error Catalog Quick Reference

These are the error codes and their meanings. Use catalog IDs (e.g., RR-005) when the error maps to a documented procedural mistake. Use CT when the distractor exploits a conceptual trap that doesn't fit the catalog.

| Code | Meaning |
|------|---------|
| FM | Formula Misuse |
| SB | Sign, Basis, or Periodicity Error |
| MS | Method Selection Error |
| OI | Output Interpretation Error |
| AV | Averaging vs Compounding Confusion |
| DF | Degrees of Freedom Error |
| WM | Wrong Metric |
| CT | Conceptual Trap (requires one-line description) |

The full error catalog with reading-specific entries is in `references/error-catalog.md`. Consult it when selecting error modes for distractors — it contains the specific catalog IDs (RR-001 through BD-003) organized by reading.

---

## Validation Self-Check

Before presenting any item, run these checks (mirrors V1-V14 from the pipeline):

| # | Check | What to verify |
|---|-------|---------------|
| V1 | Math correctness | Re-execute the calculation_spec. Does computed answer match declared answer? |
| V2 | Distractor derivation | Re-execute each distractor_spec. Do values match? |
| V3 | LOS alignment | Does the stem actually test the skill described by the LOS? Does command word match layer? |
| V4 | CFA format | 3 options, no prohibited language, correct qualifier, correct ordering? |
| V5 | Stem length | Within target range for declared layer? |
| V6 | Source grounding | Does source_excerpt contain the concept being tested? |
| V7 | Formula check | Every formula used is in the curriculum source text or a prerequisite reading? |
| V8 | Concrete example | Fictional-realistic has no real names/years? Source-backed has citation? |
| V9 | Visual schema | Is feedback_visual_data valid JSON matching the declared type's schema? |
| V10 | Anti-signaling | Options within ~25% character count? Parallel grammar? No position bias in batch? |
| V11 | Feedback consistency | Does feedback arrive at the same answer marked correct? |
| V12 | Metadata completeness | All mandatory fields populated? Enum values valid? |
| V13 | Duplication | Does this item's structure (LOS + layer + formula + error pair + exhibit type) differ from other items in this batch? |
| V14 | Exhibit consistency | All exhibit values used or justified? No orphan data? |

Flag any item that fails. Fix before presenting.

---

## Layer-Specific Guidance

### Layer 1 — Concept Recognition
- Command words: Define, Identify, Describe, Compare, Contrast
- Angoff target: 0.80-0.90
- Distractor types: Type 6 (near-true but incomplete) + Type 7 (true in different context)
- Exhibit: comparison table or diagram (~60% of items)
- No computation required

### Layer 2 — Direct Application
- Command words: Calculate, Demonstrate, Estimate
- Angoff target: 0.65-0.80
- Distractor types: 2x Category A (calculation errors)
- Exhibit: data table or formula context (~80% of items)
- 1-2 computational steps
- calculation_spec REQUIRED

### Layer 3 — Guided Interpretation
- Command words: Interpret, Explain, Determine
- Angoff target: 0.55-0.70
- Distractor types: Type 7 + Type 8 (correct definition, wrong application)
- Exhibit: multi-variable data (~90% of items)
- 2-3 steps: compute + interpret
- calculation_spec required if numeric component exists

### Layer 4 — Integrated Problem-Solving
- Command words: Analyze, Evaluate, Formulate, Determine
- Angoff target: 0.40-0.55
- Distractor types: Type 9 (reversed causal) or Type 10 (wrong implication) + Category A or Type 8
- Exhibit: required (~95% of items) — complex multi-panel
- 3-5 steps including method selection
- calculation_spec required if numeric component exists

---

## Hard Rules

These are non-negotiable. Violating any one means the item fails validation.

1. **No formula invention.** Every formula must appear in the curriculum source text or a prerequisite reading's formula registry.
2. **No fact invention.** Every factual claim must trace to the source text or be fictional-realistic.
3. **Solve before writing.** Canonical solution complete before stem is drafted.
4. **Distractors derived, not invented.** Each distractor comes from applying a specific error to the canonical solution. Show the work.
5. **Visual schema compliance.** feedback_visual_data must be valid JSON matching the declared type.
6. **calculation_spec required for all numeric items.** Machine-executable, deterministic. No LLM-judging-LLM.
7. **Source grounding.** source_excerpt and source_correct_answer_evidence populated for every item.
8. **Fictional-realistic by default.** No real company names, years, or figures in concrete examples unless source-backed with citation.
9. **3 options, always.** A, B, C. No exceptions. No "all/none of the above."
10. **No error codes in student-facing text.** FM, SB, CT etc. are metadata only. Feedback uses plain English.

---

## Reference Files

- **`references/error-catalog.md`** — Complete error catalog organized by reading (R1-R11). Contains all catalog IDs (RR-001 through BD-003) with error names, codes, and descriptions. Consult when selecting distractor error modes.
- **`references/visual-schemas.md`** — Complete JSON schema definitions for all 7 visual types. Consult when writing feedback_visual_data to ensure schema compliance.
- **`references/formula-registry.md`** — Master formula list organized by reading with prerequisite inheritance. Consult when checking V7 (formula validity).

---

## Batch Generation Notes

When generating multiple items:
- No more than 3 items per LOS per layer per batch (prevents parameterized clones)
- Distribute correct answer positions ~uniformly across A, B, C
- Track the structural fingerprint of each item: {los_id, layer, formula_id, error_1_id, error_2_id, exhibit_type, solution_step_count} — no two items should share the same fingerprint
- Report batch-level statistics at the end: items per layer, items per LOS, correct answer distribution, error code distribution
