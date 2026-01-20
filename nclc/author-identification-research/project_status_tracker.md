# Project Status Tracker
## Saunders/Wu Authorship Attribution

*Last updated: 2026-01-20*
*Current phase: Phase A - Phase 2 Complete*

---

## Quick Status

| Item | Status |
|------|--------|
| **Current Step** | Phase 2 Complete - Ready for Phase 3 (Feature Extraction) |
| **Blocking Issues** | None |
| **Next Action** | Extract stylometric features from text files |
| **Decisions Made** | All recommendations accepted (see below) |

---

## Completed Tasks

- [x] Initial research: Find Saunders/Wu documents
- [x] Refined research: Separate solo works from joint works
- [x] Document inventory: 21 docs identified (7 Saunders, 9 Wu, 5 joint)
- [x] Analysis plan created with decision points
- [x] Statistical validity requirements documented
- [x] Three-phase project scope defined (A: NCLC, B: Drupal, C: Compare)
- [x] **Phase 1: Document Acquisition - COMPLETE**
  - [x] Downloaded all 21 documents (20 PDFs + 1 text file)
  - [x] Verified all downloads are valid
- [x] **Phase 2: Text Extraction - COMPLETE**
  - [x] Extracted text from all PDFs using pymupdf
  - [x] Cleaned and normalized text
  - [x] **CHECKPOINT PASSED: Word counts exceed minimums**

---

## Word Count Summary (CHECKPOINT PASSED)

| Author | Word Count | Minimum | Status |
|--------|------------|---------|--------|
| **Saunders baseline** | 65,158 | 2,500 | ✅ PASS (26x minimum) |
| **Wu baseline** | 132,459 | 2,500 | ✅ PASS (53x minimum) |
| **Joint works** | 97,753 | - | (test set) |

### Per-Document Breakdown

**Saunders Solo (7 docs, 65,158 words):**
| Doc | Words |
|-----|-------|
| S1_RI_testimony | 1,324 |
| S2_rent_a_bank_testimony | 7,475 |
| S3_BNPL_fintech_testimony | 8,950 |
| S4_DC_PALs_testimony | 1,436 |
| S5_payday_lender_prepaid_cards | 8,408 |
| S6_rating_state_payroll_cards | 17,096 |
| S7_misaligned_incentives | 20,469 |

**Wu Solo (9 docs, 132,459 words):**
| Doc | Words |
|-----|-------|
| W1_automated_injustice_2009 | 18,611 |
| W2_automated_injustice_redux_2019 | 13,503 |
| W3_digital_denials_tenant_screening | 45,194 |
| W4_whos_keeping_score_testimony | 7,097 |
| W5_consumer_credit_data_testimony | 9,634 |
| W6_making_sense_credit_reports | 15,914 |
| W7_credit_reporting_overview | 18,001 |
| W8_EEOC_credit_history_statement | 3,232 |
| W9_colorado_medical_debt | 1,273 |

**Joint Works (5 docs, 97,753 words):**
| Doc | Words |
|-----|-------|
| J1_paper_statements_report | 5,537 |
| J2_credit_card_act_comments | 40,865 |
| J3_CFPB_credit_card_RFI | 28,847 |
| J4_BNPL_interpretive_rule | 16,640 |
| J5_financial_data_testimony | 5,864 |

---

## In Progress

- [ ] **Phase A: NCLC Analysis**
  - [x] Phase 1: Document Acquisition ✅
  - [x] Phase 2: Text Extraction ✅
  - [ ] Phase 3: Feature Extraction
    - [ ] Choose features
    - [ ] Run extraction
  - [ ] Phase 4: Baseline Modeling
    - [ ] Build author profiles
    - [ ] **CHECKPOINT: Cross-validation >80% accuracy?**
  - [ ] Phase 5: Attribution Analysis
    - [ ] Segment joint documents
    - [ ] Attribute segments
    - [ ] Aggregate results
  - [ ] Phase 6: Validation & Interpretation
    - [ ] Sanity checks
    - [ ] Document findings

---

## Decisions Made

All recommended options accepted:

- [x] **Download method:** curl (used successfully)
- [x] **PDF extraction:** pymupdf (used successfully)
- [x] **Include footnotes?** No (recommended)
- [x] **Include section headers?** No (recommended)
- [x] **Baseline method:** Statistical profiles (recommended)
- [x] **Segmentation:** By section headers (recommended)
- [x] **Attribution metric:** Burrows' Delta (recommended)

---

## Future Phases (Not Started)

- [ ] **Phase B: Drupal Database Analysis**
  - Scope TBD after Phase A
  - Need to inventory available documents in Drupal

- [ ] **Phase C: Cross-Validation**
  - Compare Phase A and B results
  - Assess method reliability

---

## Key Files

| File | Purpose | Location |
|------|---------|----------|
| Analysis Plan | Full methodology | `authorship_attribution_plan.md` |
| Document List | URLs for all 21 docs | `nclc_document_urls.json` |
| Technical Questions | Running research log | `technical_learning_questions.md` |
| Raw PDFs | Downloaded documents | `data/raw_pdfs/` |
| Extracted Text | Cleaned text files | `data/extracted_text/` |
| Extraction Script | Text extraction code | `scripts/extract_text.py` |
| This File | Status tracking | `project_status_tracker.md` |

---

## Session Notes

### 2026-01-20 (Current Session)
- Downloaded all 21 documents from NCLC and Congress.gov
- Phase 1 complete
- Installed pymupdf for text extraction
- Created extraction script (`scripts/extract_text.py`)
- Extracted and cleaned text from all 21 documents
- **Word count checkpoint PASSED:**
  - Saunders: 65,158 words (26x minimum)
  - Wu: 132,459 words (53x minimum)
- Phase 2 complete, ready for Phase 3

### 2026-01-19 (Previous Session)
- Launched research, identified 21 documents
- Created analysis plan with statistical validity requirements
- Defined three-phase scope (NCLC → Drupal → Compare)
- Noted JGAAP as future validation option (Python first)
- User preference: Create explicit todolists/status artifacts for continuity

---

## How to Resume

If starting a new session:

1. Upload this file and the analysis plan
2. Check "Current Step" above
3. Review any "Blocking Issues"
4. Continue from "Next Action"

If context seems lost mid-session:
- Ask Claude to review this tracker
- Reference specific phase/step numbers from the plan

---

## Questions to Research (Logged)

*Moved to technical_learning_questions.md*

---

*Update this file after each major step or session.*
