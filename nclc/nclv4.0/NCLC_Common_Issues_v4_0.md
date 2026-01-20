# NCLC Extraction Common Issues & Troubleshooting v4.0

Solutions to problems you may encounter during extraction.

---

## **TREATISE HYPERLINKING ISSUES**

### **Issue: Can't Find Treatise Slug**

**Problem:** Article references a treatise but you can't find its slug

**Solution:**
1. Check complete slug table in NCLC_Treatise_Reference.md
2. Look for alternate titles (see table below)
3. Search for partial title match
4. If still not found, note in extraction notes and mark citation as "[Treatise Name § X.X.X] - slug TBD"

**Common Alternate Names:**
| Alternate Name | Full Title | Slug |
|----------------|-----------|------|
| "Bankruptcy treatise" | Consumer Bankruptcy Law and Practice | bankr |
| "UDAP treatise" | Unfair and Deceptive Acts and Practices | udap |
| "TILA treatise" | Truth in Lending | til |
| "FDCPA treatise" | Fair Debt Collection | fdc |
| "FCRA treatise" | Fair Credit Reporting | fcr |
| "Foreclosure treatise" | Home Foreclosures | hf |
| "Mortgage Servicing" | Mortgage Servicing and Loan Modifications | ms |
| "CCR" | Consumer Credit Regulation | ccr |
| "Auto Fraud" | Automobile Fraud | af |
| "Utility treatise" | Access to Utility Service | aus |

---

### **Issue: Section Number Formatting Confusion**

**Problem:** Unclear how to format complex section numbers

**Examples & Solutions:**

**Single digit sections:**
- § 2.8 → `.02.08` ✅
- NOT `.2.8` ❌

**Double digit sections:**
- § 10.10.4 → `.10.10.04` ✅
- NOT `.10.10.4` ❌

**Very deep sections (5+ levels):**
- § 11.6.2.8.2.2 → `.11.06.02.08.02.02` ✅
- Break it down: 11 → .11, 6 → .06, 2 → .02, 8 → .08, 2 → .02, 2 → .02

**Chapter only:**
- Ch. 4 → `.04` ✅
- Ch. 11 → `.11` ✅

**Rule:** Each level always uses exactly 2 digits. Add leading zero if needed.

---

### **🆕 Issue: Letter Suffix Sections**

**Problem:** Don't know how to format sections with letter suffixes like "§ 12.4.4a"

**Solution:** Append the letter directly after the final formatted number. NO period before the letter.

**Examples:**
| Citation | Correct | Wrong |
|----------|---------|-------|
| § 12.4.4a | `.12.04.04a` ✅ | `.12.04.04.a` ❌ |
| § 12.12a | `.12.12a` ✅ | `.12.12.a` ❌ |
| § 5.3.2b | `.05.03.02b` ✅ | `.05.03.02.b` ❌ |
| § 3.4.4c | `.03.04.04c` ✅ | `.03.04.04.c` ❌ |

**Key Rule:** Letter suffixes are part of the final subsection number, not a separate level.

**Common Treatises Using Letter Suffixes:**
- Home Foreclosures (hf) - frequently uses letter suffixes in Chapter 12
- Consumer Bankruptcy Law and Practice (bankr) - some letter suffix sections
- Consumer Credit Regulation (ccr) - occasional letter suffixes

---

### **Issue: Uppercase Slug in URL**

**Problem:** Created link with `CCR` instead of `ccr`

**Wrong:**
```
https://library.nclc.org/nclc/link/CCR.03.04.03.04
```

**Correct:**
```
https://library.nclc.org/nclc/link/ccr.03.04.03.04
```

**Prevention:** Always use lowercase. Double-check before finalizing.

---

### **Issue: Appendix References**

**Problem:** Don't know how to link appendix references like "Appx. B" or "Appx. D.4"

**Solution:** 
- Note appendix references as-is in the extraction
- Do NOT attempt to create hyperlinks for appendices
- Format as: "Appx. B - [brief description of what appendix contains]"
- Mark in extraction notes: "Appendix linking format not confirmed"

**Example:**
```
Appendix References:
- Appx. B (Official Forms) - not hyperlinked
- Appx. D.4 (Sample Complaints) - not hyperlinked
- Appx. G.5 (Sample Motions) - not hyperlinked
```

---

### **Issue: "See Generally" with Multiple Sections**

**Problem:** Article says "See generally §§ 3.4.3-3.4.5" - how to handle?

**Solution:** Link each section individually:
```markdown
See generally [§ 3.4.3](https://library.nclc.org/nclc/link/ccr.03.04.03), 
[§ 3.4.4](https://library.nclc.org/nclc/link/ccr.03.04.04), 
[§ 3.4.5](https://library.nclc.org/nclc/link/ccr.03.04.05)
```

**Why:** Bulk citations indicate important topic coverage. Each section should be individually searchable.

---

## **🆕 AUTHOR-RELATED ISSUES**

### **Issue: Author Not in Known Profiles**

**Problem:** Article is by an author not in the NCLC author profiles list

**Solution:**
- Extract complete author bio from article
- Note in extraction notes: "New author - profile not in database"
- Extract all available information: title, practice areas, education, prior experience
- Flag for profile creation: "Recommend adding [Name] to author profiles"

---

### **Issue: Multiple Authors with Different Expertise**

**Problem:** Article has co-authors from different practice areas (e.g., Rao + Walsh)

**Solution:**
- Create separate bio sections for each author
- Note the collaboration pattern in extraction notes
- Anticipate content at intersection of their expertise
- Example: "Rao + Walsh article - expect bankruptcy/foreclosure intersection content"

**Common Author Pairs and Expected Topics:**

| Authors | Expected Topics | Primary Treatises |
|---------|-----------------|-------------------|
| Rao + Walsh | Bankruptcy-foreclosure intersection | bankr, hf, ms |
| Rao + Mancini | Mortgage servicing rules | ms, bankr |
| Carter + Sheldon | UDAP statutory analysis | udap, fdc |
| Van Alst + Rossman | Auto fraud class actions | af, class |
| Wu + Saunders | Credit reporting policy | fcr, ccr |
| Cohen + Williamson | Fair housing, racial equity | cd, hf, ml |
| Harak + Bosco | Utility/telecom access | aus |
| Walsh + Williamson | Heirs property issues | hf |

---

### **Issue: Author Bio Doesn't Match Known Profile**

**Problem:** Article bio differs from known NCLC profile (different title, new affiliations)

**Solution:**
- Extract bio as written in article
- Note discrepancy in extraction notes
- Both may be correct (profiles evolve)
- Example: "Bio shows 'Senior Attorney' but profile has 'Staff Attorney' - may reflect promotion"

---

### **Issue: Minimal Author Bio**

**Problem:** Article has very short author bio

**Solution:**
- Extract everything provided, even if brief
- Note in extraction notes: "Limited author information provided in article"
- If author is in known profiles, note: "See full profile for [Author Name]"
- Do NOT copy information from profiles into extraction - only extract what's in the article

---

### **Issue: Multiple Authors**

**Problem:** Article has 2-3 authors

**Solution:**
- Create separate bio sections for each author
- Label clearly: "Author 1: [Name]", "Author 2: [Name]"
- Extract complete information for each
- Note if this is a known collaboration pattern

---

## **CASE CITATION ISSUES**

### **Issue: Incomplete Case Citation**

**Problem:** Article mentions case but doesn't provide full citation

**Example:** "As the Eleventh Circuit held in Jones..."

**Solution:**
- Extract what's available: "Jones (11th Cir.) - full citation not provided in article"
- Note in extraction notes: "Jones case (11th Cir.) - requires full citation lookup"
- Do NOT guess or make up citation information

---

### **Issue: Unpublished Opinions**

**Problem:** Case citation includes "unpublished" or "memo"

**Example:** "Smith v. Bank, No. 24-1234 (D. Mass. May 15, 2024) (unpublished)"

**Solution:**
- Extract completely as provided
- Note unpublished status: "**Status:** Unpublished opinion"
- Flag if significant: Some circuits give unpublished opinions less weight

---

### **Issue: Multiple Courts with Same Name**

**Problem:** Article says "District Court" but doesn't specify which one

**Solution:**
- Look for context clues (state mentioned, parties' locations)
- If unclear, note: "District Court - specific district not specified in article"
- Don't guess

---

### **Issue: Case Date vs. Citation Year**

**Problem:** Case decided in 2024 but citation shows 2025 reporter year

**Solution:**
- Use decision date for chronological timeline
- Use citation year in formal citation
- Note both: "**Decided:** June 2024, **Citation:** [cite] (reporter year 2025)"

---

## **STATUTE & REGULATION ISSUES**

### **Issue: Incomplete CFR Citation**

**Problem:** Article mentions "Regulation Z" without full CFR citation

**Solution:**
- Extract as provided: "Regulation Z (12 C.F.R. Part 1026)"
- If specific section mentioned but not cited, note: "Regulation Z § [description] - specific CFR cite not provided"

---

### **Issue: State Statute Variations**

**Problem:** Article discusses multiple states' versions of same law

**Solution:**
- Create separate entries for each state
- Organize by state
- Note similarities and differences
- Example:
  ```
  **Colorado:** Colo. Rev. Stat. § 5-3-509 - [description]
  **Ohio:** Ohio Rev. Code § 1343.03 - [description]
  **Note:** Both provide similar protections but differ in rate caps
  ```

---

### **Issue: "Proposed" vs. "Final" Rules**

**Problem:** Unclear if rule is proposed or final

**Solution:**
- Look for clear language in article
- Note status explicitly: "**Status:** Proposed rule, comment period closes [date]"
- Flag in extraction notes if status is ambiguous
- This is critical for attorneys who need to know what's currently enforceable

---

## **CONTENT EXTRACTION ISSUES**

### **Issue: Table of Contents Missing**

**Problem:** Article doesn't have clear table of contents

**Solution:**
- Generate key questions from headings
- Extract questions from substantive analysis
- Look at what the article actually answers
- Frame from attorney perspective: "How do I...?", "What are...?"

---

### **Issue: Very Technical Legal Content**

**Problem:** Article discusses complex legal concepts you're uncertain about

**Solution:**
- Extract completely as written
- Do NOT simplify or paraphrase
- Do NOT explain legal concepts in your own words
- If truly ambiguous, note: "Legal concept [term] - extraction as written, may require attorney review"
- Remember: NCLC attorneys understand the context

---

### **Issue: Conflicting Information in Article**

**Problem:** Article seems to contradict itself

**Examples:**
- Different dates mentioned for same event
- Conflicting descriptions of same rule

**Solution:**
- Extract both versions
- Note the conflict clearly
- Example: "Article states effective date as both June 1 and July 1, 2025 - requires clarification"
- Let attorneys sort it out - don't choose one

---

### **Issue: Lots of Acronyms**

**Problem:** Article uses unfamiliar acronyms

**Solution:**
- Extract acronyms as written
- If defined in article, note definition
- Do NOT look up undefined acronyms externally
- Include in search tags even if you're unsure of meaning
- NCLC attorneys will understand industry terminology

**🆕 Common NCLC Acronyms by Practice Area:**

| Area | Common Acronyms |
|------|-----------------|
| **Bankruptcy** | BRP (Bankruptcy Rules of Procedure), CMI (Current Monthly Income), POC (Proof of Claim) |
| **Mortgage** | RESPA, Reg X, TRID, QWR, NOE |
| **Credit** | FCRA, TILA, Reg Z, APR, MAPR |
| **Debt Collection** | FDCPA, CFPB, PCM (Pay-to-Delete), RoR (Right of Rescission) |
| **Utilities** | PUC, LIHEAP, ACP, EBB |
| **Student Loans** | IDR, PSLF, TPD, BWR |

---

## **FORMATTING & TECHNICAL ISSUES**

### **Issue: HTML Artifacts in Extracted Text**

**Problem:** Seeing `&nbsp;`, `<br>`, `&amp;` in content

**Solution:**
- Clean before extraction:
  - `&nbsp;` → space
  - `&amp;` → &
  - `&lt;` → <
  - `&gt;` → >
  - `<br>` → remove or convert to line break
- Use clean markdown formatting in output

---

### **Issue: Special Characters in Citations**

**Problem:** Section symbol (§) displays incorrectly

**Solution:**
- Use plain text § symbol
- In markdown links, § works fine: `[§ 3.4.3.4](url)`
- Don't substitute "Section" for §

---

### **Issue: Very Long Article**

**Problem:** Article is 20+ pages with dozens of cases and statutes

**Solution:**
- Take breaks to maintain accuracy
- Extract systematically section by section
- Use quality checklist at intervals (every 5 sections)
- Better to take time than make errors
- Consider breaking extraction into multiple sessions if needed

---

### **Issue: Can't Access Article URL**

**Problem:** URL doesn't load or requires login

**Solution:**
- Ask user to paste article HTML directly
- If partial access, extract what's available and note: "Full article text not accessible"
- Don't proceed with incomplete article

---

## **ORGANIZATIONAL ISSUES**

### **Issue: Uncertain Which Conditional Sections to Include**

**Problem:** Don't know if article warrants "Remedies Matrix" or "Practice Tips" section

**Solution:**
- Ask: Is this information prominent and substantial in the article?
- If yes → Create section
- If it's just mentioned briefly → Include in main extraction notes
- When in doubt, include it - over-inclusion is better than missing important content

**🆕 Author-based guidance:**
- **Rao articles**: Often warrant Procedural Flowcharts (bankruptcy procedures)
- **Carter articles**: Often warrant Remedies Matrix (UDAP damages)
- **Van Alst articles**: Often warrant Warnings & Pitfalls (dealer tactics)
- **Wu articles**: Often warrant Comparison Tables (credit reporting timelines)

---

### **Issue: Cases Organized by Topic vs. Court**

**Problem:** Article groups cases by legal issue, not by court level

**Solution:**
- Re-organize by court level in your extraction:
  - U.S. Supreme Court
  - U.S. Courts of Appeals (by circuit)
  - U.S. District Courts (by district)
  - State Courts (by state)
- This makes database searches easier
- You can note topical groupings in relevance descriptions

---

### **Issue: Dates Scattered Throughout Article**

**Problem:** Dates appear randomly, not chronologically

**Solution:**
- Extract dates as you encounter them
- Reorganize chronologically in "Dates & Timeline" section
- This makes temporal filtering easier for database users

---

## **SCOPE & JUDGMENT ISSUES**

### **Issue: Uncertain If Something Is "Important" Enough to Extract**

**Problem:** Don't know if a detail matters

**Solution:**
- Ask: Would an attorney preparing for court want this?
- When in doubt, extract it
- Over-inclusion is safer than missing critical details
- Attorneys can ignore irrelevant data, but can't find what wasn't extracted

---

### **Issue: Article References Previous Article**

**Problem:** Article says "As discussed in our previous post about [topic]..."

**Solution:**
- Note the reference: "Article references previous NCLC post on [topic]"
- Do NOT try to extract content from the other article
- Focus on the current article's content
- The reference itself is useful for database cross-linking

---

### **Issue: Article is Update to Earlier Article**

**Problem:** Article explicitly updates previous content

**Solution:**
- Note relationship: "This article updates previous article from [date] on [topic]"
- Extract the new/updated information completely
- Note what changed if explained: "Updates effective date from January to March 2025"

---

## **QUALITY ISSUES**

### **Issue: Realized Error After Completing Section**

**Problem:** Found mistake in earlier part of extraction

**Solution:**
- Fix immediately, don't defer
- Re-check entire section for similar errors
- Errors often cluster
- Run relevant portion of quality checklist again

---

### **Issue: Running Out of Time**

**Problem:** Need to finish quickly but accuracy matters

**Solution:**
- Stop and communicate with user about timeline
- Better to deliver quality work later than rushed work with errors
- Attorneys rely on this for litigation - errors have consequences
- If must rush, note in extraction notes which sections need review

---

## **WHEN TO ASK FOR HELP**

Contact the user if:

1. **Article is inaccessible** - Can't access URL or content
2. **Fundamental ambiguity** - Core article claim is unclear or contradictory
3. **Technical formatting issue** - Can't resolve markdown or formatting problem
4. **Scope question** - Unsure if article fits project scope
5. **Template inadequacy** - Article content doesn't fit any template sections
6. **🆕 Author identification** - Can't identify author or author's expertise area

**Don't ask about:**
- Legal concepts (extract as-is)
- Unfamiliar acronyms (extract as-is)
- Minor ambiguities (note in extraction notes)
- Individual citation formatting (use reference guide)
- Author biography details (extract what's provided)

---

## **TROUBLESHOOTING WORKFLOW**

When you encounter any problem:

1. **Check this guide first** - Solution may be documented
2. **Check reference files** - Instructions, treatise guide, template
3. **Check quality checklist** - Is this a common oversight?
4. **🆕 Check author profile** - Does author's expertise inform the issue?
5. **Make best judgment** - Use extraction notes to document uncertainty
6. **Ask user if critical** - Only for major issues affecting extraction quality

---

**Common Issues Guide Version:** 4.0  
**Last Updated:** January 2026  
**Purpose:** Troubleshooting for NCLC Vector Database Extraction Project
**Changes from v3.0:** Added letter suffix formatting guidance; Added author-related issues section; Added author collaboration patterns; Added author-specific conditional section guidance; Added common acronyms by practice area
