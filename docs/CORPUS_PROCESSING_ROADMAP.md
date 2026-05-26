# CFA L2 MCQ Genome — Corpus Processing Roadmap

**Date:** 2026-05-19  
**Status:** Active  
**Total corpus:** 852 PDFs across 7 directories

---

## Current Genome Inventory

| Source | File | Format | Questions | Vignettes | Status |
|--------|------|--------|-----------|-----------|--------|
| CFAI Mock 4 | `cfai_mock4_vignettes.json` | vignette_item_set | 88 | 22 | Complete (with exhibits, Bloom's, LOS) |
| CFAI Platform Exports | `cfai_platform_qbank_180.json` | standalone_mcq | 180 | — | Complete |
| UWorld 2025 Qbank | `uworld_2025_qbank.json` | vignette_item_set | 1,016 | 190 | Complete (Bloom's tagged, 100% answers) |
| CFAI Mocks 1-3 | `cfai_mocks_1to3_vignettes.json` | vignette_item_set | 264 | 66 | Complete (OCR, 91% answers, 78% clean stems) |
| **TOTAL IN GENOME** | | | **1,548** | **278** | |

---

## Remaining Sources — Prioritized Processing Plan

### Priority 1: UWorld 2024 Qbank (Answer Keys Only)
- **Location:** `2. UWorld Qbank L2 2025/1. 2024 CFA L2 Uworld Qbank/`
- **Files:** 10 question sheets + 10 answer keys = 20 PDFs
- **Format:** IMAGE_ONLY (scanned pages, no embedded text)
- **Content:** Answer keys contain only letter answers (A/B/C) grouped by case number — no explanations or solutions
- **Question sheets:** Large image PDFs (2-6MB each) with vignette narratives + questions
- **Estimated yield:** ~300-500 questions (10 topic areas, 6-question vignettes)
- **Parser needed:** Pytesseract OCR pipeline at 3x resolution, then regex parsing
- **Value assessment:** MEDIUM — questions have answers but NO explanations/solutions. Useful for practice sets but lower genome value than UWorld 2025
- **Effort:** HIGH (OCR pipeline + answer key cross-referencing)
- **Recommendation:** Defer until OCR pipeline is proven on Premium Pack mocks

### ~~Priority 2: CFAI Premium Pack Mocks 1-3~~ ✅ COMPLETE
- **Location:** `1. 2025 CFA L2 Premium Pack/` + `kevin sir_CFA L2/9. CFA PREMIUM MOCKS/`
- **Files:** 6 question PDFs (Premium Pack) + 6 answer PDFs (Kevin Sir versions with solutions)
- **Format:** IMAGE_ONLY — processed via Pipeline B (OCR)
- **Results:** 264 questions, 66 vignettes extracted
- **Quality:** 91% answer coverage (241/264), 78% clean stems (207/264), 22% OCR-missed stems
- **Pipeline:** PyMuPDF page render (2x zoom) → Pytesseract → flexible regex parser v4
- **Key insight:** Kevin Sir PDFs contain answer explanations that Premium Pack PDFs lack
- **Output:** `cfai_mocks_1to3_vignettes.json`

### Priority 3: UWorld Old Mocks (2024)
- **Location:** `0. Notes, QS, Mocks, Qbank, Secret Sauce, HY Notes/UWorld Mock/`
- **Files:** Mixed — question sheets are native text, answer keys are image-only
- **Estimated yield:** ~176 questions (2 mocks x 88 questions)
- **Parser needed:** Hybrid — native text extraction for questions, OCR for answer keys
- **Value assessment:** MEDIUM — mock exam format but split across text/image
- **Recommendation:** Process question sheets first (easy), then OCR answer keys

### Priority 4: Kevin Sir CFA L2 Materials
- **Location:** `kevin sir_CFA L2/`
- **Files:** 429 PDFs (701MB total)
- **Content:** Mix of CFA Premium Mocks (image-only, 10-27MB each) and study materials
- **Estimated yield:** Unknown — needs deeper reconnaissance
- **Format:** Predominantly IMAGE_ONLY
- **Value assessment:** LOW-MEDIUM — likely overlaps with Premium Pack mocks
- **Effort:** VERY HIGH (429 files, mostly image-only, large file sizes)
- **Recommendation:** Catalog first to identify unique content, then selectively process

### Priority 5: IFT Notes and Study Materials
- **Location:** `0. Notes, QS, Mocks, Qbank, Secret Sauce, HY Notes/`
- **Files:** 124 PDFs (mixed formats)
- **Content:** IFT notes, Secret Sauce summaries, High Yield notes
- **Value assessment:** LOW for MCQ extraction — these are study notes, not question banks
- **Recommendation:** Skip for MCQ genome; useful as reference material for AI question generation

### Out of Scope
- **Kevin Sir CFA L3:** 160 PDFs — Level 3 content, not relevant to L2 genome
- **Root directory PDFs:** 4 files — LOS PDF (already extracted), platform exports (already processed), content description

---

## Processing Pipeline Architecture

### Pipeline A: Native Text (proven)
Used for: CFAI Mock 4, UWorld 2025, Platform Exports  
Stack: PyMuPDF → regex parser → genome JSON  
Accuracy: 100% extraction rate  

### Pipeline B: OCR (proven)
Used for: Premium Pack Mocks 1-3  
Stack: PyMuPDF page render (2x zoom) → Pytesseract → flexible regex parser v4 → genome JSON  
Accuracy: 100% structural extraction (66/66 vignettes, 264/264 questions), 91% answer matching  
Lessons learned: 2x rendered OCR >> embedded image extraction; OCR bracket mangling requires flexible `[{lL` patterns; answer pages start 2-4 pages before expected  
Reusable for: UWorld 2024, Kevin Sir materials  

### Pipeline C: Hybrid
Needed for: UWorld Old Mocks (text questions + image answers)  
Stack: Pipeline A for questions + Pipeline B for answer keys → cross-reference merge  

---

## Genome Schema Compliance

All outputs must conform to `genome_schema.json` (v1.0.0). Key fields:
- Every question: `id`, `stem`, `option_A/B/C`, `correct_answer`, `question_format`, `level`
- Vignette questions: `narrative`, `vignette_id`, `question_number_in_vignette`
- Enrichment: `blooms_level`, `command_word`, `cognitive_demand`, `los_reference`
- Exhibits: `exhibit_number`, `type`, `image_file`, `structured_data`

---

## Estimated Final Genome Size

| Source | Questions | Status |
|--------|-----------|--------|
| CFAI Mock 4 | 88 | Done |
| CFAI Platform | 180 | Done |
| UWorld 2025 | 1,016 | Done |
| CFAI Mocks 1-3 | 264 | Done (OCR) |
| UWorld 2024 | ~400 | Pending (OCR) |
| UWorld Old Mocks | ~176 | Pending (Hybrid) |
| Kevin Sir (unique) | ~200-500 | Pending (OCR + catalog) |
| **PROJECTED TOTAL** | **~2,300-2,600** | |

Current genome: **1,548 questions** (60-67% of projected total)
