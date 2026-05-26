# CFA Question Engine

An AI-powered question generation system for CFA Level I and Level II exam preparation. Built on Claude (Anthropic) with a skill-based architecture that produces publication-quality MCQs and vignette-style item sets grounded in official CFA Institute curriculum.

## What This Is

This project is a complete pipeline for:

1. **Generating CFA exam questions** — standalone MCQs (Level I) and vignette-style item sets (Level II) that match CFA Institute's psychometric standards
2. **Validating question quality** — automated checks for numerical accuracy, distractor plausibility, LOS alignment, and formatting
3. **Human testing** — a self-contained HTML app for subject-matter experts to solve questions and provide structured feedback
4. **Iterative improvement** — campaign-based evaluation cycles that systematically improve question quality across dimensions like difficulty calibration, distractor realism, and style fidelity

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Claude Skills Layer                 │
│                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │  L2 Vignette │  │  L1 MCQ      │  │  Teaching   │ │
│  │  Builder     │  │  Builder     │  │  Style      │ │
│  └──────┬───────┘  └──────┬───────┘  └──────┬─────┘ │
│         │                 │                  │       │
│  ┌──────┴─────────────────┴──────────────────┴─────┐ │
│  │           Pipeline Builder (orchestration)       │ │
│  └──────────────────────┬──────────────────────────┘ │
└─────────────────────────┼───────────────────────────┘
                          │
              ┌───────────┴────────────┐
              │                        │
    ┌─────────▼──────────┐   ┌────────▼─────────┐
    │  Validation Suite   │   │  Testing App     │
    │  (Python scripts)   │   │  (HTML + Sheets) │
    └─────────┬──────────┘   └────────┬─────────┘
              │                        │
              └────────────┬───────────┘
                           │
                  ┌────────▼─────────┐
                  │  Campaign Data   │
                  │  (JSON results)  │
                  └──────────────────┘
```

## Repository Structure

```
cfa-question-engine/
├── skills/                          # Claude skill definitions
│   ├── cfa-vignette-builder/        # L2 vignette-style item sets
│   │   └── SKILL.md                 #   735 lines — full generation spec
│   ├── cfa-l1-mcq-builder/          # L1 standalone MCQs
│   │   ├── SKILL.md                 #   788 lines — full generation spec
│   │   └── references/
│   │       ├── sample-questions.md  #   Gold-standard examples
│   │       └── topic-los-guide.md   #   LOS-to-topic mapping
│   ├── cfa-teaching-style/          # Instructor voice transformation
│   │   └── SKILL.md                 #   Pedagogical style guide
│   └── pipeline-builder/            # Orchestration & quality control
│       ├── SKILL.md                 #   Build pipeline spec
│       └── references/
│           ├── error-catalog.md     #   Known error patterns + fixes
│           ├── formula-registry.md  #   Verified CFA formulas
│           └── visual-schemas.md    #   Dual-coding visual specs
│
├── app/                             # Human testing platform
│   └── cfa_l2_intern_testing_app.html  # Self-contained testing app
│
├── validation/                      # Automated quality checks
│   ├── validate_v2.py               # General vignette validator
│   ├── validate_fi_vignette.py      # Fixed-income specific checks
│   └── validate_quant.py            # Quantitative methods checks
│
├── data/
│   ├── vignettes/                   # Generated vignette JSONs
│   │   ├── cfai_mock1_vignettes.json
│   │   ├── cfai_mock2_vignettes.json
│   │   ├── cfai_mock3_vignettes.json
│   │   ├── cfai_mock4_vignettes.json
│   │   └── cfai_mocks_1to3_vignettes.json
│   ├── schemas/
│   │   ├── genome_schema.json       # Vignette data schema
│   │   └── los_command_words.json   # CFA LOS command word definitions
│   └── campaign-results/            # Quality evaluation campaigns
│       ├── campaign{1-4}_results.json
│       └── CAMPAIGN{1-4}_RESULTS.md
│
├── curriculum/                      # Sample curriculum files (LOS only)
│   ├── l1-sample/                   # L1 LOS examples
│   └── l2-sample/                   # L2 LOS examples
│
└── docs/                            # Project documentation
    ├── ai-question-pipeline.md      # End-to-end pipeline design
    ├── mcq-authoring-guide.md       # Question writing standards
    ├── HANDOVER_INTERN_TESTING.md   # Testing platform spec
    ├── IMPLEMENTATION_PLAN.md       # System implementation plan
    ├── CORPUS_ASSESSMENT.md         # Source material analysis
    └── CORPUS_PROCESSING_ROADMAP.md # Processing pipeline plan
```

## Skills Overview

### CFA L2 Vignette Builder (`skills/cfa-vignette-builder/`)

Generates publication-quality vignette-style item sets matching CFA Level II exam format. Each vignette includes a realistic narrative with exhibits, 4-6 MCQs with full solutions, dual-coding visuals, and difficulty tiering. Built on CFA Institute's item-writing standards and psychometric best practices.

### CFA L1 MCQ Builder (`skills/cfa-l1-mcq-builder/`)

Produces standalone multiple-choice questions for CFA Level I. Parses curriculum PDFs, LOS files, and command-word definitions to ensure every question is grounded in official source material. Includes references with gold-standard examples and topic-LOS mapping.

### CFA Teaching Style (`skills/cfa-teaching-style/`)

Transforms raw CFA curriculum into pedagogical content matching a specific instructor voice — constructivist, bilingual (English/Hindi), intuitive, and anti-rote. Used for lecture scripts, slide outlines, and explainers.

### Pipeline Builder (`skills/pipeline-builder/`)

Orchestration skill that ties the pipeline together. Includes a verified formula registry, error catalog of known failure modes, and visual schema definitions for dual-coding diagrams.

## Testing App

`app/cfa_l2_intern_testing_app.html` is a self-contained HTML file (no build step, no dependencies) that:

- Presents vignettes sequentially with narratives, exhibits, and timed questions
- Reveals correct answers with full explanations after each question
- Collects structured feedback (difficulty, clarity, distractor quality, etc.)
- Auto-submits responses to a Google Sheet via Apps Script webhook
- Works offline — just open in a browser

## Validation Suite

Python scripts that check generated vignettes for:

- Numerical accuracy (recomputes all calculations)
- Answer key correctness
- LOS alignment
- Exhibit consistency
- Formula usage against the verified registry
- Distractor plausibility

## Quality Campaigns

The `data/campaign-results/` folder contains results from 4 systematic quality improvement campaigns:

1. **Campaign 1 — Distractor Quality**: Evaluated how plausible wrong answers are
2. **Campaign 2 — Style Matching**: Compared AI output against real CFAI exam style
3. **Campaign 3 — Difficulty Calibration**: Verified difficulty tiers match actual solve rates
4. **Campaign 4 — Plan Quality**: Assessed overall question construction quality

## Getting Started

### Prerequisites

- [Claude](https://claude.ai) with Cowork mode (for running skills)
- Python 3.10+ (for validation scripts)
- CFA curriculum PDFs (not included — copyrighted material)

### Quick Start

1. **Install skills** — Copy the `skills/` folders into your Claude skills directory:
   ```
   ~/.claude/skills/cfa-vignette-builder/
   ~/.claude/skills/cfa-l1-mcq-builder/
   ~/.claude/skills/cfa-teaching-style/
   ```

2. **Generate questions** — In Claude, say:
   - "Generate a CFA Level II vignette on Fixed Income credit analysis"
   - "Create 10 CFA Level I MCQs on portfolio management"
   - The skills trigger automatically based on your prompt

3. **Validate output** — Run the validation scripts against generated JSON:
   ```bash
   python validation/validate_v2.py path/to/vignette.json
   ```

4. **Test with humans** — Open `app/cfa_l2_intern_testing_app.html` in a browser, paste vignette JSON, and have subject-matter experts solve + rate the questions

### Curriculum Files

The skills expect CFA curriculum organized as:
```
cfa-l1-curriculum/
├── Ethical and Professional Standards/
│   ├── LM01/
│   │   ├── LM01_Ethics_and_Trust.pdf
│   │   └── LM01_LOS.md
│   ├── LM02/ ...
├── Quantitative Methods/ ...
```

Sample LOS files are included in `curriculum/` for reference. Full curriculum PDFs must be sourced separately (CFA Institute copyright).

## Genome Schema

Questions follow a structured JSON schema (`data/schemas/genome_schema.json`) that captures:

- Question metadata (topic, LOS, difficulty tier, command word)
- Narrative and exhibits
- Answer options with detailed explanations
- Dual-coding visual specifications
- Quality scores and validation results

## License

The skills, scripts, and app code in this repository are available for educational and research purposes. CFA curriculum content is copyrighted by CFA Institute and is not included.

## Author

Built by [Pruthvi Kalal](mailto:kalalpruthvi@gmail.com) using Claude (Anthropic).
