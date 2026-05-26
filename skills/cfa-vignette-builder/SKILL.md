---
name: cfa-vignette-builder
description: >
  Build publication-quality CFA Level II vignette-style item sets (case vignettes + MCQs).
  Use this skill ANY time the user asks to: create, draft, write, or generate CFA exam questions,
  item sets, vignettes, practice problems, mock exam questions, or scenario-based MCQs for CFA Level II.
  Also trigger when the user mentions topics like "ethics vignette", "equity item set", "fixed income
  questions", "derivatives scenario", "portfolio management MCQ", or any CFA curriculum topic paired
  with question-writing. This skill encodes CFA Institute's item-writing standards and psychometric
  best practices — always use it rather than improvising CFA question formats.
---

# CFA Level II Vignette Builder v2

A skill for creating rigorous, publication-quality CFA Level II item sets — each comprising a realistic financial/ethical scenario vignette (500–700 words) plus 4 multiple-choice questions with exactly one correct answer and two plausible distractors.

**v2 enhancements:** Plan-first workflow, LLM Wiki integration, genome-backed few-shot examples, multi-agent reviewer council.

**v2.5 enhancements:** 4-layer cognitive ladder (L1–L4), 8-driver scored difficulty rubric, learning science feedback (dual coding, concrete examples, elaboration prompts), r-pbis targets, bank composition metadata.

---

## Knowledge Architecture

This skill operates on a three-layer knowledge system. Before generating, read the relevant wiki pages:

**Layer 1 — Genome** (raw exemplars): `genome_v2/*.json` — 532 CFAI questions with deep annotations including reasoning profiles, distractor analysis, difficulty profiles, and style profiles. Use for few-shot example retrieval.

**Layer 2 — Wiki** (compiled patterns): `wiki/` directory containing:
- `wiki/CLAUDE.md` — Master index. Read this first for orientation.
- `wiki/topics/{topic}.md` — Topic-specific patterns, concept frequencies, exemplar IDs
- `wiki/patterns/distractor_catalog.md` — 12 structural archetypes with construction rules
- `wiki/patterns/error_catalog_l2.md` — 76 reading-specific error entries with catalog IDs and cognitive error codes
- `wiki/patterns/stem_patterns.md` — Stem structure taxonomy with topic-specific frequencies
- `wiki/patterns/vignette_anatomy.md` — What makes a good CFAI vignette
- `wiki/patterns/difficulty_levers.md` — Difficulty calibration reference (now augmented by the 8-driver scored rubric in §Difficulty Audit)
- `wiki/style/cfai_voice.md` — Tone, word choice, sentence structure
- `wiki/style/exhibit_conventions.md` — Data table formatting

**Layer 3 — Schema** (this skill file + reference guides in `references/`)

---

## Quick-Start Workflow

When asked to create a vignette, follow this sequence every time:

1. **Clarify** topic, cognitive level, and any specific concepts to test (see §Intake below)
2. **Research** — read wiki topic page + distractor catalog + error catalog + style guide; retrieve 2-3 genome exemplars
3. **Plan** — create a structured Question Plan for each of the 4 questions BEFORE writing (see §Question Plan). Assign both structural archetype AND error_id/error_code to each distractor.
4. **Review Plan** — validate the plan against the plan checklist; revise if needed
5. **Draft** — write the vignette (applying §Style Compliance Checklist), then the 4 questions (stems → correct answer → distractors), plus calculation_specs for all numeric questions
6. **Difficulty Audit** — run the post-generation difficulty audit (§Difficulty Audit). Revise if predicted p-value differs from target by >0.10.
7. **Auto-Validate** — run the 8 deterministic V-checks (§Automated Validation). Fix any FAIL before proceeding.
8. **Review Council** — run 8 specialized reviewers on the draft (see §Reviewer Council)
9. **Revise** — fix all issues flagged by reviewers scoring below threshold
10. **Gate Check** — run the Gate Checklist (§Gate) as final validation
11. **Present** — format using the Output Template (§Output)

---

## §Intake — Gathering Requirements

Before drafting, confirm these inputs (infer from context where obvious; ask only for what's missing):

| Input | Options / Notes |
|-------|----------------|
| **CFA Topic (primary)** | Ethics & Professional Standards · Quantitative Methods · Economics · Financial Reporting & Analysis · Corporate Issuers · Equity Valuation · Fixed Income · Derivatives · Alternative Investments · Portfolio Management |
| **Secondary topic(s)** | Optional. At most 1 of the 4 questions should hinge on the secondary topic. |
| **Subtopic / Concept(s)** | E.g. "AFFO per share", "GIPS compliance", "duration hedging" |
| **Number of questions** | **Default: 4.** Since CBT (2021), every L2 item set is exactly 4 questions × 3 points = 12 points. |
| **Difficulty target** | Easy / Medium / Difficult (default: Medium; p-value ≈ 0.55–0.80) |
| **Cognitive layer** | L1 (Recognition) / L2 (Application) / L3 (Interpretation) / L4 (Problem-Solving). Default: infer from Bloom's. See §Cognitive Layers. |
| **Character / setting** | Optional custom names, firm type, asset class |
| **Exhibits needed?** | Auto-include data tables when quantitative computation is required |
| **Accounting standard (FSA only)** | Default: IFRS. Specify "U.S. GAAP" only if question turns on GAAP-specific treatment. |

---

## §Cognitive Layers — The Four-Layer System

Every question gets **two orthogonal tags**: a **layer** (cognitive type) and a **tier** (difficulty level). Layers describe *what kind of thinking* the question demands; tiers describe *how hard* it is. A Layer 2 question can be Medium-difficulty (3 computational steps), and a Layer 3 question can be Easy (straightforward interpretation). Both tags are assigned independently.

**Layer assignment rule:** Choose the layer based on the *highest cognitive operation* the question demands. If a question requires both calculation (L2) and interpretation of the result (L3), it is Layer 3.

| Layer | Label | What the candidate does | Command words | Bloom's | Typical tier |
|-------|-------|------------------------|---------------|---------|-------------|
| L1 | Concept Recognition | Recognizes definitions, identifies which concept/formula applies, distinguishes near-neighbors. No computation. | Define, Identify, Describe, Compare, Contrast | Remember / Understand | Easy |
| L2 | Direct Application | Selects the right formula and executes computation. 1–2 steps. | Calculate, Demonstrate, Estimate | Apply | Easy–Medium |
| L3 | Guided Interpretation | Performs computation AND interprets the result, or reasons about partial output. 2–3 steps. | Interpret, Explain, Determine | Apply / Analyze | Medium |
| L4 | Integrated Problem-Solving | Selects method, executes, interprets, avoids embedded trap. Possibly cross-LOS. 3–5 steps. | Analyze, Evaluate, Formulate, Justify, Recommend | Analyze / Evaluate | Medium–Difficult |

**Psychometric targets by layer:**

| Layer | Target p-value | Target r-pbis | Time to solve | Angoff estimate |
|-------|---------------|---------------|---------------|-----------------|
| L1 | 0.80–0.90 | ≥ 0.20 | 30–45 s | 0.80–0.90 |
| L2 | 0.65–0.80 | ≥ 0.25 | 60–75 s | 0.65–0.80 |
| L3 | 0.55–0.70 | ≥ 0.25 | 75–95 s | 0.55–0.70 |
| L4 | 0.40–0.55 | ≥ 0.30 | 95–120 s | 0.40–0.55 |

**For L2 vignettes:** A typical 4-question L2 vignette set should include at least 2 different layers, ideally 3. A common pattern is L2 + L3 + L3 + L4 or L3 + L2 + L3 + L4 — building from application to problem-solving across the set. Four questions at the same layer is a failure.

**Bank composition target:** ~25% Easy, ~50% Medium, ~25% Difficult (measured at the item bank level, not per vignette).

---

## §Research — Wiki and Genome Lookup

Before planning, gather knowledge:

1. **Read the topic page:** `wiki/topics/{topic}.md` — understand what patterns CFAI uses for this topic, what Bloom's levels dominate, and what stem patterns are typical.

2. **Read the distractor catalog:** `wiki/patterns/distractor_catalog.md` — select 6-8 archetypes across the 4 questions (2 distractors each = 8 total, using ≥3 different archetypes).

3. **Read the style guide:** `wiki/style/cfai_voice.md` — internalize the voice before writing.

4. **Retrieve genome exemplars:** From `genome_v2/`, find 2-3 questions matching:
   - Same `topic_area`
   - Similar `blooms_level` (±1)
   - Similar `reasoning_profile.reasoning_type`
   - Similar `difficulty_profile.difficulty_label`

   Use these as style anchors — not to copy, but to calibrate tone, stem length, distractor quality.

---

## §Question Plan — Plan Before You Generate

**Critical: NEVER generate a question directly. Always create a plan first.**

For each of the 4 questions, produce this structured plan:

```
QUESTION PLAN — Q[N]

Target LOS: [Learning outcome statement or concept being tested]
Concept angle: [The specific testable insight — what does a prepared candidate know that an unprepared one doesn't?]
Target Bloom's: [Level + label, e.g., "4 — Apply"]
Cognitive layer: [L1/L2/L3/L4 — determined by highest cognitive operation required]
Target difficulty tier: [Easy/Medium/Difficult + target p-value]
Stem pattern: [from stem_patterns.md — e.g., "closest_to", "most_likely"]
Reasoning type: [quantitative/qualitative/hybrid]
Steps required: [number of reasoning steps]

Correct answer: [The answer and the complete solution path — work this out FULLY before proceeding]

Misconceptions to exploit (adversarial protocol):
  Distractor 1: archetype=[structural archetype from distractor_catalog.md], error_id=[catalog ID from error_catalog_l2.md, e.g. EV-006], error_code=[FM/SB/MS/OI/AV/DF/WM/CT], error=[what the candidate does wrong], result=[computed value from error]
    Adversarial check: [Can this be distinguished from the correct answer by inspection alone? If yes, tighten.]
  Distractor 2: archetype=[structural archetype], error_id=[catalog ID], error_code=[code], error=[what the candidate does wrong], result=[computed value from error]
    Adversarial check: [Can this be distinguished from the correct answer by inspection alone? If yes, tighten.]

Data requirements:
  Required: [data points needed in vignette to answer correctly]
  Trap: [data points that feed the distractors — specify which distractor each feeds]
  Noise: [optional noise data for this question's section of the vignette]

Exhibit dependency: [yes/no — does this question need exhibit data?]

Similar genome questions: [2-3 IDs from genome with similar pattern]
```

### Vignette Data Map (Campaign 4 addition)

After completing all 4 question plans, create a data map before drafting. This eliminates orphan data and ensures clean vignette construction:

```
VIGNETTE DATA MAP

| # | Data Point | Value | Used By | Category | Location |
|---|-----------|-------|---------|----------|----------|
| 1 | [e.g., "BV per share"] | $28.50 | Q1 correct, Q1-dist-C | Required | Para 2 |
| 2 | [e.g., "Market price"] | $42.00 | Q1-dist-C, Q2-dist-B | Trap | Para 2 |
| 3 | [e.g., "WACC"] | 8.8% | — | Noise | Para 2 |
...
```

**Verify before proceeding:**
- Every Required data point appears in at least one question's solution path
- Every Trap feeds exactly one named distractor
- Noise is 10–15% of total data points
- Data sequence follows question order: Q1 data → Q2 data → Q3 data → Q4 data
- No orphan data (every data point is Required, Trap, or Noise)

### Cross-Question Coherence Audit (Campaign 4 winner, +2.10 downstream quality)

After the data map, audit the 4 plans as a set. This catches the most impactful failure modes — concept repetition (3 of 4 questions testing the same formula) and monotonous difficulty/stems:

1. **Concept diversity:** All 4 questions test genuinely different concepts (not just different numbers on the same formula). If 2+ questions share a concept, replace the weaker one.
2. **Bloom's distribution:** Mix matches the topic's typical distribution from `wiki/topics/{topic}.md`.
3. **Difficulty spread:** At least 2 different difficulty tiers. A 4-question set with all Medium is a failure.
3b. **Layer diversity:** At least 2 different cognitive layers (ideally 3). Four questions at the same layer is a failure.
4. **Stem pattern variety:** At least 2 different stem patterns (ideally 3+). Four "closest to:" questions in a row signals lazy planning.
5. **Distractor archetype diversity:** At least 4 different archetypes across 8 distractors (ideally 6+).
6. **Answer position distribution:** Correct answers spread across A/B/C — no more than 2 of the same letter.
7. **Narrative arc:** The 4 questions should follow a natural analyst workflow that the vignette can present coherently.

**If any check fails, revise the weakest plan before proceeding to drafting.**

### Plan Checklist

Before proceeding to drafting, verify ALL plans pass:

- [ ] All 4 correct answers fully worked out with complete solution paths
- [ ] All 8 distractors map to named archetypes from the catalog
- [ ] At least 4 different distractor archetypes used across the 8 distractors
- [ ] Trap data identified for every distractor that needs vignette support (archetypes 1, 6, 9, 10)
- [ ] No two questions test the same concept from the same angle
- [ ] Stem patterns are varied (at least 2 different patterns across 4 questions)
- [ ] Bloom's levels match the topic's typical distribution (see topic page)
- [ ] Cognitive layers assigned to all 4 questions; at least 2 different layers used
- [ ] Difficulty tiers achievable with the planned driver settings
- [ ] Vignette data map complete — zero orphan data, noise at 10–15%
- [ ] Cross-question coherence audit passed — all 7 checks green

---

## §Planning — Solution-First Approach

**Critical rule: derive every correct answer and full solution path BEFORE writing the vignette.**

For each question:
- Write out the complete numerical solution or logical chain
- Identify the 2 most likely candidate errors → these become distractors
- Note which section of the vignette will supply the needed data
- For each distractor: identify the specific trap data you will embed in the vignette to make that distractor derivable (see §Trap Data vs. Distractors in `references/vignette-guide.md`)

Then map secondary topics: if the scenario naturally involves adjacent curriculum areas, identify which question (if any) will draw on secondary-topic knowledge. Confirm the header label still reflects the primary topic unambiguously.

Only then construct the vignette — it supplies exactly the data required (Required), plus deliberate wrong inputs (Trap, 1–2 per vignette), plus natural contextual detail (Neutral Noise).

---

## §Vignette Construction

See `references/vignette-guide.md` for full detail. Key rules:

- **Header:** Two lines, all-caps, official CFAI format:
  ```
  TOPIC: [TOPIC NAME]
  TOTAL POINT VALUE OF THIS QUESTION SET IS 12 POINTS
  ```
- **Opening:** 2–3 sentences introducing character (Name, CFA designation, role, firm)
- **Body:** 3–5 paragraphs, short (3–5 sentences each), chronological analyst workflow
- **Exhibits:** Label as *Exhibit 1*, *Exhibit 2*; reference explicitly in text; align columns with units
- **Length:** 500–700 words
- **Content:** Three categories only — Required (needed to answer a question), Trap (feeds a specific distractor), or Neutral Noise (authentic context that tests information-filtering). Target ~10–15% neutral noise. Never have zero noise.
- **Tone:** Third-person, present tense, formal; no humor, idioms, or cultural references. Match `wiki/style/cfai_voice.md`.
- **Data sequence:** Vignette data for Q1 appears before Q2, Q2 before Q3, etc.
- **Cross-topic integration:** Header label reflects primary topic; secondary-topic content supports ≤1 question.
- **FSA accounting standard:** Default to IFRS. If testing U.S. GAAP, state explicitly.

**Style Compliance Checklist (Campaign 2 winner, +2.77 over baseline):**

The explicit-rules approach outperformed both vague style instructions and genome-anchored style examples. Apply these rules directly — do not rely on "write in CFAI style" alone:

1. **Register:** Formal-professional (analyst report, not textbook). No contractions, colloquialisms ("pretty", "a lot", "kind of"), intensifiers ("very", "extremely"), hedging ("perhaps", "maybe"), or marketing language.
2. **Person/tense:** Third person exclusively. Present tense for scenario actions ("Chen evaluates"), past tense only for established background ("the fund was established in 2018").
3. **Sentence length:** Average 15–20 words. Maximum 35. No nested subordination (avoid sentences with 3+ commas and 25+ words).
4. **Word choice:** Prefer "determine" over "figure out", "evaluate" over "assess", "indicate" over "show", "approximately" over "about", "additional" over "extra".
5. **Stem lead-ins:** Use canonical CFAI phrases only: "is closest to:", "is most likely:", "would most likely:", "should most appropriately:", "is best described as:", "is most accurate:", "is **least** likely:". End stems with a colon, never a question mark.
6. **Numbers:** Currency = $X.XX (2 decimals + symbol). Percentages = X.X% or X.XX%. Basis points = integer + "bps". Ratios = 2–3 decimals.
7. **Exhibits:** Bold centered title ("**Exhibit 1: [Description]**"), units in header parentheses, text left-aligned, numbers right-aligned, explicitly referenced in vignette text ("shown in Exhibit 1").

---

## §Question Engineering

See `references/question-guide.md` for full detail. Key rules:

**Stem:**
- One issue per stem; embed the central task in the stem itself
- End with standard CFA lead-ins from `wiki/patterns/stem_patterns.md`
- Highlight negatives: use **NOT** / **EXCEPT** (bolded) sparingly

**Options:**
- Always exactly 3 options (A / B / C) — never "All of the above" or "None of the above"
- Arrange numerics in ascending order; text options alphabetically
- All options: same grammatical structure, comparable length, same decimal/unit format
- Randomize which letter holds the correct answer across the 4 questions

**Question independence — 3 points per question:**
Each question carries exactly 3 points and must be answerable independently. No chained calculations.

**Distractors — Adversarial Generation Protocol (Campaign 1 winner, +4.82 over baseline):**

Each distractor is built through a 3-step adversarial loop:

1. **Select archetype & derive the error.** Pick a named archetype from `wiki/patterns/distractor_catalog.md` (Wrong input · Intermediate-step result · Sign/direction reversal · Constraint ignored · Concept confusion · Exhibit misread · Partial rule application · Over-generalization · Unit/scaling error · Timing error · Logical opposite · Surface-level plausibility). Then work out the specific calculation error or reasoning mistake a candidate would make — compute the distractor value from that error, do not invent a plausible-looking number first.

2. **Adversarial stress-test.** Present yourself with just the stem and all three options (correct + both distractors). Attempt to identify which is correct without the solution. If the correct answer is immediately obvious — because one distractor "looks wrong" or sits far from the other values — the distractor fails the test. Tighten it: adjust the error to produce a value closer to the correct answer, or swap in a different archetype that creates a more confusing alternative.

3. **Iterate until tight.** A distractor passes when: (a) it maps to a named archetype, (b) it is derivable from a specific, documentable error, and (c) a competent candidate who made that error would choose it with confidence. All three options should feel plausible at a glance — the spread between numeric options should be narrow enough that gut-feel elimination does not work.

This protocol replaces the prior "select archetype then generate" approach. The adversarial step is what separates 8.9/10 distractors from 7.9/10 ones — it catches "obviously wrong" values before they reach the reviewer council.

---

## §Difficulty Audit (Campaign 3 winner, +1.15 over baseline — upgraded with 8-driver scored rubric)

After drafting all 4 questions, run this self-audit before proceeding to auto-validation. The lever-settings-plus-audit approach outperformed vague labels, raw p-value targets, and genome-comparative anchoring because it both constrains generation AND catches post-hoc drift.

### Step 1: Score the 8 Difficulty Drivers (1–3 each)

For each question, score all 8 drivers. Sum determines tier.

| Driver | Score 1 | Score 2 | Score 3 |
|--------|---------|---------|---------|
| **Computational steps** | 0–1 steps | 2–3 steps | 4–5+ steps |
| **Conceptual layering** | Single concept | Concept + interpretation | Method selection + execution + interpretation |
| **Trap quality** | Catches vocabulary slips | Discriminates adjacent procedures | Evenly plausible error paths |
| **Data extraction load** | All data in one sentence | Data across paragraphs or simple exhibit | Data in exhibit requiring filtering of irrelevant values |
| **Formula recall** | Formula given or obvious | Formula must be recalled | Formula must be selected from competitors |
| **Cross-LOS integration** | Single LOS | Single LOS with edge connection | Two LOS explicitly combined |
| **Noise ratio** *(vignette-specific)* | <5% noise data | 10–15% noise data | >15% noise data |
| **Exhibit complexity** *(vignette-specific)* | No exhibit or simple 2-col table | Multi-column exhibit with units | Multiple exhibits or exhibit requiring row/column selection |

**Tier interpretation:** Sum 8–12 = Easy. Sum 13–17 = Medium. Sum 18–24 = Difficult.

### Step 2: Verify Layer–Tier Alignment

Check that the assigned cognitive layer (from §Cognitive Layers) is consistent with the scored tier:

| Layer | Typical tier range | Flag if |
|-------|-------------------|---------|
| L1 | Easy | Tier = Difficult |
| L2 | Easy–Medium | Tier = Difficult (possible but unusual) |
| L3 | Medium | Tier = Easy (likely underlayered) |
| L4 | Medium–Difficult | Tier = Easy (almost certainly misassigned) |

A flag doesn't mean automatic revision — it means double-check. An L2 question with 5 computational steps and a complex exhibit might legitimately score Difficult, but it probably should be relayered to L4 (the complexity suggests method selection is involved).

### Step 3: Estimate Predicted p-value

Using the scored drivers:
- Start at p = 0.85 (trivial baseline)
- Subtract 0.06 per computational step beyond 1 (use driver score: score 1 → 0 steps beyond 1, score 2 → subtract 0.06–0.12, score 3 → subtract 0.18–0.30)
- Subtract for Bloom's/conceptual layering: score 1 = −0.02, score 2 = −0.07, score 3 = −0.15
- Subtract for trap quality: score 1 = −0.01, score 2 = −0.04, score 3 = −0.08
- Subtract for data extraction load: score 1 = 0, score 2 = −0.03, score 3 = −0.06
- Subtract for formula recall: score 1 = 0, score 2 = −0.04, score 3 = −0.08
- Subtract for cross-LOS: score 1 = 0, score 2 = −0.02, score 3 = −0.05
- Subtract for noise ratio: score 1 = 0, score 2 = −0.02, score 3 = −0.04
- Subtract for exhibit complexity: score 1 = 0, score 2 = −0.02, score 3 = −0.04

### Step 4: Check Distractor Spread

For numeric options: (max − min) / correct × 100%.
- Easy: 8–25% spread | Medium: 3–10% | Difficult: 0.5–4%

### Step 5: Compare and Revise

**Action threshold:** If the predicted p-value differs from the target (based on tier) by more than 0.10, revise the question — adjust the driver that's most misaligned.

**r-pbis check:** Verify the question design can meet the discrimination target for its layer (L1: ≥0.20, L2: ≥0.25, L3: ≥0.25, L4: ≥0.30). A question with weak distractors will have low r-pbis regardless of difficulty.

**Monotonicity check:** Across all 4 questions, verify that target difficulties are achievable simultaneously. If the vignette contains hard-question trap data that also makes easy questions harder, adjust the data presentation.

---

## §Reviewer Council

After drafting, run the output through these 8 specialized review passes. Each reviewer evaluates one dimension and returns a score (0-10) plus specific fix instructions.

### Reviewer 1: LOS Alignment (weight: 15%)
- Does each question test what the plan says it tests?
- Is the LOS mapping accurate to the curriculum?
- Would a well-prepared candidate recognize the concept being tested?
**Fail condition:** Score < 7 → return to Plan stage.

### Reviewer 2: Technical Accuracy (weight: 20%)
- Are all calculations correct? Verify by re-computing independently.
- Are financial concepts applied correctly per the curriculum?
- Do the solution explanations accurately describe the reasoning?
**Fail condition:** Any calculation error → mandatory fix before proceeding.

### Reviewer 3: Distractor Quality (weight: 20%)
- Does each distractor map to a named archetype?
- Is each distractor derivable from a specific, identifiable error?
- Are the distractors plausible to a candidate who partially understands the concept?
- Are there at least 3 different archetypes across the 8 distractors?
- **Adversarial test:** Present just the stem + 3 options without the solution. Can you eliminate any option by inspection? If so, that distractor needs tightening (the spread is too wide or the value "looks wrong").
**Fail condition:** Any distractor without an archetype or that fails the adversarial test → must be redesigned.

### Reviewer 4: Ambiguity Scanner (weight: 15%)
- Could a knowledgeable candidate argue for a different answer?
- Is the stem clear and unambiguous?
- Does any option introduce information not in the vignette?
- Is there exactly one unambiguously correct answer per question?
**Fail condition:** Any ambiguity identified → must rewrite stem or options.

### Reviewer 5: CFAI Style (weight: 10%)
- Does the language match `wiki/style/cfai_voice.md`?
- Are formatting conventions followed (exhibit labels, number formats)?
- Is the vignette in the 500-700 word range?
- Are stem lead-in phrases canonical?
**Fail condition:** Score < 6 → rewrite non-conforming sections.

### Reviewer 6: Difficulty & Layer Calibrator (weight: 10%)
- Does the 8-driver rubric score match the target tier?
- Is the cognitive layer assignment correct (highest cognitive operation determines layer)?
- Does the layer–tier combination fall within typical ranges (see §Difficulty Audit Step 2)?
- What is the predicted p-value based on the scored drivers?
- Does the r-pbis target match the assigned layer?
**Fail condition:** Predicted p-value differs from target by > 0.15 → adjust drivers. Layer misassigned → relayer.

### Reviewer 7: Explanation & Feedback Quality (weight: 10%)
- Are all 3 options explained for every question (correct + both incorrect)?
- Do explanations cite specific vignette data or curriculum concepts?
- For quantitative questions, are solution steps explicit and sequential (not compressed)?
- Are incorrect-option explanations specific about what error the candidate made?
- **Dual coding check:** Does every answer include a visual explanation (diagram, annotated exhibit, formula breakdown, decision tree, or comparison panel)?
- **Concrete example check:** Does every answer include a 2–3 sentence real-world scenario grounding the concept?
- **Elaboration prompt check:** Is the correct layer-specific elaboration prompt included?
- **Takeaway check:** Does every answer end with a one-sentence takeaway?
**Fail condition:** Any unexplained option → must add explanation. Missing dual coding or concrete example → must add.

### Reviewer 8: Adversarial Solver (pass/fail)
- Attempt to solve each question without seeing the answers.
- Does the correct answer emerge unambiguously from the vignette data?
- Can any distractor be argued as correct?
**Fail condition:** Correct answer does not emerge clearly → rewrite question.

### Composite Score
Weighted average of Reviewers 1-7: LOS(15%) + Technical(20%) + Distractor(20%) + Ambiguity(15%) + Style(10%) + Difficulty(10%) + Explanation(10%)

**Thresholds:**
- ≥ 8.5 → **Approved** — present to user
- 7.0–8.49 → **Revision** — return to Draft stage with specific fix instructions from each reviewer
- < 7.0 → **Reject** — return to Plan stage; the question plan needs rework

---

## §Automated Validation (Pre-Council)

Run these deterministic checks BEFORE the reviewer council. They catch errors cheaply — no LLM judgment needed. Fix every failure before proceeding to the council.

| # | Check | What to verify | Pass/Fail |
|---|-------|---------------|-----------|
| V1 | **Math correctness** | For each numeric question: independently re-compute the answer from vignette inputs. Does your result match the declared correct answer? | FAIL if mismatch |
| V2 | **Distractor derivation** | For each distractor: re-execute the solution applying the stated error. Does the result match the distractor value? | FAIL if mismatch |
| V3 | **Format compliance** | Exactly 3 options (A/B/C). No "except/true/false/all of the above." Qualifier used when needed. Numeric options ascending. | FAIL on violation |
| V4 | **Narrative length** | Vignette body (excluding exhibits): 500–700 words. | FLAG if outside by >50 words |
| V5 | **Anti-signaling** | (a) Option lengths within 25% of each other (character count). (b) Parallel grammatical structure. (c) No stem word repeated only in the correct option. (d) Correct answer distributed across A/B/C across the 4 questions (no more than 2 of the same letter). | FAIL on (a)-(c); FLAG on (d) |
| V6 | **Answer-explanation consistency** | Does each explanation arrive at the same answer marked correct? Do distractor explanations reference the actual distractor values? | FAIL if contradictory |
| V7 | **Exhibit-data consistency** | Every value in exhibits is either used in a solution, supports a distractor, or is declared noise. No orphan data. | FLAG if orphans found |
| V8 | **Question independence** | Can each question be answered using only the vignette + that question's stem? No question requires the answer to another question. | FAIL if dependent |

**If any FAIL:** Fix before running the reviewer council. Do not waste council evaluation on questions with known computation errors.
**If any FLAG:** Note for the council but proceed.

---

## §Gate Checklist

Run this after the reviewer council passes. This is the final sanity check before presenting output. Fix every failure.

**Blueprint & Content**
- [ ] Topic, cognitive layer, and difficulty tier match request
- [ ] All data needed to answer every question is in the vignette
- [ ] Every piece of vignette data is categorised: Required, Trap, or Neutral Noise
- [ ] Neutral noise present (≥1 piece of contextual detail not needed for any answer)
- [ ] Every Trap data element has a corresponding distractor that exploits it
- [ ] Answer explanations written for all three options on every question
- [ ] FSA vignettes: accounting standard is unambiguous
- [ ] Cross-topic material: header reflects primary topic; secondary supports ≤1 question

**Answer Integrity**
- [ ] Exactly one unambiguously correct answer per question
- [ ] Correct answer is numerically verified
- [ ] No option introduces information not in the vignette
- [ ] Each question is independently answerable

**Stem Quality**
- [ ] Central task in stem, not split across options
- [ ] Positive phrasing; negatives bolded when used
- [ ] "Cover test" passes: stem understandable without reading options

**Options Quality**
- [ ] Exactly 3 options, labeled A / B / C
- [ ] No "All/None of the above"
- [ ] Parallel grammar and comparable length
- [ ] Consistent numeric format
- [ ] Each distractor tied to a named archetype
- [ ] No grammatical cue pointing to the key

**Language & Style**
- [ ] Present tense, third-person, formal tone
- [ ] No idioms, slang, or culturally loaded language
- [ ] Acronyms defined on first use

**Numbers & Exhibits**
- [ ] Currency: 2 decimal places with symbol
- [ ] Percentages: 1–2 decimal places with %
- [ ] Exhibit labels match text references
- [ ] All arithmetic verified
- [ ] Vignette data sequence mirrors question order

**Feedback & Learning Science**
- [ ] Every answer includes a visual explanation (dual coding)
- [ ] Every answer includes a concrete real-world example (2–3 sentences)
- [ ] Every answer includes the layer-appropriate elaboration prompt
- [ ] Every answer ends with a one-sentence takeaway
- [ ] Solution steps are explicit and sequential (not compressed)

**Fairness**
- [ ] No content referencing ethnicity, religion, politics, or stereotypes
- [ ] Gender-neutral or mixed-gender character names

---

## §Output Template

Present every item set in this exact structure:

```
---
TOPIC: [TOPIC NAME]
TOTAL POINT VALUE OF THIS QUESTION SET IS 12 POINTS
---

[Vignette body — 500–700 words, with Exhibit(s) inline]

---
Questions
---

**Question 1**
[Stem ending with standard lead-in phrase]

A. [Option]
B. [Option]  
C. [Option]

**Question 2** ... [repeat × 4]

---
Answers
---

**1. [Correct letter] is correct.**

**Concept:** [Name the rule, formula, or principle being tested. One sentence.]

**Solution steps:**
1. [First step — what the candidate identifies or computes first]
2. [Second step]
3. [Third step, if applicable]

**Visual explanation (dual coding — MANDATORY):**
*[Every answer MUST include a visual representation alongside the verbal explanation. Dual coding creates two independent memory retrieval pathways. Choose the most appropriate format:]*
- *Annotated version of the exhibit with correct values highlighted and solution path marked*
- *Worked calculation timeline showing each step as a visual flow*
- *Decision diagram (e.g., "callable? → yes: OAS < Z-spread")*
- *Formula breakdown with labeled components and arrows showing which input maps to which term*
- *Comparison panel: correct approach vs. common incorrect approach side by side*
- *Number line or distribution showing where the correct answer falls relative to distractors*

[Wrong letter] is incorrect. [Specific description of the reasoning error — not just "wrong" but what the candidate did wrong and why it leads to this value.]

[Wrong letter] is incorrect. [Specific description of the reasoning error.]

**Real-world example (concrete example — MANDATORY):**
*[2–3 sentences grounding this concept in a specific, memorable real-world situation. Use named industries, plausible figures, and realistic contexts. This is not decoration — concrete information is retained better than abstract information.]*

**Elaboration prompt (layer-specific):**
*[Include the appropriate prompt based on the question's cognitive layer:]*
- *L1: "In your own words, explain what this concept means and why the other options don't fit."*
- *L2: "Walk through the steps you used to arrive at your answer."*
- *L3: "What does this result tell you? Why does this approach apply here instead of an alternative?"*
- *L4: "What were the key judgment calls in this problem? What would change if the scenario were different?"*

**Takeaway:** [One sentence reinforcing the durable pattern or trap to avoid.]

---

[Repeat for Q2–Q4]

---
Calculation Specs (internal — deterministic math verification)
---

**Q1**
```json
{
  "solver_type": "formula",
  "formula_id": "[formula name from curriculum]",
  "inputs": { "var1": value1, "var2": value2 },
  "expression": "[machine-parseable expression]",
  "expected_answer": [numeric result],
  "rounding_rule": "[nearest_0.01 / nearest_0.01_percent / etc.]",
  "tolerance": 0.01,
  "distractor_specs": [
    {
      "error_id": "[catalog ID, e.g., EV-006]",
      "error_code": "[FM/SB/MS/OI/AV/WM/CT]",
      "expression": "[expression applying the error]",
      "expected_answer": [distractor value],
      "maps_to_option": "[A/B/C]"
    },
    { ... }
  ]
}
```
[Repeat for Q2–Q4. For qualitative questions, omit calculation_spec and note "qualitative — no calculation_spec".]

---
Item Writer Notes (internal — not shown to candidates)
---

**Q1**
*Question Plan:* [LOS target, concept angle, target difficulty]
*Cognitive layer:* [L1/L2/L3/L4] | *Difficulty tier:* [Easy/Medium/Difficult]
*8-driver scores:* steps=[1-3] layering=[1-3] trap=[1-3] extraction=[1-3] recall=[1-3] cross-LOS=[1-3] noise=[1-3] exhibit=[1-3] | sum=[8-24] → [tier]
*Predicted p-value:* [X.XX] | *Target p-value:* [X.XX] | *Δ:* [X.XX]
*Target r-pbis:* [≥X.XX based on layer]
*Distractor archetypes:* [Wrong letter]: archetype=[structural archetype] code=[error code] id=[catalog ID] | [Wrong letter]: archetype=[structural archetype] code=[error code] id=[catalog ID]
*Neutral noise used:* [Which vignette detail(s) are pure noise]
*Trap data used:* [Which vignette detail(s) are traps and which distractor they feed]
*Similar genome questions:* [2-3 IDs from genome_v2]
*Reviewer scores:* LOS=X, Technical=X, Distractor=X, Ambiguity=X, Style=X, Difficulty=X, Explanation=X | Composite=X.X

[Repeat for Q2–Q4]
```

---

## §Reference Files

Read these when you need deeper guidance:

- **`references/vignette-guide.md`** — Full vignette anatomy, style rules, do/don'ts, and 3 annotated skeleton templates
- **`references/question-guide.md`** — Stem writing rules, full Distractor Playbook, cueing avoidance, psychometrics primer
- **`wiki/patterns/error_catalog_l2.md`** — Reading-specific error entries with catalog IDs (ETH-001 through AI-006) and cognitive error codes (FM/SB/MS/OI/AV/DF/WM/CT). Consult when selecting distractor error modes — pair each error_id with a structural archetype for dual-dimension tagging.
- **`wiki/patterns/distractor_catalog.md`** — 12 structural archetypes (wrong_input, timing_error, etc.). Used alongside the error catalog for complete distractor classification.

---

## §Autoresearch Hooks

This skill is designed for iterative improvement through measured experiments.

**Logging:** Every generated vignette should be logged with its question plans, reviewer scores, and final disposition. This creates training data for future optimization.

**Variant testing:** When testing a new approach, generate 5 vignettes with the new approach and 5 with the current approach. Compare composite scores.

**Fitness signals:** The reviewer council scores are the primary fitness signal. Track mean scores per dimension over time. The dimension with the lowest mean is the next optimization target.

### Completed Campaigns

**Campaign 1 — Distractor Quality Optimization**
Tested 5 variants across 4 topics (FI, Ethics, EV, Derivatives), 8 distractors each:

| Variant | Mean | Std | Key trait |
|---------|------|-----|-----------|
| V1_baseline ("create plausible distractors") | 4.12 | 0.48 | No structure |
| V2_archetype_first (select archetype, then generate) | 7.88 | 0.33 | Named archetypes |
| V3_error_derivation (write the error first, derive value) | 5.94 | 0.73 | Error-first but no archetype |
| V4_genome_seeded (show real CFAI distractors as examples) | 8.62 | 0.74 | Genome-backed |
| **V5_adversarial** (generate → stress-test → iterate) | **8.94** | **0.77** | **Winner — now default** |

**Key insight:** V5 wins because it combines archetype naming + error derivation + adversarial tightening. The stress-test step catches "obviously wrong" values that pass V2's archetype-only filter. Integrated into §Question Engineering as the Adversarial Generation Protocol.

**Campaign 2 — CFAI Style Matching**
Tested 5 variants on Fixed Income (corporate bond credit analysis), scored on 7 dimensions (register, person/tense, sentence metrics, word choice, stem lead-ins, number formatting, exhibit formatting):

| Variant | Composite | Key trait |
|---------|-----------|-----------|
| V1_baseline (no style guidance) | 6.89 | Contractions, colloquialisms, non-canonical stems |
| V2_vague ("write in CFAI style") | 9.05 | Good register but stem lead-ins only partial |
| **V3_explicit_rules** (full voice guide rules) | **9.66** | **Winner — perfect stems + register** |
| V4_genome_anchored (real CFAI excerpt as example) | 9.63 | Near-winner — minor number format gap |
| V5_rules_plus_revision (rules + self-revision pass) | 9.63 | Tied V4 — revision pass adds cost, no quality gain over V3 |

**Key insight:** Explicit rules beat both vague instructions (+2.77) and genome anchoring (+0.03). The model needs the actual rules, not just an example to imitate. The self-revision pass (V5) adds token cost without measurable quality gain — the rules themselves are sufficient. Integrated into §Vignette Construction as the Style Compliance Checklist.

**Campaign 3 — Difficulty Calibration**
Tested 5 variants on Economics (covered interest rate parity), 3 target difficulties (Easy p=0.75, Moderate p=0.60, Hard p=0.40):

| Variant | Composite | Avg |p-diff| | Key trait |
|---------|-----------|-----------|-----------|
| V1_baseline (vague label only) | 7.49 | 0.090 | Consistently overshoots (makes everything too easy) |
| V2_lever_settings (explicit 7-lever settings) | 8.47 | 0.033 | Good structure, slight moderate-difficulty overshoot |
| V3_target_pvalue (p-value + calibration table) | 8.38 | 0.030 | Good alignment but less lever control |
| V4_genome_comparative (genome examples per difficulty) | 8.47 | 0.023 | Tied V2, good extreme calibration |
| **V5_levers_plus_audit** (levers + post-generation audit) | **8.64** | **0.013** | **Winner — tightest alignment across all targets** |

**Key insight:** V5 wins because the post-generation audit catches drift — the model sets levers correctly but sometimes drifts during generation. The audit (count actual steps, measure distractor spread, estimate p-value, revise if off by >0.10) is a cheap, effective correction. V1 baseline systematically makes "hard" questions too easy (p=0.52 vs target 0.40). Integrated into the workflow as §Difficulty Audit.

**Campaign 4 — Plan Quality**
Tested 5 variants on FRA (pension accounting under IFRS), scored on 6 dimensions (plan completeness, solution-first adherence, distractor planning, data mapping, cross-question coherence, downstream reviewer score):

| Variant | Composite | Reviewer↓ | Key trait |
|---------|-----------|-----------|-----------|
| V1_no_plan (direct generation) | 3.16 | 7.20 | No structure, concept repetition, no trap data |
| V2_minimal_plan (LOS + answer only) | 5.68 | 7.85 | Concepts diversify but distractors unplanned |
| V3_current_template (full plan) | 9.37 | 8.65 | Strong baseline — all fields populated |
| V4_plan_plus_datamap (plan + data map) | 9.71 | 9.00 | Data map eliminates orphans |
| **V5_plan_datamap_coherence** (plan + data map + coherence audit) | **9.75** | **9.30** | **Winner — +2.10 downstream quality** |

**Key insight:** The data map and coherence audit are small additions that compound dramatically. V3→V4 (+0.35 reviewer composite) comes from eliminating orphan data and tightening trap/noise ratios. V4→V5 (+0.30 more) comes from catching concept repetition and monotonous difficulty/stems. The coherence audit's 7 checks are cheap — they're checklist items, not generation — but they prevent the most common planning failures. Integrated as the Vignette Data Map and Cross-Question Coherence Audit in §Question Plan.

### All Campaigns Complete

Four campaigns tested four optimization dimensions. Combined skill improvement from all campaigns:
- **Campaign 1 (Distractors):** V5_adversarial → +4.82 distractor score over baseline
- **Campaign 2 (Style):** V3_explicit_rules → +2.77 style composite over baseline
- **Campaign 3 (Difficulty):** V5_levers_plus_audit → +1.15 calibration composite, avg |p-diff| = 0.013
- **Campaign 4 (Planning):** V5_plan_datamap_coherence → +2.10 downstream reviewer composite

---

## Common Failure Modes (Quick Fix)

| Problem | Fix |
|---------|-----|
| Two options could be correct | Tighten vignette data or rewrite one distractor |
| Distractor is obviously wrong | Replace with output of a named error archetype |
| Distractor has no origin in the vignette | Add matching trap data, or use concept-confusion archetype |
| Stem is a "window dressing" question | Ensure answer requires specific vignette data |
| Numbers inconsistent across options | Standardize decimal places and units |
| Vignette too long (>700 words) | Audit each fact — if not Required, Trap, or Noise, cut |
| Zero extraneous information | Add 1–2 neutral noise details |
| Vignette too short / data missing | Add exhibit with numerical data |
| Interdependent questions | Rewrite so vignette supplies all inputs directly |
| Answer explanations only cover correct option | Write one sentence per wrong option |
| Vignette data appears after the question that needs it | Reorder paragraphs |
| Writing 6 questions instead of 4 | CBT standard is 4 per item set |
| No question plan created | STOP — go back to §Question Plan |
| Reviewer council not run | STOP — go back to §Reviewer Council |
| Missing dual coding in feedback | Add visual explanation (diagram, annotated exhibit, formula breakdown) |
| Missing concrete example in feedback | Add 2–3 sentence real-world scenario |
| All 4 questions at same cognitive layer | Redesign at least 1 question to target a different layer |
| Layer–tier mismatch flagged | Re-examine: either relayer the question or verify the unusual combination is intentional |
