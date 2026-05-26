# Handover Document — Intern Testing Platform

**Date:** 2026-05-20
**Purpose:** Session continuity. Resume from this document in a fresh conversation.

---

## 1. What We're Building

A **self-contained HTML testing app** for 2-5 paid CFA L2 interns (who just completed the real L2 exam) to solve AI-generated vignettes and provide structured feedback. This is the human validation loop for our v2.5 vignette-builder skill.

---

## 2. Design Decisions (Already Confirmed)

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Panel size | 2-5 interns | Small group, qualitative + directional quantitative |
| Delivery format | Self-contained HTML file | No hosting, no accounts, no backend. Open in browser, solve, export JSON. |
| Scope | All 10 L2 topics, 10 vignettes, 40 questions | ~2 hours. Full coverage. Interns are being paid well. |
| Metadata visibility | **Hidden** — no layers, tiers, driver scores shown | Unbiased difficulty ratings. Compare against predictions afterward. |
| Item Writer Notes | **Excluded entirely** | They see only what a candidate would see: question, answer, explanation. |
| LOS anchoring | Each vignette targets 2-3 specific LOS from one learning module | Mirrors real CFAI exam construction process (confirmed via research). |
| Timeline | Within next couple of days | |

---

## 3. App Architecture

### User Flow
1. **Landing page** — intern enters name
2. **Vignette flow** — 10 vignettes presented sequentially, each with:
   - Narrative + exhibits (read phase)
   - 4 questions with A/B/C options (solve phase, timer runs silently)
   - After submitting each answer → reveal correct answer + full explanation (concept, solution steps, dual coding visual, incorrect explanations, real-world example)
   - Below explanation: **feedback panel** per question
3. **Per-vignette wrap-up** — after all 4 questions, rate the vignette overall
4. **Final export** — download all responses as JSON file, send to Pruthvi

### Feedback Collected Per Question (Structured)
- **Perceived difficulty**: Easy / Medium / Hard (compare against our predicted tier)
- **Question clarity**: 1-5 scale
- **Distractor plausibility**: 1-5 scale + "Which option could you immediately eliminate?" (A/B/C/None)
- **Explanation helpfulness**: 1-5 scale
- **Dual coding visual helpfulness**: Yes / Somewhat / No
- **Free-text comment**: open box

### Feedback Collected Per Vignette
- **Narrative realism**: 1-5 scale
- **Data sufficiency**: Too little / Just right / Too much
- **Overall quality**: 1-5 scale
- **Free-text comment**: open box

### Silent Data Captured Automatically
- Which answer selected (A/B/C) → actual p-value calculation
- Time spent per question (seconds)
- Whether answer was changed before final submit
- Distractor attraction rates (which wrong answers were chosen)

### Export Format
```json
{
  "intern_name": "...",
  "session_date": "2026-05-XX",
  "vignettes": [
    {
      "vignette_id": "V01_QUANT",
      "topic": "Quantitative Methods",
      "vignette_feedback": {
        "narrative_realism": 4,
        "data_sufficiency": "just_right",
        "overall_quality": 4,
        "comment": "..."
      },
      "questions": [
        {
          "question_number": 1,
          "answer_selected": "B",
          "correct_answer": "B",
          "is_correct": true,
          "time_seconds": 95,
          "changed_answer": false,
          "perceived_difficulty": "Medium",
          "question_clarity": 4,
          "distractor_plausibility": 5,
          "eliminatable_option": "None",
          "explanation_helpfulness": 5,
          "dual_coding_helpful": "Yes",
          "comment": "..."
        }
      ]
    }
  ]
}
```

---

## 4. What We Get Back (Analysis)

After collecting 2-5 JSON files, build an aggregation script that produces:
- **Actual vs. predicted p-values** per question (intern % correct vs. our p̂)
- **Actual vs. predicted difficulty** (their perceived Easy/Medium/Hard vs. our tier)
- **Mean quality ratings** per dimension (clarity, distractors, explanations)
- **Distractor attraction rates** — which wrong answers drew candidates
- **Flagged questions** — low clarity (<3), implausible distractors (<3), unhelpful explanations
- **Dual coding effectiveness** — % who found visuals helpful
- **Free-text comment compilation** organized by question
- **Time analysis** — which questions took longest, correlation with difficulty

---

## 5. Content Generation Plan — 10 Vignettes

### Existing vignettes (3) — need adaptation for the app
| # | Topic | Source | Status |
|---|-------|--------|--------|
| V01 | Quantitative Methods | `quant_vignette_v25_output.md` | Complete (v2.5). Strip metadata for app. |
| V02 | Equity Valuation | `test_vignette_v2_output.md` | Complete (v2.0). May need v2.5 enrichment (dual coding, concrete examples). |
| V03 | Fixed Income | `fi_vignette_v24_output.md` | Complete (v2.4). Needs v2.5 enrichment. |

### New vignettes to generate (7) — use vignette-builder v2.5 skill
| # | Topic | Target Learning Module | Why This Module |
|---|-------|----------------------|-----------------|
| V04 | Ethics | Application of the Code and Standards: Level II | Core exam topic, always tested, scenario-based |
| V05 | Economics | Currency Exchange Rates: Understanding Equilibrium Value | High-weight, quantitative, triangular arbitrage / parity conditions |
| V06 | Financial Statement Analysis | Multinational Operations | Current/temporal method, translation effects — classic L2 |
| V07 | Corporate Issuers | Analysis of Dividends and Share Repurchases | Dividend policy, share repurchase EPS impact — calculable |
| V08 | Derivatives | Pricing and Valuation of Forward Commitments | Interest rate swaps, equity forwards — core quant derivatives |
| V09 | Alternative Investments | Investments in Real Estate through Publicly Traded Securities | REIT valuation (NAV, FFO, AFFO) — concrete, calculable |
| V10 | Portfolio Management | Using Multifactor Models | APT, factor sensitivities, expected return — quantitative |

### LOS Targets Per Vignette (to be finalized, draft below)

**V04 — Ethics (Application of Code & Standards)**
- Evaluate practices, policies, and conduct relative to the CFA Institute Code of Ethics and Standards of Professional Conduct
- Explain how the practices, policies, and conduct do or do not violate the CFA Institute Code of Ethics and Standards of Professional Conduct

**V05 — Economics (Currency Exchange Rates)**
- Calculate and interpret the bid-offer spread on a spot or forward currency quotation
- Identify a triangular arbitrage opportunity and calculate its profit
- Calculate the mark-to-market value of a forward contract

**V06 — FSA (Multinational Operations)**
- Compare the current rate method and the temporal method, evaluate how each affects the parent company's balance sheet and income statement
- Calculate the translation effects and evaluate the translation of a subsidiary's balance sheet and income statement into the parent company's presentation currency
- Analyze how the current rate method and the temporal method affect financial statements and ratios

**V07 — Corporate Issuers (Dividends & Share Repurchases)**
- Calculate and compare the effect of a share repurchase on earnings per share when financed with surplus cash vs. debt
- Calculate the effect of a share repurchase on book value per share
- Calculate and interpret dividend coverage ratios based on net income and free cash flow

**V08 — Derivatives (Forward Commitments)**
- Describe how interest rate swaps are priced, and calculate and interpret their no-arbitrage value
- Describe how equity forwards and futures are priced, and calculate and interpret their no-arbitrage value
- Describe the carry arbitrage model without underlying cashflows and with underlying cashflows

**V09 — Alternative Investments (Publicly Traded RE)**
- Justify the use of net asset value per share (NAVPS) in valuation of publicly traded real estate securities and estimate NAVPS
- Describe the use of funds from operations (FFO) and adjusted funds from operations (AFFO) in REIT valuation
- Calculate and interpret the value of a REIT share using NAV, relative value (price-to-FFO and price-to-AFFO), and DCF approaches

**V10 — Portfolio Management (Multifactor Models)**
- Describe arbitrage pricing theory (APT), including its underlying assumptions and its relation to multifactor models
- Calculate the expected return on an asset given an asset's factor sensitivities and the factor risk premiums
- Explain sources of active risk and interpret tracking risk and the information ratio

---

## 6. LOS Source File

**File:** `/Users/pruthvikalal/Downloads/Purvish_CFAL2_drive/OneDrive_1_19-05-2026/2026-l2-topics-combined.pdf`
- 29 pages, 10 topics, 46 learning modules, ~370 individual LOS
- **NOT yet parsed into JSON** — first task in next session should be to extract this into `l2_los_structured.json`

### Complete Topic → Module Structure (from PDF)

**Quantitative Methods** (pp. 1-4)
1. Basics of Multiple Regression and Underlying Assumptions (3 LOS)
2. Evaluating Regression Model Fit and Interpreting Model Results (3 LOS)
3. Model Misspecification (3 LOS)
4. Extensions of Multiple Regression (3 LOS)
5. Time-Series Analysis (18 LOS)
6. Machine Learning (4 LOS)
7. Big Data Projects (8 LOS)

**Economics** (pp. 5-6)
1. Currency Exchange Rates: Understanding Equilibrium Value (14 LOS)
2. Economic Growth (12 LOS)

**Financial Statement Analysis** (pp. 7-10)
1. Intercorporate Investments (3 LOS)
2. Employee Compensation: Post-Employment and Share-Based (5 LOS)
3. Multinational Operations (10 LOS)
4. Analysis of Financial Institutions (6 LOS)
5. Evaluating Quality of Financial Reports (13 LOS)
6. Integration of Financial Statement Analysis Techniques (5 LOS)

**Corporate Issuers** (pp. 11-12)
1. Analysis of Dividends and Share Repurchases (14 LOS)
2. Environmental, Social, and Governance (ESG) (4 LOS)
3. Cost of Capital: Advanced Topics (6 LOS)
4. Corporate Restructuring (7 LOS)

**Equity Valuation** (pp. 13-16)
1. Equity Valuation: Applications and Processes (8 LOS)
2. Discounted Dividend Valuation (14 LOS)
3. Free Cash Flow Valuation (14 LOS)
4. Market-Based Valuation: Price and Enterprise Value Multiples (18 LOS)
5. Residual Income Valuation (11 LOS)
6. Private Company Valuation (10 LOS)

**Fixed Income** (pp. 17-20)
1. The Term Structure and Interest Rate Dynamics (12 LOS)
2. The Arbitrage-Free Valuation Framework (9 LOS)
3. Valuation and Analysis of Bonds with Embedded Options (18 LOS)
4. Credit Analysis Models (8 LOS)
5. Credit Default Swaps (5 LOS)

**Derivatives** (pp. 21-22)
1. Pricing and Valuation of Forward Commitments (7 LOS)
2. Valuation of Contingent Claims (15 LOS)

**Alternative Investments** (pp. 23-24)
1. Introduction to Commodities and Commodity Derivatives (10 LOS)
2. Overview of Types of Real Estate Investment (5 LOS)
3. Investments in Real Estate through Publicly Traded Securities (5 LOS)
4. Hedge Fund Strategies (10 LOS)

**Portfolio Management** (pp. 25-28)
1. Economics and Investment Markets (12 LOS)
2. Analysis of Active Portfolio Management (6 LOS)
3. Exchange-Traded Funds: Mechanics and Applications (8 LOS)
4. Using Multifactor Models (7 LOS)
5. Measuring and Managing Market Risk (10 LOS)
6. Backtesting and Simulation (8 LOS)

**Ethical and Professional Standards** (p. 29)
1. Code of Ethics and Standards of Professional Conduct (2 LOS)
2. Guidance for Standards I-VII (2 LOS)
3. Application of the Code and Standards: Level II (2 LOS)

---

## 7. Key Files Reference

### Skill & Wiki
- **Vignette-builder v2.5:** `/Users/pruthvikalal/Downloads/Purvish_CFAL2_drive/OneDrive_1_19-05-2026/skill_v2/cfa-vignette-builder/SKILL.md` (735 lines)
- **Wiki directory:** `/Users/pruthvikalal/Downloads/Purvish_CFAL2_drive/OneDrive_1_19-05-2026/wiki/`
  - `CLAUDE.md` — master index
  - `topics/` — 10 topic guides (quant_methods.md, equity_valuation.md, etc.)
  - `patterns/` — distractor_catalog.md, stem_patterns.md, difficulty_levers.md, vignette_anatomy.md, error_catalog_l2.md
  - `style/` — cfai_voice.md, exhibit_conventions.md
  - `exemplars/` — gold_vignettes.md, gold_standalones.md

### Existing Vignettes
- **Quant (v2.5):** `quant_vignette_v25_output.md` + `quant_vignette_v25.html`
- **Equity (v2.0):** `test_vignette_v2_output.md`
- **Fixed Income (v2.4):** `fi_vignette_v24_output.md`

### LOS Source
- **L2 LOS PDF:** `2026-l2-topics-combined.pdf` (29 pages, all 10 topics)

### Content Pipeline
- **MCQ authoring guide:** `/Users/pruthvikalal/projects/recurse-cfa/02-content-pipeline/mcq-authoring-guide.md`
  - Contains: 4-layer cognitive ladder (lines 130-222), difficulty rubric (lines 293-351), feedback template (lines 580-641)

### Campaign History
- `CAMPAIGN1_RESULTS.md` through `CAMPAIGN4_RESULTS.md` — all in the OneDrive folder

### Genome Files
- `cfai_mock4_vignettes.json`, `cfai_platform_qbank_180.json`, `uworld_2025_qbank.json`, `cfai_mocks_1to3_vignettes.json`
- Total: 1,548 questions in genome

---

## 8. Execution Order for Next Session

### Step 1: Parse LOS into JSON (~15 min)
Extract `2026-l2-topics-combined.pdf` into `l2_los_structured.json` with structure:
```json
{
  "topic": "Quantitative Methods",
  "modules": [
    {
      "module_name": "Basics of Multiple Regression and Underlying Assumptions",
      "los": [
        "describe the types of investment problems addressed by multiple linear regression and the regression process",
        "formulate a multiple linear regression model, describe the relation between the dependent variable and several independent variables, and interpret estimated regression coefficients",
        "..."
      ]
    }
  ]
}
```

### Step 2: Generate 7 new vignettes (~bulk of time)
Use the `cfa-vignette-builder` skill for each. Feed it:
- Topic + learning module + specific LOS targets (from Section 5 above)
- Wiki research (read the relevant topic page + patterns + style)
- Full v2.5 pipeline: plan → draft → difficulty audit → auto-validate → review council

**Parallelization opportunity:** Can launch multiple subagents for different topics simultaneously.

**For the 3 existing vignettes:**
- Quant (v2.5) — ready as-is, just strip metadata for app
- Equity (v2.0) — needs v2.5 enrichment: add dual coding visuals, concrete examples, elaboration prompts, takeaways, 8-driver scores
- Fixed Income (v2.4) — same enrichment needed

### Step 3: Build the HTML testing app (~30-45 min)
Single self-contained HTML file with embedded CSS + JS. Key features:
- Navy/gold CFAI exam styling (matching the existing quant_vignette_v25.html aesthetic)
- Collapsible answer reveals with feedback panels
- Timer (silent)
- Progress bar
- JSON export button
- No metadata shown (hidden for unbiased ratings)
- Responsive (works on laptop screens)

### Step 4: Assemble content into app
Inject all 10 vignettes into the HTML app. Strip all metadata, Item Writer Notes, layer/tier tags.

### Step 5: Build analysis script
Python script that ingests 2-5 exported JSON files and produces an analysis report.

### Step 6: QA pass
Open the final HTML, solve all 40 questions yourself to verify correctness, check all exhibits render, test the feedback panels, test JSON export.

---

## 9. v2.5 Skill Features (for reference during generation)

The vignette-builder v2.5 includes these features that must appear in every generated vignette:

- **4-layer cognitive ladder:** L1 (Concept Recognition), L2 (Direct Application), L3 (Guided Interpretation), L4 (Integrated Problem-Solving)
- **8-driver scored difficulty rubric:** computational steps, conceptual layering, trap quality, data extraction load, formula recall, cross-LOS integration, noise ratio, exhibit complexity (each scored 1-3)
- **Tier classification:** Easy (8-12), Medium (13-17), Difficult (18-24)
- **Enriched feedback per question:** Concept explanation, solution steps, dual coding visual (MANDATORY), incorrect option explanations, real-world concrete example (MANDATORY), layer-specific elaboration prompt, one-sentence takeaway
- **Psychometric metadata:** predicted p-value, target r-pbis per layer
- **Plan-first workflow:** Question plans → data map → coherence audit → draft → difficulty audit → V1-V8 auto-validation → 8-reviewer council → gate check
- **Answer position rule:** Max 2 of same letter across 4 questions
- **Narrative length:** 500-700 words per vignette

---

## 10. Dual Coding Design Note

The HTML dual coding visuals were redesigned from ASCII box-drawing art to proper HTML/CSS components:
- **Formula breakdowns** → centered formula rows + gradient number line with markers
- **Comparison panels** → styled tables with navy headers, color-coded verdict cells
- **Decision flowcharts** → vertical flex layouts with input → test → result nodes + consequence split boxes
- **Zone diagrams** → horizontal bar with color-coded zones, pointer markers, stacked tick labels

CSS classes: `.dc-panel`, `.dc-label`, `.dc-formula`, `.dc-numberline`, `.dc-compare-table`, `.dc-flow`, `.dc-zonebar`

The existing `quant_vignette_v25.html` has the reference implementation of all 4 visual types.

---

## 11. Research Finding: CFAI Exam Construction

CFAI builds exams from LOS. The pipeline is:
**Practice Analysis → CBOK → Curriculum/LOS → Item Writing → Exam Assembly**

- Item writers are contracted CFA charterholders who draft questions tied to specific LOS
- Exam forms are assembled using blueprints and psychometric criteria
- Each vignette is anchored to one primary topic, targets multiple LOS from within that topic
- Standard structure: 4 MCQs per item set, 22 item sets (88 total), 20 scored
- Our generation should mirror this: each vignette targets 2-3 specific LOS from one learning module

Source: CFAI "Where Theory Meets Practice" document + official L2 exam page
