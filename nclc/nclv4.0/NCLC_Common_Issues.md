# NCLC Extraction Common Issues & Troubleshooting

Solutions to problems you may encounter during extraction.

---

## **TREATISE HYPERLINKING ISSUES**

### **Issue: Can't Find Treatise Slug**

**Problem:** Article references a treatise but you can't find its slug

**Solution:**
1. Check complete slug table in NCLC_Treatise_Reference.md
2. Look for alternate titles (e.g., "Bankruptcy treatise" = Consumer Bankruptcy Law and Practice = bankr)
3. Search for partial title match
4. If still not found, note in extraction notes and mark citation as "[Treatise Name § X.X.X] - slug TBD"

**Common Alternate Names:**
- "Bankruptcy treatise" → Consumer Bankruptcy Law and Practice (bankr)
- "UDAP treatise" → Unfair and Deceptive Acts and Practices (udap)
- "TILA treatise" → Truth in Lending (til)
- "FDCPA treatise" → Fair Debt Collection (fdc)
- "FCRA treatise" → Fair Credit Reporting (fcr)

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

**Very deep sections:**
- § 11.6.2.8.2.2 → `.11.06.02.08.02.02` ✅
- Break it down: 11 → .11, 6 → .06, 2 → .02, 8 → .08, 2 → .02, 2 → .02

**Chapter only:**
- Ch. 4 → `.04` ✅
- Ch. 11 → `.11` ✅

**Rule:** Each level always uses exactly 2 digits. Add leading zero if needed.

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

## **AUTHOR INFORMATION ISSUES**

### **Issue: Minimal Author Bio**

**Problem:** Article has very short author bio

**Solution:**
- Extract everything provided, even if brief
- Note in extraction notes: "Limited author information provided in article"
- Do NOT search externally or add information not in the article
- What's in the article is what you extract

---

### **Issue: Multiple Authors**

**Problem:** Article has 2-3 authors

**Solution:**
- Create separate bio sections for each author
- Label clearly: "Author 1: [Name]", "Author 2: [Name]"
- Extract complete information for each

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

**Don't ask about:**
- Legal concepts (extract as-is)
- Unfamiliar acronyms (extract as-is)
- Minor ambiguities (note in extraction notes)
- Individual citation formatting (use reference guide)

---

## **TROUBLESHOOTING WORKFLOW**

When you encounter any problem:

1. **Check this guide first** - Solution may be documented
2. **Check reference files** - Instructions, treatise guide, template
3. **Check quality checklist** - Is this a common oversight?
4. **Make best judgment** - Use extraction notes to document uncertainty
5. **Ask user if critical** - Only for major issues affecting extraction quality

---

**Common Issues Guide Version:** 3.0  
**Last Updated:** December 2025  
**Purpose:** Troubleshooting for NCLC Vector Database Extraction Project
