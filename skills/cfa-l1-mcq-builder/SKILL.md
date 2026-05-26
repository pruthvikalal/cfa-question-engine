---
name: cfa-l1-mcq-builder
description: >
  Build publication-quality CFA Level I standalone multiple-choice questions (MCQs) from
  uploaded CFA source files. Use this skill ANY time the user asks to: create, draft, write,
  or generate CFA Level I exam questions, practice questions, or standalone MCQs — especially
  when they attach or mention a curriculum file, LOS file, or command words file.
  Also trigger when the user mentions topics like "Level 1 ethics questions", "Level I equity MCQ",
  "fixed income practice questions", "quant methods CFA questions", "derivatives Level 1",
  "CFA Level 1 practice problems", or any CFA curriculum topic paired with question-writing.
  This skill parses uploaded curriculum, LOS, and command-word definition files to ensure every
  generated question is grounded in the exact source material — always use it rather than
  improvising CFA L1 formats or relying on internal knowledge alone.
---

# CFA Level I MCQ Builder

A skill for creating rigorous, publication-quality **CFA Level I standalone multiple-choice questions** grounded in uploaded source files — each question derived directly from the curriculum content and anchored to an exact LOS statement with its command word interpreted from the official definitions file.

> **Level I vs Level II distinction:** Level I questions are *standalone* (no multi-paragraph vignette). CFA Institute's official tagline is **"Learn and describe"** — the emphasis is on knowledge and comprehension of key terms, concepts, and formulas. Level II is "Analyze and evaluate"; Level III is "Integrate and apply." If the user is asking for Level II vignette-style item sets, use the `cfa-vignette-builder` skill instead.
>
> **Cognitive-level target:** Derived from the uploaded LOS file — each module's command verb mix determines the question set's cognitive distribution. A well-balanced Level I module typically runs ~50% comprehension / ~35% application / ~15% analysis, but this varies by topic. The one hard constraint: generating only recall questions when the LOS supports application or analysis is the most common AI failure mode — avoid it.

---

## §Evidence Discipline

Every design rule in this skill is classified into one of three categories. **Do not present Category 2 or 3 rules as if they are official CFA Institute policy.** When producing faculty-facing notes, label each applied rule with its category tag (see §Output Template → Faculty Notes).

| Tag | Category | Meaning |
|-----|----------|---------|
| `[CFA-OFFICIAL]` | 1 — Explicit CFA Institute rule | Directly stated in an official CFA Institute document (exam page, "Where Theory Meets Practice," command words file, LOS file, scoring guide, or sample question explanations) |
| `[CFA-INFERRED]` | 2 — Strong inference from CFA materials | Observed consistently across official sample questions, curriculum structure, or LOS patterns — not explicitly stated as a rule, but strongly implied by the source material |
| `[HOUSE-RULE]` | 3 — Internal AI quality rule | A design constraint added by this skill to compensate for known AI generation weaknesses; has no CFA Institute basis and should not be cited as CFA policy |

### Master Rule Classification

The table below classifies every significant design rule applied by this skill. Consult it when writing faculty notes.

**Exam structure**

| Rule | Tag |
|------|-----|
| 3 answer choices (A, B, C) per question | `[CFA-OFFICIAL]` |
| 180 total questions across two 135-minute sessions | `[CFA-OFFICIAL]` |
| 160 scored + 20 unscored (pretest) items | `[CFA-OFFICIAL]` |
| No penalty for incorrect answers; equal question weighting | `[CFA-OFFICIAL]` |
| MPS is exactly 1,600 on the 1,000–1,900 scale (effective Feb 2025) | `[CFA-OFFICIAL]` |
| Level I tagline: "Learn and describe" | `[CFA-OFFICIAL]` |

**Item format rules**

| Rule | Tag |
|------|-----|
| Prohibited options: "all of the above," "none of the above," "A and B only," "cannot determine," "not enough information" | `[CFA-OFFICIAL]` |
| Stems do not use "except," "true," or "false" | `[CFA-OFFICIAL]` |
| "Not" avoided in stems; bolded when unavoidable | `[CFA-OFFICIAL]` |
| Verbal options: shortest → longest is the default ordering convention; override when a more natural order exists | `[CFA-OFFICIAL]` — convention, not absolute |
| Numeric options ordered smallest → largest | `[CFA-OFFICIAL]` |
| Repeated language moved from options into stem | `[CFA-OFFICIAL]` |
| Options must agree grammatically with the stem | `[CFA-OFFICIAL]` |
| Approved qualifiers: most likely · least likely · best describes · most appropriate · least appropriate · most accurate · least accurate | `[CFA-OFFICIAL]` |
| "Closest to" used for all calculation stems with ascending numeric options | `[CFA-INFERRED]` |
| Sentence-completion and direct-question stem formats | `[CFA-OFFICIAL]` |
| Brief scenario (1–3 sentences) for calculation/application items | `[CFA-INFERRED]` |

**LOS and cognitive demand**

| Rule | Tag |
|------|-----|
| Questions must be anchored to an explicit LOS | `[CFA-OFFICIAL]` |
| Command word definitions govern the cognitive demand of each question | `[CFA-OFFICIAL]` |
| All 17 command words and their definitions as specified in the CFA Institute Command Words document | `[CFA-OFFICIAL]` |
| "Calculate and interpret" is an official paired construction — interpret requires verbal explanation of the numerical result | `[CFA-OFFICIAL]` |
| Discuss · Justify · Recommend are explicitly reserved for Level III | `[CFA-OFFICIAL]` |
| Explain subsumes Describe; Compare subsumes Describe and Explain; Demonstrate subsumes Calculate where relevant | `[CFA-OFFICIAL]` |
| Verb frequency hierarchy at Level I (describe/explain most common; evaluate selective) | `[CFA-INFERRED]` |
| Verb-to-stem-qualifier mapping table | `[CFA-INFERRED]` |

**Distractor design**

| Rule | Tag |
|------|-----|
| Distractors represent "common mistakes or misconceptions in calculation or logic" | `[CFA-OFFICIAL]` |
| Distractors must not be obviously wrong to a moderately prepared candidate | `[CFA-OFFICIAL]` |
| Four-category container (Calculation Errors / Conceptual Distractor Types) inferred from CFA's "calculation or logic" language | `[CFA-INFERRED]` |
| Category A: 5 named calculation-error archetypes | `[HOUSE-RULE]` |
| Category B: 5 named conceptual distractor types (Types 6–10) — scholarly anchor: Haladyna Rule #42 | `[HOUSE-RULE]` |
| Bloom's-based distractor selection guide (command word → cognitive level → distractor type) | `[HOUSE-RULE]` |
| Calibration warnings on Types 6 and 10 (partial-correctness discrimination risk) | `[HOUSE-RULE]` |
| Every distractor must have an explicit candidate-error rationale | `[HOUSE-RULE]` |
| Distractors for conceptual questions drawn only from adjacent concepts in the same curriculum file | `[HOUSE-RULE]` |

**Quality and anti-bias rules**

| Rule | Tag |
|------|-----|
| Single cognitive task per stem (cover test) | `[CFA-OFFICIAL]` |
| No content referencing ethnicity, religion, politics, or stereotypes | `[CFA-OFFICIAL]` |
| Gender-neutral or mixed-gender character names | `[CFA-OFFICIAL]` |
| Solution-first planning (correct answer derived before stem is written) | `[HOUSE-RULE]` |
| All three options must be approximately equal in length | `[HOUSE-RULE]` — softened to: avoid conspicuous length asymmetry |
| Correct answer position distributed ≤40% per letter across a batch | `[HOUSE-RULE]` — softened to: avoid obvious positional bias across a batch |
| Cognitive distribution derived from uploaded LOS verb mix, not imposed as a fixed ratio | `[HOUSE-RULE]` |
| ~50% comprehension / ~35% application / ~15% analysis as a reference benchmark for well-balanced Level I modules | `[HOUSE-RULE]` — benchmark only, not a target |
| Quality floor: flag if derived distribution is ≥80% Comprehension and offer enrichment options | `[HOUSE-RULE]` |
| Proportional question distribution across all LOS in the module | `[HOUSE-RULE]` |
| Default difficulty mix: 30% Easy / 50% Moderate / 20% Hard | `[HOUSE-RULE]` |
| File Parse Summary shown before generation begins | `[HOUSE-RULE]` |
| Running answer-position tally in Item Writer Notes | `[HOUSE-RULE]` |

---

## Input Files

This skill requires two source files and treats a third as optional enrichment.

| File | Required? | What it contains | What to extract |
|------|-----------|-----------------|-----------------|
| **Curriculum file** | ✅ Required | The actual reading/module content — definitions, frameworks, formulas, examples | Testable concepts, key terms, formulas, relationships, and any worked examples |
| **LOS file** | ✅ Required | The Learning Outcome Statements for the module(s) | Each LOS ID, the full LOS text, and the command word(s) it uses |
| **Command Words file** | Optional | CFA Institute's official definitions of every LOS command word | Override definitions for any verb found in the LOS file |

**Command words file:** The skill contains the full embedded 17-command-word table with official definitions, Bloom's mappings, subsumptions, and approved qualifiers (see §LOS Verb to Item Archetype Mapping). If no command words file is uploaded, the embedded table is used automatically — no action needed. If a command words file *is* uploaded, parse it and use it to override any matching entries in the embedded table; this handles non-standard or updated CFA versions.

**If either required file is missing:** ask for it once, clearly — do not proceed without it. Do not ask sequentially; identify all missing required files in a single message.

**Accepted formats:** PDF, Markdown, plain text, or any readable document format. Extract text from all pages of PDFs before proceeding.

---

## Quick-Start Workflow

For every question generation request, follow this sequence **in order — do not skip the parsing phase**:

1. **Parse files** — parse curriculum and LOS files (required); parse command words file if provided, otherwise use embedded table (see §File Parsing)
2. **Build LOS inventory** — map each LOS to its command word, Bloom's level, and cognitive distribution (see §LOS Inventory)
3. **Clarify** — confirm quantity, difficulty, and output mode; infer everything derivable from the files (see §Intake)
4. **Plan** — for each question, select the LOS, derive the correct answer, then design distractors
5. **Draft** — write stems → correct answer → distractors (in that order)
6. **Self-review** — run the Gate Checklist (§Gate) before presenting output
7. **Present** — format per the active output mode (§Output Modes)

---

## §File Parsing

### Step 1 — Load Command Word Definitions

**If a command words file was uploaded:** parse it first. Build an internal lookup table from the uploaded definitions — these override the embedded table for any matching verb.

**If no command words file was uploaded:** use the embedded definitions in §LOS Verb to Item Archetype Mapping as the authoritative source. No action required; proceed directly to Step 2.

In both cases, the lookup table structure is:

```
command_word → {
  definition: "...",           // CFA Institute's definition (from file or embedded table)
  subsumes: [...],             // What this verb also requires (e.g. Explain subsumes Describe)
  blooms_level: "...",         // Mapped from definition using the §LOS Verb table
  question_demand: "...",      // What the stem must require the candidate to do
  approved_qualifiers: [...],  // Which stem qualifiers fit this verb
  distractor_types: [...]      // Recommended distractor types (from §Selection Guide)
}
```

**If a command word appears in the LOS file but is absent from both the uploaded file and the embedded table**, flag it in the Parse Summary and use the closest match as a fallback.

### Step 2 — Parse the LOS File

Extract every LOS statement. For each one, record:

```
LOS_ID (e.g. "1.a") → {
  full_text: "The candidate should be able to: [verb] [concept]...",
  command_word: "[verb extracted from LOS text]",
  concept_scope: "[what the LOS covers — paraphrase]",
  testable_elements: ["element1", "element2", ...]  // discrete things that can be tested
}
```

**One LOS may contain multiple testable elements.** For example, a LOS that says "describe the characteristics and risks of X, Y, and Z" can generate a separate question for each of X, Y, and Z.

**Also note:** If a single LOS uses multiple command words (e.g. "calculate and interpret"), treat the highest-demand verb as primary and note both in the LOS record.

### Step 3 — Parse the Curriculum File

Read the full curriculum content. For each LOS in your inventory, locate and extract:

- **Definitions** of key terms used in that LOS
- **Formulas** with all variables defined
- **Relationships** stated explicitly (e.g. "X increases when Y decreases")
- **Classifications or lists** that can anchor identify/compare questions
- **Worked examples** — these reveal the calculation approach and common errors CFA assumes
- **Caveats and exceptions** — these become the basis for "least likely" or nuance questions

**Do not generate questions from LOS concepts that have no corresponding curriculum content** — if a LOS references a concept that is absent or sparse in the curriculum file, note this and ask the user for additional material.

---

## §LOS Inventory — Mapping LOS to Cognitive Demand

After parsing all three files, build the LOS inventory in two steps.

### Step A — Per-LOS table

For each LOS in the uploaded file, record:

```
| LOS ID | Command Word | Bloom's Level | Subsumes | Testable Elements | Approved Qualifiers | Distractor Types |
|--------|-------------|---------------|----------|-------------------|---------------------|-----------------|
| 1.a    | describe    | Understand    | —        | 3                 | most accurately, best describes | Type 6, Type 7 |
| 1.b    | calculate   | Apply         | —        | 2                 | closest to          | Cat A (×2)      |
| 1.c    | explain     | Understand    | describe | 2                 | most likely, most accurately | Type 7, Type 8 |
| 1.d    | compare     | Understand→Apply | describe, explain | 3 | most accurately, most likely | Type 7, Type 8 |
```

Bloom's level is read from the command word's official definition, not assigned by assumption. Use the §LOS Verb to Item Archetype Mapping table as the authoritative translation.

### Step B — Derive the module's cognitive distribution `[HOUSE-RULE]`

Count how many LOS (weighted by testable elements) fall into each Bloom's band:

```
Comprehension (Define · Describe · Identify · Explain · Contrast):  [N] LOS / [N] testable elements → [X]%
Application   (Calculate · Estimate · Interpret · Compare · Demonstrate · Formulate · Determine):  [N] LOS / [N] testable elements → [Y]%
Analysis      (Analyze · Evaluate):  [N] LOS / [N] testable elements → [Z]%
```

This derived distribution — not any fixed ratio — is the cognitive target for the question set. Questions should reflect what the module's LOS actually demand.

**Quality floor check:** If the derived distribution is ≥80% Comprehension, flag it:
> ⚠ This module's LOS are predominantly comprehension-level. Application-level questions can often still be written for Describe/Explain LOS if the curriculum contains worked examples, comparisons, or directional relationships — these allow Calculate, Compare, or Interpret stems even under a Describe LOS. Flag which LOS have this potential, and ask the user: stay faithful to the LOS verb mix, or enrich toward application where the curriculum supports it?

This is a quality prompt, not an override. Do not silently impose application-level questions on LOS that cannot support them.

**Benchmark for reference** `[HOUSE-RULE]`: A well-balanced Level I module typically runs ~50% comprehension / ~35% application / ~15% analysis. Use this only as a sanity check when reviewing the derived distribution — not as a target to impose.

**Default: distribute questions proportionally** across all LOS in the module — do not over-index on a single LOS unless the user requests otherwise or the question count is too small to cover all LOS meaningfully.

---

## §Intake — Confirming Scope Before Drafting

After parsing the files, infer everything that can be read from the files. Ask only for what cannot be inferred, in a single message. Do not ask sequentially.

| Input | How to determine | Fallback if unclear |
|-------|-----------------|---------------------|
| **Which LOS to cover** | Extracted from LOS file | Cover all LOS in file |
| **Number of questions** | User specifies | Ask — no sensible default without knowing user's purpose |
| **Cognitive mix** | Derived from LOS verb distribution (§LOS Inventory Step B) | If LOS file incomplete, ask before applying any default |
| **Difficulty mix** | User specifies | Default: 30% Easy / 50% Moderate / 20% Hard |
| **Accounting standard** | Specified in curriculum file | Default: IFRS for FSA topics |
| **Output mode** | Infer from context (see §Output Modes); ask if ambiguous | Default: Authoring |

**Do not ask for** topic, subtopic, or verb — all derivable from the LOS file. Do not ask for the command words file — the embedded table covers it. If both required files are present and the user has specified a question count, proceed to the Parse Summary without further questions.

---

## §Output Modes

The skill produces different output depending on who will use the questions. Infer the mode from context where possible; ask once if genuinely ambiguous.

| Mode | Who it's for | What to include | What to omit |
|------|-------------|-----------------|--------------|
| **Student** | Candidates practising | Questions + clean explanations only | All Item Writer Notes, Faculty Notes, LOS headers, Bloom's annotations, distractor archetypes |
| **Authoring** | Item writers reviewing draft questions | Questions + Item Writer Notes (LOS source, curriculum passage, distractor archetypes, candidate-error rationale, answer verified) | Faculty Notes evidence classification (available on request) |
| **Faculty / Review** | Course directors, QA reviewers | Full output: questions + Item Writer Notes + Faculty Notes evidence classification | Nothing |

**Inference rules:**
- If the user says "practice questions," "for students," "exam prep," or "quiz" → Student mode
- If the user says "draft," "review," "check my questions," or "authoring" → Authoring mode  
- If the user says "faculty," "QA," "evidence," "classifications," or "house rules" → Faculty/Review mode
- If files suggest an institutional authoring context (detailed LOS file, structured curriculum) and no mode is stated → Authoring mode

**Mode affects only output format — not question quality.** All three modes use identical planning, drafting, and gate-check processes. The Gate Checklist and Item Writer Notes are always produced internally; Student mode simply does not surface them in the final output.

**Switching modes:** The user can request a mode change at any point. Re-present the existing questions in the new format rather than regenerating.

---

## §LOS Verb to Item Archetype Mapping

CFA Institute defines exactly **17 official command words** `[CFA-OFFICIAL]`. The definitions below are the embedded authoritative source; they are overridden only if the user uploads a command words file with different definitions. These definitions govern both the cognitive demand of each question and the distractor types appropriate for it.

> **Critical parsing rule:** When a LOS uses a compound verb (e.g. "calculate *and* interpret"), both demands must be satisfied. The official document explicitly states "calculate and interpret" is a standard paired construction in which "interpret addresses the ability to explain verbally the numerical result." `[CFA-OFFICIAL]`

### Level I Command Words — Full Reference Table

| Command Word | CFA Official Definition (summary) | Bloom's Level | Item Archetype | Approved Stem Qualifiers |
|---|---|---|---|---|
| **Define** | State exactly the meaning of; often a building block to more advanced knowledge | Remember → Understand | Single-term precision: candidate selects the exact definition over near-synonyms | *best described as · most accurately describes* |
| **Describe** | State characteristic features; portray in words. "Describe how…" = provide an account of the ways | Understand | Feature identification: candidate selects the complete and accurate characterisation | *most accurately · best describes* |
| **Identify** | Recognise, correctly pick out or name | Remember → Understand | Spot-the-instance: candidate picks the correct example or names the correct element | *least likely · most likely* |
| **Explain** | Make clear and intelligible; provide insight into. Subsumes *describe*; subsumes *calculate* where calculations are relevant to understanding | Understand | Mechanism / relationship: candidate selects the statement that correctly explains why or how | *most likely · most accurately* |
| **Interpret** | Explain the meaning or implications of something; reach a conclusion by application of knowledge. In "calculate and interpret," addresses verbal explanation of the numerical result | Understand → Apply | Implication reading: candidate reads the meaning of a result or a feature — not just its label | *most likely · most appropriately* |
| **Compare** | State the similarities *and* differences between. Subsumes the ability to describe and explain each thing individually | Understand → Apply | Best-distinction: candidate selects the statement that correctly captures both what is shared and what differs | *most accurately · most likely* |
| **Contrast** | State the differences between (used when key understanding relates only to differences, not similarities) | Understand | Differentiator: candidate selects the statement that correctly isolates the distinction | *most accurately · best characterises* |
| **Calculate** | Compute; determine by mathematical processes. Frequently paired with *interpret* | Apply | Single-pass computation: candidate computes the target value from given inputs | *closest to* (primary default for approximation items) |
| **Estimate** | Determine an approximate value; reach an informed but possibly imprecise evaluation | Apply | Approximation: candidate applies a method to reach a defensible approximate result | *closest to · most likely* |
| **Determine** | Decide on through analysis of alternatives; find or ascertain definitely. "Determine whether…" targets a yes/no conclusion | Apply → Analyze | Decision or finding: candidate selects the correct conclusion from an analysis of alternatives | *most appropriately · most likely* |
| **Demonstrate** | Show practical mastery of; show how to accomplish something using a stated means. "High location in the RBT" (Revised Bloom's Taxonomy) | Apply → Analyze | Skill-in-action: candidate selects the response demonstrating correct execution of a procedure or principle | *most appropriately · most accurately* |
| **Formulate** | Express in a precise form; devise (develop or create something suitable to fulfilling a purpose) | Apply → Create | Construction / expression: candidate selects the correctly formulated expression, hypothesis, or strategy | *most appropriately* |
| **Analyze** | Examine the constituent parts of something and how the parts relate to each other and to the whole | Analyze | Part-whole relationship: candidate correctly identifies how components interact or what they reveal about the whole | *most likely · most accurately* |
| **Evaluate** | Reach a conclusion by application of knowledge *and judgment* | Evaluate | Judgment under conditions: candidate selects the best-supported conclusion given the facts provided | *most appropriately · most likely* |

### Level III — Reserved Command Words `[CFA-OFFICIAL]`

The following three command words are **explicitly reserved for Level III** in the official CFA document. Do not use them at Level I under any circumstances.

| Command Word | CFA Official Definition | Why Level III only |
|---|---|---|
| **Discuss** | Examine critically from various points of view, considering pros and cons and relevant details; indicates nuanced, integrative knowledge; subsumes evaluations and calculations | Requires synthesis across multiple perspectives — beyond Level I scope |
| **Justify** | Provide good reasons for; show to be valid or appropriate. Often paired as "recommend and justify" | Requires defending a position, not selecting among given options |
| **Recommend** | Advise as suitable or fit for purpose; often in "recommend and justify" | Requires generating and defending a course of action |

> **Containment relationships** `[CFA-OFFICIAL]` — these subsumption relationships are stated explicitly in the official document and govern question design:
> - **Explain** subsumes **Describe** — an Explain question can be answered correctly only if the candidate can also Describe
> - **Compare** subsumes **Describe** and **Explain** — Compare questions can test all three abilities
> - **Demonstrate** subsumes **Calculate** where calculations are relevant
> - **"Calculate and interpret"** is an official paired construction — the interpret component requires verbal explanation of what the numerical result means, not just the number itself

**Complete approved qualifier vocabulary:**

| Qualifier | Primary use | Evidence |
|---|---|---|
| most likely | Conceptual / implication questions | `[CFA-OFFICIAL]` |
| least likely | Identify what does NOT belong | `[CFA-OFFICIAL]` |
| best describes / best described as | Definition questions | `[CFA-OFFICIAL]` |
| most appropriate / least appropriate | Compliance, decision-making questions | `[CFA-OFFICIAL]` |
| most accurate / least accurate | Statement-evaluation questions | `[CFA-OFFICIAL]` |
| **closest to** | Quantitative / calculation questions (numeric options ordered low→high) | `[CFA-INFERRED]` |

> **Note on "closest to"** `[CFA-INFERRED]`: This qualifier appears in ~25% of official CFA sample questions and is the natural choice when answer choices are numeric approximations and rounding may affect the result. Use it when it reads authentically — don't force it onto stems where a direct question or a different qualifier fits better. Never use "closest to" for conceptual items or when the correct answer is exact rather than approximate.

**Prohibited qualifiers:** except · true · false · not (avoid when possible; if essential, **bold it** — see §Stems)

---

## §Planning — Solution-First, File-Grounded Approach

**Critical rules:**
1. Every question must be grounded in the curriculum file — no concept, formula, or relationship may be introduced that does not appear in the uploaded content.
2. Every question must be anchored to a specific LOS from the LOS file, using the command word as defined in the command words file.
3. Derive the correct answer and full solution path **BEFORE** writing any stem.

**For each question, follow this planning sequence:**

1. **Select the LOS** from your inventory — note its ID, full text, command word, and cognitive demand
2. **Select the testable element** — which specific concept, formula, term, or relationship from the curriculum will this question test?
3. **Locate the source passage** — identify exactly where in the curriculum file this element is defined or explained. The correct answer must be derivable from this passage alone.
4. **Derive the correct answer** — write out the full solution (formula + values for calculation questions; explicit curriculum statement for conceptual questions)
5. **Design the distractors** — identify the 2 most plausible candidate errors for this specific concept; label each with an archetype from the Distractor Playbook (§Distractor Playbook)
6. **Verify** — would a well-prepared candidate who has studied this curriculum file choose the correct answer cleanly? Would a candidate who made the specific named error arrive at each distractor?

**For calculation questions specifically:**
- Extract the formula from the curriculum file — use the exact variable names and notation used there
- Work the full arithmetic with real numbers; verify your answer independently
- Design numeric distractors by substituting specific wrong inputs — each must produce a distinct, plausible number
- Order numeric answer choices from smallest to largest
- Use "closest to:" when answer choices are numeric approximations and rounding may affect the result — the most natural qualifier for most calculation stems, but not mandatory if a direct question reads more cleanly

**For conceptual questions specifically:**
- Anchor the correct answer to a verbatim or near-verbatim statement from the curriculum file
- Distractors should come from adjacent concepts covered in the same curriculum file — not from outside the uploaded material
- Do not test nuances or exceptions that are not covered in the uploaded curriculum file



## §Stem Writing Rules

**Structure:**
- Every stem must be **self-contained**: a prepared candidate should be able to answer using the stem + CFA curriculum knowledge alone, with no reference to external information not provided
- Brief scenarios (1–3 sentences) are permitted before the question for calculation and application items — keep them tight; no word is neutral at Level I
- One cognitive task per stem — do not combine two separate skills in a single question
- Stems end with a **standard lead-in phrase** (see §LOS Mapping) or a direct question mark

**Positive phrasing preference:**
- Avoid "NOT" and negatives; if unavoidable, **bold the negative** (e.g., "Which of the following is **NOT** a characteristic of…?")
- Never use "except," "true/false," or "which of the following is false"

**Cover test:** Read the stem without looking at options. The task must be clear. If it isn't, rewrite.

**Length:** Stems should be concise. Remove any word or clause that does not constrain the answer.

---

## §Options Writing Rules

**Format:**
- Always exactly **3 options: A, B, C** — this is the CFA Level I exam format, not a stylistic preference. Never write 2 or 4 options. Never use "All of the above," "None of the above," "A and B only," "Cannot be determined," or "Not enough information" — these are explicitly prohibited.
- Each option must agree grammatically with the stem
- Move repeated language from options into the stem
- **Numeric options:** order smallest → largest; use consistent decimal places and units
- **Verbal options:** follow shortest → longest as a default ordering convention `[CFA-OFFICIAL]`, but override it when a different order reads more naturally or logically (e.g. chronological order, ascending severity). The point of the convention is to remove arbitrary variation — not to force awkward sequencing.

**Distractor quality:**
- Each distractor must represent a **credible, named misconception** — not a random wrong number
- If a candidate who made a specific, named error would arrive at a distractor, that is a good distractor
- Distractors must not be obviously wrong to a moderately prepared candidate
- No option should introduce information not available to the candidate from the stem

**Cuing avoidance — judgment principles** `[HOUSE-RULE]`
- No option should be grammatically inconsistent with the stem
- Maintain **grammatical and stylistic parallelism** across all three options — they should feel like they belong to the same question
- Avoid "absolute" language in distractors only (e.g., "always," "never") that signals it's wrong
- Avoid **conspicuous length asymmetry** — if the correct answer is substantially longer or more precisely worded than both distractors, a test-wise candidate can exploit that signal without engaging the content. The goal is that no option visually stands out as the obvious answer. This does not mean padding distractors to match length artificially; it means ensuring distractors are substantively developed, not truncated.
- Avoid **obvious positional bias across a batch** — if reviewing a completed set you notice the correct answer has defaulted to the same letter in most questions, redistribute. This is a judgment call on the whole batch, not a mechanical per-question rule.

---

## §Distractor Playbook

CFA Institute's officially stated philosophy `[CFA-OFFICIAL]`: distractors represent "common mistakes or misconceptions in calculation or logic." Analysis of official sample questions reveals four construction categories `[CFA-INFERRED]`, each containing specific named archetypes `[HOUSE-RULE]`:

### Category A — Calculation Errors `[CFA-INFERRED]`
*Use for quantitative stems. Distractors must be numerically derivable from a specific wrong input.*

| # | Archetype | What It Represents | Example |
|---|---|---|---|
| 1 | **Wrong input / horizon** | Correct formula, wrong period or rate | Annual rate instead of periodic; n=4 instead of n=3 |
| 2 | **Omitted component** | Correct setup, one term missing | HPR without dividend; WACC forgetting tax shield |
| 3 | **Intermediate-step result** | Stopped one step too early | PV of annuity without adding PV of lump sum |
| 4 | **Unit / scaling error** | Wrong unit conversion | % instead of decimal; annual vs. semi-annual; bps vs. % |
| 5 | **Sign / direction error** | Correct magnitude, reversed sign | Adding premium instead of subtracting; wrong CFO sign |

### Category B — Conceptual Distractor Types `[HOUSE-RULE]`

*Scholarly anchor: Haladyna & Downing Rule #42 — "use true statements that do not correctly answer the item." No published taxonomy classifies distractors by their logical relationship to the correct answer; these five types fill that gap. Each maps to a specific cognitive error and Bloom's level. Select by matching the command word's Bloom's level to the type's target.*

---

**Type 6 — Near-true but incomplete**

| | |
|---|---|
| **Bloom's target** | Remember → Understand (Define, Describe, Identify stems) |
| **Cognitive error** | Satisficing — candidate accepts the first plausible match without verifying completeness; partial recognition triggers a familiarity signal that feels sufficient |
| **Construction rule** | The distractor is a *subset* of the correct answer — it captures one genuine characteristic but omits a critical qualifier, condition, or required component. It is never fully correct — it is always partially correct |
| **CFA domain example** | Define/Describe stem: "Ethics involves complying with the law" (true but omits the broader moral dimension required by the full definition) |
| **Distinguishes from Type 7** | Type 7 is *fully* correct somewhere else; Type 6 is *never* fully correct — it is always an incomplete version of the truth |

⚠ **Calibration warning:** The missing element must be clearly wrong by omission to a well-prepared candidate. If detecting the gap requires expert-level scrutiny, this type traps strong candidates and degrades discrimination.

---

**Type 7 — True in a different context**

| | |
|---|---|
| **Bloom's target** | Understand → Apply (Compare, Contrast, Explain stems) |
| **Cognitive error** | False analogical transfer — candidate retrieves a fully correct concept but applies it to the wrong context based on surface similarity; proactive interference from a closely related domain |
| **Construction rule** | The distractor must be **verifiably correct** in some other context, level, or scenario — not merely plausible. It is not garbled or distorted; it is clean, accurate, and simply misplaced |
| **CFA domain example** | Compare/Contrast stem: a correct description of a proof-of-work mechanism attributed to a proof-of-stake protocol; a correct GAAP treatment applied to an IFRS question |
| **Distinguishes from Type 6** | Type 6 is incomplete; Type 7 is complete and correct — just for a different concept or scenario |

⚠ **Calibration warning:** The statement must be **unambiguously wrong in the tested context**. If the statement could plausibly apply to the tested situation, it risks being a second correct answer.

---

**Type 8 — Correct definition, wrong application**

| | |
|---|---|
| **Bloom's target** | Apply (Calculate, Estimate, Demonstrate, Identify application stems) |
| **Cognitive error** | Inert knowledge / surface-feature matching — candidate correctly recalls the definition or procedure but fails to transfer it to the specific scenario; matches surface features of the problem rather than its deep structure |
| **Construction rule** | The concept is correctly defined; the distractor misapplies it to the situation in the stem. The candidate "knows" the concept but executes it in the wrong way or wrong place |
| **CFA domain example** | Applying effective duration when the scenario calls for key rate duration; using a general WACC formula in a context where an adjusted formula is required; counting coupons incorrectly in a bond calculation while using the right formula |
| **Distinguishes from Type 7** | Type 7 is a retrieval error (wrong concept brought in); Type 8 is a transfer/execution error (right concept, wrong use) |

*This type produces the strongest diagnostic profile for application-level items — Sadler's research (30,594 students) shows correct-definition-wrong-application distractors create a "humped" option probability curve peaking at near-passing ability.*

---

**Type 9 — Reversed causal relationship**

| | |
|---|---|
| **Bloom's target** | Analyze (Analyze, Determine, Evaluate stems testing directional relationships) |
| **Cognitive error** | Causal model failure / directionality error — candidate has the correct associative model (A and B are related) but constructs the causal arrow in the wrong direction; post hoc temporal ordering confusion |
| **Construction rule** | The distractor states the correct variables but reverses cause and effect, temporal sequence, or directional relationship. The association is real; the arrow is wrong |
| **CFA domain example** | Analyze stem: "Commodity prices increase *after* inflation rates rise" (reverses the actual lead-lag relationship); "Higher rates cause bond prices to rise" (reverses direction) |
| **Distinguishes from Type 10** | Type 9 reverses the direction of the relationship; Type 10 accepts the direction but draws the wrong conclusion from it |

*Most diagnostically effective of the five types for near-passing candidates — causal misconceptions are deeply held and produce the "humped" selection curve most clearly (Sadler, DDMC paradigm).*

---

**Type 10 — Correct concept, wrong implication**

| | |
|---|---|
| **Bloom's target** | Analyze → Evaluate (Evaluate, Interpret, Explain stems where candidates must draw inferences) |
| **Cognitive error** | Invalid deduction / belief bias — candidate correctly identifies the concept and its direction but draws an incorrect policy, analytical, or strategic conclusion from it; overgeneralises beyond the concept's valid domain |
| **Construction rule** | The premise component of the distractor is accurate; the inference drawn from it is wrong. The error is in the reasoning step, not in the knowledge of the concept |
| **CFA domain example** | Evaluate/Interpret stem: "Diversification reduces portfolio risk, therefore a fully diversified portfolio has zero variance" (premise true, inference wrong); "Counterparty credit risk is normally the primary concern for OTC derivatives, therefore it is the dominant concern in a CCP-cleared context" (true generally, wrong in this specific context) |
| **Distinguishes from Type 9** | Type 9 reverses the causal arrow; Type 10 accepts the causal arrow but draws the wrong conclusion *from* it |

⚠ **Calibration warning:** Because the premise is genuinely correct, this type carries the highest risk of attracting high-ability candidates (Ludewig et al., 2023 — partial correctness features decrease discrimination). The wrong implication must be **clearly, categorically incorrect** — not subtly or debatably incorrect. If the wrongness requires careful judgment to detect, rewrite with a more categorical error.

---

### Selection Guide — Match Command Word to Distractor Type `[HOUSE-RULE]`

Select distractor types by first identifying the command word's Bloom's level from the LOS Verb table, then using the guide below. For calculation questions, always use Category A.

| Command Word | Bloom's Level | Recommended Distractor Types |
|---|---|---|
| Define · Identify | Remember → Understand | Type 6 (near-true but incomplete) + Type 7 (true in different context) |
| Describe | Understand | Type 6 + Type 7 |
| Explain · Compare · Contrast · Interpret | Understand → Apply | Type 7 (true in different context) + Type 8 (correct definition, wrong application) |
| Calculate · Estimate | Apply | 2 × Category A archetypes |
| Demonstrate · Formulate | Apply → Analyze | Type 8 (correct definition, wrong application) + one from Category A if quantitative |
| Analyze · Determine | Analyze | Type 9 (reversed causal) + Type 7 or Type 8 |
| Evaluate | Analyze → Evaluate | Type 10 (correct concept, wrong implication) + Type 9 or Type 7 |

**Hard rules that apply regardless of type selection:**
- Every distractor must have an explicit candidate-error rationale — "generally wrong" is never acceptable
- Distractors must come from concepts present in the uploaded curriculum file
- Types 6 and 10 require a calibration check: the wrongness must be categorical to a well-prepared candidate

---

## §Gate Checklist

Run before presenting any output. Fix every failure first.

**File Grounding (new — check first)**
- [ ] Every concept, term, formula, and relationship in the question exists in the uploaded curriculum file — nothing introduced from outside
- [ ] The LOS ID cited matches the question's actual cognitive demand as defined in the command words file
- [ ] The command word's CFA definition (from the command words file) is satisfied by this question's design — e.g., if the definition says "provide an in-depth account," the stem cannot be a simple recall question
- [ ] Distractors are drawn from concepts present in the uploaded curriculum file — not invented or imported from outside material
- [ ] The source passage in the curriculum file that grounds the correct answer can be cited (even if not shown to the candidate)

**Content & Accuracy**
- [ ] Question is anchored to a specific LOS — the full LOS text from the file explicitly supports this question type and verb
- [ ] LOS verb matches the cognitive demand: describe/explain for comprehension, calculate+interpret for application, evaluate for analysis
- [ ] Cognitive level distribution matches the derived LOS verb mix shown in the Parse Summary — not artificially skewed toward recall or application beyond what the LOS support
- [ ] If the module's LOS are predominantly comprehension-level, any application enrichment was explicitly agreed with the user — not silently imposed
- [ ] All information needed to answer the question is in the stem (no outside knowledge beyond what is in the curriculum file)
- [ ] Exactly one unambiguously correct answer
- [ ] Correct answer is verified: calculation shown step-by-step in Item Writer Notes; or curriculum passage cited for conceptual questions
- [ ] Every distractor is labelled with a named archetype from the Distractor Playbook and has an explicit candidate-error rationale
- [ ] CFA Institute terminology used exactly as it appears in the uploaded files

**Format Compliance**
- [ ] Exactly 3 options (A, B, C) `[CFA-OFFICIAL]`
- [ ] No "all/none of the above," "cannot be determined," "A and B only" `[CFA-OFFICIAL]`
- [ ] No "except," "true," "false" in stem `[CFA-OFFICIAL]`
- [ ] Negatives (if unavoidable) are **bolded** `[CFA-OFFICIAL]`
- [ ] Numeric options are in ascending order `[CFA-OFFICIAL]`; "closest to" used where it reads authentically for numerical approximation `[CFA-INFERRED]`
- [ ] Verbal options: default shortest → longest unless a more natural order applies `[CFA-OFFICIAL]`
- [ ] Options are grammatically and stylistically parallel `[CFA-OFFICIAL]`
- [ ] Units and decimal places consistent across all numeric options `[CFA-OFFICIAL]`

**Evidence Discipline (when producing faculty-facing notes)**
- [ ] Every design rule applied to this question is classified as `[CFA-OFFICIAL]`, `[CFA-INFERRED]`, or `[HOUSE-RULE]` in the Faculty Notes section
- [ ] No `[CFA-INFERRED]` or `[HOUSE-RULE]` rule is described as CFA Institute policy in candidate-facing text

**Anti-Cuing — judgment checks** `[HOUSE-RULE]` *(AI quality controls — not CFA Institute policy)*
- [ ] No option visually stands out as the obvious answer due to conspicuous length or precision asymmetry; if the correct answer is substantially more developed than both distractors, develop the distractors — do not truncate the correct answer
- [ ] Reviewing the whole batch: no single answer position dominates — if it does, redistribute before finalising
- [ ] No option contains absolute language ("always," "never") that appears only in distractors and telegraphs wrongness

**Stem Quality**
- [ ] Cover test passes (stem is clear without reading options)
- [ ] Single cognitive task per stem — no multi-concept combo questions
- [ ] Lead-in phrase matches LOS verb and qualifier table
- [ ] No absolute cues ("always," "never") appearing only in correct option

**Explanation Quality**
- [ ] Explanation for correct answer cites the specific curriculum passage, formula, or LOS reference; calculation shown in full for quantitative items
- [ ] Each distractor explanation names the *specific error* and explains *why it leads to that exact wrong answer* — "generally incorrect" is not acceptable

**Fairness**
- [ ] No reference to ethnicity, religion, politics, or stereotypes
- [ ] Gender-neutral or mixed-gender names
- [ ] No culturally specific scenario elements

---

## §Output Template

### Pre-question output: File Parse Summary

Always show the Parse Summary before any questions, regardless of mode — this confirms the files were read correctly and shows the derived cognitive distribution.

```
📄 Files Parsed
─────────────────────────────────────────────
Curriculum file:    [filename] — [N] pages / [N] sections extracted
LOS file:           [filename] — [N] LOS statements identified
Command Words:      [embedded table / filename if uploaded]
Output mode:        [Student / Authoring / Faculty-Review]

📋 LOS Inventory
─────────────────────────────────────────────
| LOS ID | Command Word | Bloom's Level | Subsumes | Testable Elements | Distractor Types |
|--------|-------------|---------------|----------|-------------------|-----------------|
| [id]   | [verb]      | [level]       | [or —]   | [N]               | [types]         |
...

📊 Cognitive distribution — derived from this module's LOS
─────────────────────────────────────────────
Comprehension (Define/Describe/Identify/Explain/Contrast):  [N] LOS → [X]%
Application   (Calculate/Estimate/Interpret/Compare/Demonstrate/Formulate/Determine):  [N] LOS → [Y]%
Analysis      (Analyze/Evaluate):  [N] LOS → [Z]%

Derived from uploaded LOS — not assumed.
[If ≥80% Comprehension → insert quality floor flag — see §LOS Inventory Step B]

Proceed? (Confirm or adjust before generation)
```

---

### Mode A — Student output

*Use when: candidate practice, exam prep, self-assessment. No internal scaffolding visible.*

**Per-question:**
```
Question [N]

[Scenario if needed — 1–3 sentences]

[Stem]

A. [Option]
B. [Option]
C. [Option]
```

**Answer section** (shown after all questions, or on request):
```
Question [N] — Answer: [Letter]

[Letter] is correct. [Clear explanation in plain language — cite the concept or show the
calculation. Avoid jargon unless it is the tested term.]

[Wrong letter] is incorrect. [One sentence naming the specific error.]

[Wrong letter] is incorrect. [One sentence naming the specific error.]
```

No LOS headers, no Bloom's annotations, no Item Writer Notes, no Faculty Notes.

---

### Mode B — Authoring output (default)

*Use when: drafting, reviewing, or iterating on questions. Full internal scaffolding visible; evidence classification available on request.*

**Per-question:**
```
---
Question [N]
LOS [ID]: "[Full LOS text]"
Command Word: [verb] — [CFA definition]
Cognitive Level: [Comprehension / Application / Analysis] | Difficulty: [Easy / Moderate / Hard]

[Scenario if needed — 1–3 sentences]

[Stem]

A. [Option]
B. [Option]
C. [Option]
```

**Answer section:**
```
Question [N] — Answer: [Letter]

[Letter] is correct. [Explanation citing the specific curriculum passage, formula, or concept.
Show full step-by-step calculation for quantitative items.]

[Wrong letter] is incorrect. [One sentence: name the specific error and why it produces
this exact wrong answer.]

[Wrong letter] is incorrect. [One sentence: name the specific error.]

━━━ Item Writer Notes ━━━
LOS source:               [LOS ID] — [concept/formula tested]
Curriculum passage:       [Brief quote or paraphrase from the uploaded file]
Distractor archetypes:    [Letter]: [Type — name] | [Letter]: [Type — name]
Candidate-error rationale:[Letter]: [Exact mistake → exact wrong answer] | [Letter]: [Same]
Correct answer verified:  [Formula / logical chain with numbers]
Answer position check:    [Running tally: A×N, B×N, C×N so far in this batch]
```

Faculty Notes (evidence classification) are omitted by default in Authoring mode. Add them only if the user requests them, or switch to Faculty/Review mode.

---

### Mode C — Faculty / Review output

*Use when: course directors, QA reviewers, or anyone needing full evidence classification.*

Identical to Authoring mode, plus Faculty Notes appended to every question:

```
━━━ Faculty Notes — Evidence Classification ━━━

Rules applied to this question and their evidence basis:

  [CFA-OFFICIAL]  [List each official rule used — e.g. "3-option format," "qualifier 'most likely,'
                   "stem avoids 'except'," "distractors represent common mistakes or misconceptions"]

  [CFA-INFERRED]  [List each inferred rule used — e.g. "'closest to' qualifier for calculation stem,"
                   "brief scenario for application item"]

  [HOUSE-RULE]    [List each house rule used — e.g. "distractor type: Type 8 correct-definition
                   wrong-application," "answer position assigned to balance batch distribution"]

  ⚠ Rules labelled [CFA-INFERRED] or [HOUSE-RULE] reflect this skill's design choices,
    not published CFA Institute item-writing policy. Do not cite them as CFA Institute guidance.
```

---

### Batch format (all modes)

Present all stems first (exam-style), then all answers and notes:

```
════════════════════════════════
QUESTIONS
════════════════════════════════

Question 1
[Mode-appropriate header + stem + options — no answer shown]

Question 2 ...

════════════════════════════════
ANSWERS & EXPLANATIONS
════════════════════════════════

Question 1 — Answer: [X]
[Mode-appropriate explanation + notes]

Question 2 — Answer: [X]
...
```

---

## §Common Failure Modes

| Problem | Fix |
|---------|-----|
| **LOS file missing** | **Required — ask for it once; do not invent LOS IDs or proceed without it** |
| **Curriculum file missing** | **Required — ask for it once; do not generate questions from internal knowledge** |
| **Command word in LOS not found in embedded table or uploaded file** | Flag it in the Parse Summary; use the closest match as a fallback |
| **Output mode not established** | Infer from context (see §Output Modes inference rules); if genuinely ambiguous, ask once before generating |
| **Item Writer Notes surfaced in Student mode** | Student mode shows questions and clean explanations only — strip all internal scaffolding from the output |
| **Faculty Notes omitted in Faculty/Review mode** | Faculty/Review mode always includes evidence classification — if they're missing, add them before presenting |
| **Question content not traceable to curriculum file** | Rewrite using only concepts explicitly present in the uploaded material |
| Two options could be correct | Tighten stem conditions or rewrite one distractor |
| Distractor is obviously wrong | Replace with output of a named error archetype from the Playbook |
| Distractor has no explicit candidate-error rationale | Rewrite — every distractor must be derivable from a specific mistake |
| Calculation answer doesn't verify | Rework arithmetic step-by-step; check against curriculum file formula |
| Stem requires outside knowledge | Either add context to the brief scenario or remove the untestable element |
| Options have inconsistent decimal places | Standardize all to same decimal format |
| Question tests Level II vignette-style synthesis | Simplify to single-concept knowledge/comprehension per LOS |
| Negatives not bolded | Bold "NOT," "EXCEPT," or "LEAST" wherever they appear in stems |
| Distractor with no named archetype | Assign archetype or rewrite to map to one |
| 4 options written instead of 3 | Level I is always 3 options; remove the fourth |
| Correct answer is conspicuously longer or more precise than both distractors | Develop the distractors to be more substantive — do not truncate the correct answer to match |
| All or most correct answers fall on the same letter | Review the batch and redistribute — this is a batch-level judgment, not a per-question rule |
| **Cognitive mix imposed rather than derived** | **Read the actual LOS verbs, compute the Bloom's distribution, show it in the Parse Summary — do not apply a fixed 50/35/15 ratio regardless of what the module contains** |
| Wrong verb level (used "discuss," "justify," or "recommend") | These are explicitly Level III per the CFA Command Words document — replace with a Level I verb |
| Question cognitive demand is lower than the command word requires | e.g. an "evaluate" LOS answered by a pure recall question — the item must require judgment or conclusion-drawing, not just identification |
| "Calculate and interpret" stem tests only the calculation, not the interpretation | The official paired construction requires both — add a follow-up or embed the interpretation demand in the stem |
| Subsumption violated — Explain stem doesn't require more than a Describe stem would | Explain subsumes Describe per the official document; an Explain question must require insight into mechanism or relationship, not just feature-listing |
| Distractor type mismatched to command word's Bloom's level | Check the Selection Guide — a Type 9 (reversed causal) distractor paired with a Define stem is a Bloom's mismatch |
| Terminology inconsistent with uploaded files | Use exact terms and notation as they appear in the curriculum and LOS files |
| Calculation stem uses no qualifier or an awkward phrasing | Consider "closest to" when answer choices are numeric approximations — use it where it reads naturally, not mechanically |

---

## §Reference Files

These files provide **fallback knowledge and structural guidance** — they are secondary to the uploaded input files. The uploaded curriculum, LOS, and command words files always take precedence.

- **`references/topic-los-guide.md`** — Read when: (a) the LOS file is missing or incomplete, (b) you need context on a topic's canonical subtopics to help identify testable elements, or (c) you need the distractor pattern library for a topic as a sanity check against your planned distractors
- **`references/sample-questions.md`** — Read when: you need annotated examples to calibrate question quality, option length parity, or Item Writer Notes format across different difficulty levels and topics
