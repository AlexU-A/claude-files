# Authorship Attribution Analysis Plan
## Saunders & Wu (NCLC)

*Created: 2026-01-19*
*For execution in: Claude Code*

---

## Project Scope (Full)

This analysis has **three phases**:

| Phase | Data Source | Purpose |
|-------|-------------|---------|
| **Phase A** | NCLC documents (web) | Initial attribution analysis |
| **Phase B** | Local Drupal database | Parallel analysis with different corpus |
| **Phase C** | Compare A & B | Validate accuracy assumptions, assess method reliability |

This plan covers **Phase A**. Phases B and C will be planned after A produces results.

---

## Statistical Validity Requirements

Before starting, we need to verify we have enough data for reliable results.

### Minimum Sample Sizes (Rules of Thumb from Stylometry Literature)

| Requirement | Minimum | Ideal | Our Status |
|-------------|---------|-------|------------|
| **Words per author baseline** | 2,500 | 5,000-10,000 | TBD after extraction |
| **Documents per author** | 3-5 | 7+ | ✅ Saunders: 7, Wu: 9 |
| **Segment size for attribution** | 250-500 words | 500-1,000 words | Will verify |
| **Test documents (joint works)** | 2-3 | 5+ | ✅ 5 joint docs |

### Pre-Analysis Checklist

Before proceeding past Phase 2 (text extraction), we must verify:

- [ ] **Total word count per author** meets minimum (2,500+ each)
- [ ] **No single document dominates** the baseline (check distribution)
- [ ] **Document types are comparable** across authors (both have testimony, reports, etc.)
- [ ] **Time period coverage** is similar (no major stylistic drift over decades)

If we fall short, options include:
1. Find additional documents
2. Adjust method (some techniques work with smaller samples)
3. Acknowledge reduced confidence in findings

### Cross-Validation Design

To assess accuracy before applying to joint works:

1. **Leave-one-out CV**: For each solo doc, train on others, predict authorship
2. **Expected accuracy**: >80% correct attribution = proceed with confidence
3. **If accuracy is low**: Features may not distinguish these authors well—reconsider approach

---

## Overview

**Goal:** Determine which author (Lauren Saunders or Chi Chi Wu) wrote which sections of their co-authored documents, using stylometric analysis.

**Approach:** Build stylistic baselines from each author's solo/separate works, then compare those baselines against sections of joint works.

**Document Sets:**
- SET 1: Lauren Saunders without Wu (7 docs) → baseline
- SET 2: Chi Chi Wu without Saunders (9 docs) → baseline  
- SET 3: Joint works (5 docs) → test set

---

## PHASE 1: Document Acquisition

### Step 1.1: Download PDFs

**Task:** Fetch all 21 documents from URLs in the research artifact.

**Approaches:**

| Approach | Tool | Pros | Cons |
|----------|------|------|------|
| **A. Shell script (recommended)** | `wget` or `curl` | Fast, parallel downloads, no dependencies | Some URLs may need headers |
| **B. Python script** | `requests` | More control over error handling, can log failures | Slower, more code |
| **C. Browser automation** | Playwright/Selenium | Handles JS-rendered pages | Overkill for direct PDF links |

**Claude's capability:** I can write and execute the download script in Claude Code. I cannot access the URLs directly from this chat interface.

**Decision needed:** Choose A or B. (A is faster for straightforward PDF links)

**Output:** `/data/raw_pdfs/saunders/`, `/data/raw_pdfs/wu/`, `/data/raw_pdfs/joint/`

---

### Step 1.2: Verify Downloads

**Task:** Confirm all files downloaded correctly, check file sizes, identify any failures.

```bash
# Quick verification
ls -la data/raw_pdfs/*/*.pdf | wc -l  # Should be 21
file data/raw_pdfs/*/*.pdf | grep -v "PDF document"  # Should be empty
```

**Claude's capability:** Can do this fully in Claude Code.

---

## PHASE 2: Text Extraction

### Step 2.1: Extract Text from PDFs

**Task:** Convert PDFs to clean plaintext while preserving document structure.

**Approaches:**

| Approach | Tool | Pros | Cons |
|----------|------|------|------|
| **A. pymupdf (fitz)** | `pip install pymupdf` | Fast, good layout preservation, handles most PDFs | Some complex layouts may need tweaking |
| **B. pdfplumber** | `pip install pdfplumber` | Excellent table extraction, precise positioning | Slower than pymupdf |
| **C. OCR fallback** | `pytesseract` + `pdf2image` | Handles scanned PDFs | Much slower, lower accuracy, requires Tesseract install |

**Claude's capability:** Can write and run extraction scripts. Cannot visually verify extraction quality without you reviewing samples.

**Decision needed:** Start with A (pymupdf), fall back to C if any PDFs are scanned images.

**Quality check:** Extract 1-2 pages from each category, review for garbled text, missing content, or encoding issues.

**Output:** `/data/extracted_text/saunders/*.txt`, etc.

---

### Step 2.2: Clean and Normalize Text

**Task:** Remove headers/footers, page numbers, footnote markers, normalize whitespace, handle encoding.

**Script tasks:**
- Remove repeated headers (e.g., "National Consumer Law Center")
- Strip page numbers
- Normalize quotes (`"` → `"`)
- Remove or flag footnotes (decision: include or exclude?)
- Standardize line breaks

**Decision needed:** 
- Include footnotes in analysis? (They may have different authorship patterns)
- Keep section headers? (Useful for segmentation but may skew word frequency)

**Claude's capability:** Can write cleaning scripts. May need your review of edge cases.

**Output:** `/data/cleaned_text/*.txt`

---

## PHASE 3: Feature Extraction

### Step 3.1: Choose Stylometric Features

**Task:** Decide which linguistic features to extract for author profiling.

**Feature categories:**

| Category | Features | Notes |
|----------|----------|-------|
| **Lexical** | Word frequency, vocabulary richness (TTR, hapax), avg word length | Most common baseline |
| **Syntactic** | Sentence length, punctuation frequency, part-of-speech distributions | Requires NLP parsing |
| **Function words** | Frequency of "the", "of", "and", etc. (50-150 words) | Strong authorship signal, hard to consciously manipulate |
| **N-grams** | Character n-grams (3-5), word n-grams (2-3) | Captures phrasal habits |
| **Readability** | Flesch-Kincaid, Gunning Fog, etc. | Coarse but useful |

**Approaches:**

| Approach | Tool | Pros | Cons |
|----------|------|------|------|
| **A. Custom Python** | `nltk`, `spacy`, `textstat` | Full control, transparent | More code to write |
| **B. stylometry package** | `pip install stylometry` | Purpose-built, proven methods | Less flexibility, may be unmaintained |
| **C. JGAAP** | Java GUI/CLI tool | Gold standard in field, many algorithms | Java dependency, steeper learning curve |

**Claude's capability:** Can implement A fully. Can use B if it installs cleanly. Cannot run C (Java GUI) but can help you set it up locally.

**Recommendation:** Start with A (custom Python with nltk/spacy) for transparency and control.

**Future validation:** JGAAP (Java) has a CLI mode and could be installed in Claude Code for gold-standard validation if findings need academic/legal defensibility. Deferred for now—revisit after initial Python results.

**Output:** `/data/features/saunders_features.csv`, `/data/features/wu_features.csv`

---

### Step 3.2: Extract Features

**Task:** Run feature extraction on all documents.

**Script outline:**
```python
# Pseudocode
for doc in corpus:
    features = {
        'avg_sentence_length': calc_sent_len(doc),
        'avg_word_length': calc_word_len(doc),
        'function_word_freq': calc_function_words(doc),
        'punctuation_freq': calc_punct(doc),
        'pos_distribution': calc_pos(doc),  # requires spacy
        'char_ngrams': calc_char_ngrams(doc, n=4),
        'vocabulary_richness': calc_ttr(doc),
    }
    save(features)
```

**Dependencies:**
```bash
pip install nltk spacy textstat pandas numpy
python -m spacy download en_core_web_sm
```

**Claude's capability:** Can write and run this fully in Claude Code.

**Output:** Feature matrices as CSV/parquet files

---

## PHASE 4: Baseline Modeling

### Step 4.1: Build Author Profiles

**Task:** Aggregate features from each author's solo works to create statistical profiles.

**Approaches:**

| Approach | Method | Pros | Cons |
|----------|--------|------|------|
| **A. Statistical profile** | Mean/std of features per author | Simple, interpretable | Ignores feature interactions |
| **B. Document vectors** | TF-IDF or Doc2Vec | Captures semantic similarity | Less interpretable |
| **C. Machine learning** | Train classifier (SVM, Random Forest) on author labels | Can learn complex patterns | Risk of overfitting with small corpus |

**Decision needed:** 
- A is sufficient for initial analysis and most interpretable
- C is more powerful but may overfit with only 16 training docs

**Recommendation:** Start with A, use C as validation.

**Claude's capability:** Can implement all three in Claude Code.

**Output:** `/data/models/saunders_profile.json`, `/data/models/wu_profile.json`

---

### Step 4.2: Validate Baselines

**Task:** Test that baselines actually distinguish the two authors.

**Methods:**
- Leave-one-out cross-validation on solo works
- Calculate inter-author vs intra-author distance
- Visualize with PCA/t-SNE

**Success criteria:** Should correctly attribute held-out solo docs to correct author >80% of the time.

**Claude's capability:** Can run validation and generate visualizations. Interpretation requires your judgment.

---

## PHASE 5: Attribution Analysis

### Step 5.1: Segment Joint Documents

**Task:** Break joint documents into analyzable chunks.

**Approaches:**

| Approach | Unit | Pros | Cons |
|----------|------|------|------|
| **A. By section** | Use document headers (I., II., A., B.) | Natural authorship boundaries | Sections vary wildly in length |
| **B. Fixed window** | 500-1000 word chunks | Consistent sample size | May split mid-thought |
| **C. Paragraph** | Each paragraph as unit | Natural language boundary | Too short for reliable features |

**Recommendation:** A (by section) with B as fallback for very long sections.

**Claude's capability:** Can write segmentation script. May need your input on header patterns.

**Output:** `/data/segments/joint_doc_1_section_1.txt`, etc.

---

### Step 5.2: Attribute Segments

**Task:** Compare each segment's features to author baselines.

**Methods:**

| Method | Description | Output |
|--------|-------------|--------|
| **Burrows' Delta** | Classic stylometry distance metric | Distance score to each author |
| **Cosine similarity** | Compare feature vectors | Similarity score 0-1 |
| **Classifier prediction** | If using ML model | Probability per author |

**Claude's capability:** Can implement all methods. Burrows' Delta is the field standard and most defensible.

**Output:** Attribution scores per segment, confidence levels

---

### Step 5.3: Aggregate and Interpret

**Task:** Compile results into interpretable output.

**Deliverables:**
1. Per-document attribution breakdown (which sections → which author)
2. Confidence levels for each attribution
3. Ambiguous sections flagged for manual review
4. Visualization of attribution across document

**Claude's capability:** Can generate reports and visualizations. Final interpretation requires your judgment—I can identify patterns but you decide if they're meaningful.

---

## PHASE 6: Validation & Interpretation

### Step 6.1: Sanity Checks

**Task:** Verify results make sense.

**Checks:**
- Do topic-specific sections align with known expertise? (credit reporting → Wu, rent-a-bank → Saunders)
- Are introductions/conclusions ambiguous? (Often jointly written)
- Do results hold across different feature sets?

**Claude's capability:** Can run quantitative checks. Qualitative judgment is yours.

---

### Step 6.2: Document Findings

**Task:** Create final report.

**Contents:**
- Methodology summary
- Per-document attribution results
- Confidence assessment
- Limitations and caveats
- Visualizations

**Claude's capability:** Can generate the full report in Claude Code.

---

## Tool Installation Summary

```bash
# Core dependencies
pip install pymupdf pdfplumber nltk spacy textstat pandas numpy scipy scikit-learn matplotlib seaborn

# NLP model
python -m spacy download en_core_web_sm

# Optional: stylometry package
pip install stylometry

# Optional: for visualizations
pip install plotly
```

---

## Decision Checklist

Before starting, decide:

- [ ] **Download method:** wget (A) or Python requests (B)?
- [ ] **PDF extraction:** pymupdf (A) or pdfplumber (B)?
- [ ] **Include footnotes?** Yes / No / Separate analysis
- [ ] **Include section headers?** Yes / No
- [ ] **Baseline method:** Statistical profiles (A) or ML classifier (C)?
- [ ] **Segmentation:** By section (A) or fixed window (B)?
- [ ] **Attribution metric:** Burrows' Delta, cosine similarity, or both?

---

## My Capabilities & Limits (for Claude Code execution)

| Task | Can Do | Notes |
|------|--------|-------|
| Write all scripts | ✅ | |
| Run downloads | ✅ | Via wget/curl/requests |
| Extract PDF text | ✅ | pymupdf, pdfplumber |
| NLP processing | ✅ | spacy, nltk |
| Statistical analysis | ✅ | scipy, numpy, pandas |
| ML modeling | ✅ | scikit-learn |
| Visualizations | ✅ | matplotlib, seaborn, plotly |
| Run JGAAP | ❌ | Java GUI—you'd run locally |
| Visual PDF review | ❌ | Can't "see" PDFs, need your QA |
| Interpret meaning | ⚠️ | Can identify patterns; you judge significance |
| Access paywalled docs | ❌ | Only public URLs |

---

## Estimated Time

| Phase | Estimated Time |
|-------|---------------|
| Phase 1: Acquisition | 15-30 min |
| Phase 2: Extraction | 30-60 min |
| Phase 3: Features | 1-2 hours |
| Phase 4: Baselines | 30-60 min |
| Phase 5: Attribution | 1-2 hours |
| Phase 6: Validation | 1-2 hours |

**Total:** 5-8 hours of execution time (can be spread across sessions)

---

## Next Steps

1. Import this plan to Claude Code
2. Make decisions on the checklist above
3. Start with Phase 1 (document acquisition)
4. I'll checkpoint after each phase for your review

---

## PHASE B: Drupal Database Analysis (Future)

*To be planned after Phase A results*

**Scope:** Run parallel authorship attribution using documents from local Drupal database that Claude Code has access to.

**Key questions to answer before starting:**
- [ ] What documents are available in the Drupal DB?
- [ ] Are there known solo-authored pieces we can use as baselines?
- [ ] Is authorship metadata reliable in the DB?
- [ ] What's the word count / document count available?

**Method:** Will likely mirror Phase A approach for comparability, but may need adjustments based on document types available.

---

## PHASE C: Cross-Validation of Approaches (Future)

*To be planned after Phase A and B complete*

**Goal:** Compare results from NCLC analysis (Phase A) and Drupal analysis (Phase B) to assess:

1. **Method reliability:** Do both approaches produce consistent confidence levels?
2. **Accuracy assumptions:** Did our baseline-building approach work as expected?
3. **Generalizability:** Does the method work across different document types/domains?

**Key comparisons:**
- Attribution confidence levels (A vs B)
- Feature importance (which features drove attribution in each?)
- Error analysis (where did each approach struggle?)

**Success criteria:** 
- Methods should produce similar confidence calibration
- If one corpus had known "ground truth" sections, accuracy should match predictions
- Insights from one corpus should inform improvements to the other

---

*Ready to execute when you are.*
