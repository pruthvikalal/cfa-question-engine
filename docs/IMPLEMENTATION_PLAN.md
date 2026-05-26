# CFA L2 MCQ Generation System — Implementation Plan

**Date:** 2026-05-19  
**Method:** Karpathy Autoresearch + LLM Wiki Architecture  
**Scope:** CFAI-only genome (532 questions) → publication-grade AI generation system

---

## Design Principles

**Autoresearch loop:** Every improvement follows the cycle: hypothesize → implement variant → measure against fitness signal → keep/discard → repeat. No change ships without a measured improvement.

**LLM Wiki three-layer architecture:**
- **Layer 1 — Raw Sources** (immutable): 532 CFAI questions in genome JSON, LOS command words, curriculum PDFs
- **Layer 2 — Wiki** (compiled knowledge): Structured markdown pages that Claude reads at generation time — topic guides, pattern libraries, distractor catalogs, style exemplars
- **Layer 3 — Schema** (CLAUDE.md): Master index telling Claude what exists, where to find it, and how to use it during generation

**Plan-before-generate:** Never produce a question directly. Always create a question plan first (LOS target, concept angle, misconceptions to exploit, data requirements, style constraints), review the plan, then generate from it.

---

## Current State

| Asset | Count | Quality | Gaps |
|-------|-------|---------|------|
| Mock 4 questions | 88 | Gold (Bloom's, topics, solutions) | No distractor analysis, no reasoning profiles |
| Platform QBank | 180 | Gold (Bloom's, topics, solutions) | No distractor analysis, no reasoning profiles |
| Mocks 1-3 (OCR) | 264 | Silver (91% answers, 78% clean stems) | Missing Bloom's, topic tags, 23 missing answers |
| Genome schema | v1.0 | Functional | No deep-annotation fields |
| Vignette-builder skill | v1 | Good foundation | No plan-first, no reviewer council, no genome integration |
| LOS command words | 17 words | Complete | Not integrated into generation workflow |

**Total CFAI questions: 532** (268 gold, 264 silver)

---

## Phase 1: Foundation — Genome Enrichment + Knowledge Layer
*Goal: Make the 532 questions maximally useful as training signal*

### 1A. Backfill Mocks 1-3 metadata (264 questions)
Use Claude to infer Bloom's level, command word, topic area, and cognitive demand from the stem + solution text of each of the 264 OCR-extracted questions. The 268 gold-standard questions serve as calibration examples.

**Pipeline:** Load all 264 Qs → for each, extract command word from stem → map to Bloom's via `los_command_words.json` → infer topic from narrative + solution → write back to genome JSON.

**Fitness signal:** Agreement rate with the 268 gold-standard questions when the same inference is run on them (should be >90%).

### 1B. Deep-annotate the Question Genome (all 532)
Add new fields to every question. These fields power few-shot example selection, difficulty calibration, and distractor quality analysis during generation.

**New fields per question:**

```
reasoning_profile: {
  reasoning_type: "quantitative" | "qualitative" | "hybrid",
  steps_required: integer,        // number of reasoning steps
  calculation_chain: string[],    // for quant: ordered calculation steps
  key_concept: string,            // the single concept being tested
  common_trap: string             // the #1 mistake candidates make
}

distractor_analysis: {
  option_A_role: "correct" | "distractor",
  option_A_archetype: string,     // from the 12-archetype playbook
  option_A_misconception: string, // what error produces this answer
  // ... same for B and C
}

difficulty_profile: {
  estimated_p_value: float,       // 0.0–1.0 (proportion answering correctly)
  difficulty_label: "easy" | "moderate" | "hard",
  difficulty_drivers: string[]    // what makes this hard/easy
}

style_profile: {
  stem_pattern: string,           // "closest_to" | "most_likely" | "least_likely" | "best_described_as" | etc.
  has_exhibit_dependency: boolean,
  data_density: "low" | "medium" | "high",  // how much vignette data is needed
  word_count_stem: integer
}
```

**Pipeline:** Python script that iterates through all 532 questions, uses the solution text + stem to populate each field programmatically where possible (command word → Bloom's, option matching → archetype), and flags questions needing Claude inference for subjective fields.

**Fitness signal:** Schema validation pass rate (100% required), plus spot-check of 20 random questions for annotation accuracy.

### 1C. Build the LLM Wiki knowledge pages
Create a `wiki/` directory with compiled knowledge that Claude reads during generation:

```
wiki/
├── CLAUDE.md                    # Master index — what's here and how to use it
├── topics/
│   ├── equity_valuation.md      # Topic guide: key concepts, common LOS, typical question patterns
│   ├── fixed_income.md
│   ├── derivatives.md
│   ├── ethics.md
│   ├── financial_reporting.md
│   ├── corporate_issuers.md
│   ├── quant_methods.md
│   ├── economics.md
│   ├── alternative_investments.md
│   └── portfolio_management.md
├── patterns/
│   ├── distractor_catalog.md    # All 12 archetypes with 3+ real examples each from genome
│   ├── stem_patterns.md         # Taxonomy of stem structures with frequency data
│   ├── vignette_anatomy.md      # What makes a good vignette — derived from analyzing 88 CFAI exemplars
│   └── difficulty_levers.md     # How to control difficulty (data complexity, step count, trap density)
├── style/
│   ├── cfai_voice.md            # Tone, word choice, sentence structure patterns from real CFAI text
│   └── exhibit_conventions.md   # How CFAI formats tables, what data gets exhibited vs. narrated
└── exemplars/
    ├── gold_vignettes.md        # 5 hand-picked best vignettes from Mock 4 with annotation
    └── gold_standalones.md      # 5 hand-picked best standalone MCQs with annotation
```

**Method:** Analyze the 532 genome questions to extract patterns, then compile into structured markdown. Each topic page includes: key concepts tested, frequency of appearance, typical Bloom's levels, common distractor patterns, and 2-3 exemplar question IDs.

**Fitness signal:** Coverage check — every topic area in the genome has a wiki page; every distractor archetype has ≥3 real examples.

---

## Phase 2: Generation Engine — Plan-First + Reviewer Council
*Goal: Upgrade the vignette-builder skill into a proper generation pipeline*

### 2A. Question Plan schema and workflow
Before generating any question, create a structured plan:

```json
{
  "plan_id": "PLAN_001",
  "target_los": "Calculate and interpret residual income...",
  "topic_area": "Equity Valuation",
  "concept_angle": "RI model with continuing residual income",
  "testable_insight": "Candidates confuse book value growth with RI persistence",
  "target_difficulty": "moderate",
  "target_blooms": 4,
  "misconceptions_to_exploit": [
    "Using market value instead of book value",
    "Forgetting to discount continuing RI",
    "Confusing persistence factor with growth rate"
  ],
  "data_requirements": [
    "ROE, cost of equity, book value per share",
    "Persistence factor or fade rate",
    "At least one trap number (e.g., market price)"
  ],
  "style_constraints": {
    "stem_pattern": "closest_to",
    "exhibit_needed": true,
    "noise_elements": ["dividend payout ratio (not needed for RI)"]
  },
  "similar_genome_ids": ["CFAI_MOCK4_MORNING_005", "CFAI_PLAT_M3_042"]
}
```

The plan gets reviewed BEFORE generation starts. This prevents the most expensive failure mode: generating a full vignette only to discover the concept angle is wrong or the difficulty is miscalibrated.

### 2B. Multi-agent reviewer council
After generation, run the output through specialized review passes. Each reviewer is a focused prompt that evaluates one dimension and returns a structured score + specific fix instructions.

**Reviewers (run in sequence, not parallel — each builds on prior fixes):**

| # | Reviewer | What it checks | Score range |
|---|----------|---------------|-------------|
| 1 | **LOS Alignment** | Does the question test what the plan says it tests? Is the LOS mapping accurate? | 0–10 |
| 2 | **Technical Accuracy** | Are all calculations correct? Are financial concepts applied correctly? | 0–10 |
| 3 | **Distractor Quality** | Does each distractor map to a named archetype? Is each derivable from a specific error? | 0–10 |
| 4 | **Ambiguity Scanner** | Could a knowledgeable candidate argue for a different answer? Is the stem clear? | 0–10 |
| 5 | **CFAI Style** | Does the language, formatting, and structure match real CFAI items? | 0–10 |
| 6 | **Difficulty Calibrator** | Does the estimated difficulty match the plan target? What's the predicted p-value? | 0–10 |
| 7 | **Explanation Quality** | Are all 3 options explained? Are explanations pedagogically useful? | 0–10 |
| 8 | **Adversarial Solver** | Attempt to solve the question blind — does the correct answer emerge unambiguously? | pass/fail |

**Weighted composite score:**
LOS (15%) + Technical (20%) + Distractor (20%) + Ambiguity (15%) + Style (10%) + Difficulty (10%) + Explanation (10%) = 100%

**Thresholds:** ≥8.5 → approved | 7.0–8.49 → revision (return to generator with fix instructions) | <7.0 → reject (return to plan stage)

### 2C. Genome integration for few-shot examples
When generating a question for topic X at difficulty Y, automatically retrieve 2-3 similar questions from the genome as few-shot examples. Selection criteria: same topic, similar Bloom's level, similar reasoning type. The deep annotations from Phase 1 make this retrieval precise.

---

## Phase 3: Autoresearch Campaigns
*Goal: Systematically optimize each dimension through measured experiments*

### Campaign 1: Distractor Quality Optimization
**Hypothesis:** Different prompting strategies produce distractors of different quality.

**Variants:**
- V1 (baseline): Current skill — "create plausible distractors"
- V2 (archetype-first): Specify the archetype before writing the distractor
- V3 (error-derivation): Write the calculation error first, then derive the distractor value
- V4 (genome-seeded): Show 3 real CFAI distractors as examples before generating
- V5 (adversarial): Generate distractor, then try to distinguish it from the correct answer; iterate

**Fitness signal:** Blind ranking by the Distractor Quality reviewer (score 0-10) across 20 questions per variant.

**Decision rule:** Variant with highest mean score ± 1 SD becomes the new default.

### Campaign 2: CFAI Style Matching
**Hypothesis:** Style fidelity improves when the generator has access to compiled style patterns rather than raw examples.

**Variants:**
- V1: No style guidance (raw skill)
- V2: 3 few-shot examples from genome
- V3: Wiki style page (`cfai_voice.md`) + 1 example
- V4: Style page + few-shot examples + explicit style checklist

**Fitness signal:** CFAI Style reviewer score across 15 questions per variant.

### Campaign 3: Difficulty Calibration
**Hypothesis:** Predicted difficulty aligns better with target when the plan includes explicit difficulty levers.

**Variants:**
- V1: "Generate a moderate difficulty question"
- V2: "Generate a question with p-value ~0.60, using 3-step calculation chain"
- V3: Same as V2 but with genome exemplars at target difficulty

**Fitness signal:** Deviation between target difficulty and Difficulty Calibrator's estimate.

### Campaign 4: Plan Quality → Output Quality Correlation
**Hypothesis:** Better question plans produce better questions. Investing more in plan review pays off.

**Variants:**
- V1: Generate plan → generate question immediately
- V2: Generate plan → review plan with checklist → revise plan → generate question
- V3: Generate 3 plan variants → pick best → generate question

**Fitness signal:** Composite quality score of final output across 10 questions per variant.

---

## Phase 4: Feedback Loop + Continuous Improvement
*Goal: Learn from every generation to improve the system*

### 4A. Generation log with outcome tracking
Every generated question gets logged with its plan, all reviewer scores, revision history, and final disposition (approved/revised/rejected). This creates the training signal for future autoresearch campaigns.

### 4B. Genome growth
Approved AI-generated questions get added to the genome with `source: "ai_generated"` tag, growing the few-shot example pool. The genome becomes a flywheel: more exemplars → better generation → more exemplars.

### 4C. Periodic campaigns
After initial campaigns, run new campaigns quarterly targeting whatever dimension has the lowest mean score across recent generations.

---

## Execution Order

| Step | What | Depends on | Deliverable |
|------|------|-----------|-------------|
| **1A** | Backfill Mocks 1-3 metadata | — | Updated `cfai_mocks_1to3_vignettes.json` |
| **1B** | Deep-annotate genome | 1A | `genome_v2/` directory with enriched JSONs |
| **1C** | Build wiki knowledge pages | 1B (for pattern extraction) | `wiki/` directory |
| **2A** | Question Plan schema | 1C (wiki informs plans) | Plan schema + workflow in skill |
| **2B** | Reviewer council | 1B (scoring calibrated against genome) | 8 reviewer prompts integrated into skill |
| **2C** | Few-shot retrieval | 1B (annotations enable matching) | Retrieval function in skill |
| **3.1** | Campaign 1: Distractors | 2A + 2B | Winner variant → skill update |
| **3.2** | Campaign 2: Style | 2A + 2B + 1C | Winner variant → skill update |
| **3.3** | Campaign 3: Difficulty | 2A + 2B | Winner variant → skill update |
| **3.4** | Campaign 4: Plan quality | 2A + 2B | Winner variant → skill update |
| **4** | Feedback loop | 3.x complete | Logging + genome growth pipeline |

---

## Starting Now: Phase 1A + 1B + 1C

These three are independent enough to build together. The enriched genome feeds the wiki, and the wiki feeds the upgraded skill. Let's begin.
