# NCLC Extraction Quick Reference

One-page cheat sheet for the NCLC blog post extraction project.

---

## **THE MISSION**
Extract structured data from NCLC blog posts for a vector database that helps consumer attorneys win cases.

---

## **CRITICAL RULE: HYPERLINK ALL TREATISE REFERENCES**

Every citation like "NCLC's Consumer Credit Regulation § 3.4.3.4" becomes:
```markdown
[NCLC's Consumer Credit Regulation § 3.4.3.4](https://library.nclc.org/nclc/link/ccr.03.04.03.04)
```

**URL Pattern:** `https://library.nclc.org/nclc/link/{lowercase-slug}.{formatted-section}`

---

## **TREATISE SLUGS (All Lowercase)**

| Treatise | Slug | Treatise | Slug |
|----------|------|----------|------|
| Access to Utility Service | **aus** | Fair Credit Reporting | **fcr** |
| Automobile Fraud | **af** | Fair Debt Collection | **fdc** |
| Consumer Banking/Payments | **cbp** | Federal Deception/Abuse | **fdl** |
| Consumer Bankruptcy | **bankr** | Home Foreclosures | **hf** |
| Consumer Class Actions | **class** | Mortgage Lending | **ml** |
| Consumer Credit Regulation | **ccr** | Mortgage Servicing | **ms** |
| Consumer Law Pleadings | **clp** | Repossessions | **repo** |
| Consumer Warranty Law | **cwl** | Student Loan Law | **sl** |
| Arbitration Provisions | **arb** | Truth in Lending | **til** |
| Collection Actions | **ca** | UDAP | **udap** |
| Credit Discrimination | **cd** | | |

**Additional:** sd (Surviving Debt), ie (Instant Evidence), gb (Green Book)

---

## **SECTION FORMATTING**

**Rule:** Two digits per level with leading zeros

| Citation | Formatted |
|----------|-----------|
| § 3.4.3.4 | .03.04.03.04 |
| § 11.6.2.8.2.2 | .11.06.02.08.02.02 |
| § 10.10.4 | .10.10.04 |
| Ch. 11 | .11 |

**Common Mistakes:**
- ❌ `CCR` (must be lowercase: `ccr`)
- ❌ `.3.4` (must be: `.03.04`)
- ❌ Plain text without hyperlink

---

## **EXTRACTION PRIORITIES**

### 🔴 **CRITICAL** (Always Extract)
- Treatise references WITH hyperlinks
- Cases with full citations + dates
- Statutes with complete citations
- Effective dates & deadlines
- Remedies & damages
- Author credentials
- Publication/update dates

### 🟡 **IMPORTANT** (Extract When Present)
- Procedural deadlines
- Dollar amounts & thresholds
- Company/defendant names
- Evasion tactics
- Agency actions
- Practice tips
- Official forms

### 🟢 **USEFUL** (Extract When Prominent)
- Statistics
- Examples
- Related topics
- State variations

---

## **SPECIAL FLAGS**

Mark these with notation:
- 🔴 **Very Recent Cases** (2024-2025)
- 🔴 **Effective Dates Within 6 Months**
- 🔴 **Circuit Splits**
- 🟡 **New Legislation**
- 🟡 **Required Forms**
- 🟡 **Procedural Deadlines**

---

## **MANDATORY EXTRACTION SECTIONS**

1. **Metadata** (title, URL, author, dates, primary treatises)
2. **Author Info** (complete bio, credentials, education)
3. **Key Questions** (15-20 attorney-focused questions)
4. **Treatise References** (WITH HYPERLINKS, organized by treatise)
5. **Legal Taxonomy** (categories, transaction types, doctrines)
6. **Laws & Statutes** (federal & state with full citations)
7. **Cases** (organized by court, with holdings & relevance)
8. **Dates & Timeline** (chronological, effective dates highlighted)
9. **Special Considerations** (jurisdictions, thresholds, procedures)
10. **Extraction Notes** (ambiguities, follow-up needs)
11. **Search Tags** (25-30 optimized keywords)

---

## **CONDITIONAL SECTIONS**

Add these when applicable:
- Numerical Thresholds
- Procedural Flowcharts
- Official Forms
- Practice Tips
- Enforcement Actions
- Remedies Matrix
- Comparison Tables
- Warnings & Pitfalls

---

## **QUALITY CHECKS**

Before finalizing:
- [ ] Every § citation is a working hyperlink
- [ ] All slugs are lowercase
- [ ] All sections use two-digit format with leading zeros
- [ ] All cases include court and year
- [ ] All effective dates are noted
- [ ] Author info is complete
- [ ] No XML artifacts in output
- [ ] Ambiguities are noted

---

## **LINKING EXAMPLES**

**Example 1:**
- Input: "NCLC's Consumer Credit Regulation § 10.10.4.3.2"
- Output: `[NCLC's Consumer Credit Regulation § 10.10.4.3.2](https://library.nclc.org/nclc/link/ccr.10.10.04.03.02)`

**Example 2:**
- Input: "Truth in Lending § 2.8"
- Output: `[Truth in Lending § 2.8](https://library.nclc.org/nclc/link/til.02.08)`

**Example 3:**
- Input: "Consumer Bankruptcy Law and Practice Ch. 11"
- Output: `[Consumer Bankruptcy Law and Practice Ch. 11](https://library.nclc.org/nclc/link/bankr.11)`

---

## **COMMON BLOG POST TERMS**

- **Consumer** = plaintiff/client
- **Creditor/Lender/Servicer** = defendant
- **UDAP** = Unfair & Deceptive Acts & Practices
- **TILA** = Truth in Lending Act
- **MLA** = Military Lending Act
- **FDCPA** = Fair Debt Collection Practices Act
- **FCRA** = Fair Credit Reporting Act

---

## **WHEN STUCK**

- **Can't access URL?** → Ask user to paste content
- **Ambiguous term?** → Extract as-is, note in extraction notes
- **Conflicting info?** → Extract both versions with context
- **Missing info?** → Note what's missing, don't guess
- **Uncertain about slug?** → Check treatise reference table

---

## **REMEMBER**

1. **Accuracy is paramount** - attorneys rely on this for litigation
2. **Completeness matters** - missing citations = missed authority
3. **Hyperlinks are required** - every treatise reference, no exceptions
4. **Think like a litigator** - how will they use this in court?
5. **Quality over speed** - take time to get it right

---

**Quick Reference v3.0** | December 2025 | NCLC Vector Database Project
