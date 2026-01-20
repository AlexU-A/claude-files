# NCLC Extraction Quick Reference v4.0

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

| Treatise | Slug | Key Authors |
|----------|------|-------------|
| Access to Utility Service | **aus** | Harak, Bosco |
| Automobile Fraud | **af** | Van Alst, Rossman |
| Consumer Banking/Payments | **cbp** | Saunders |
| Consumer Bankruptcy | **bankr** | Rao |
| Consumer Class Actions | **class** | Rossman |
| Consumer Credit Regulation | **ccr** | Saunders, Carter, Wu |
| Consumer Law Pleadings | **clp** | Rossman |
| Consumer Warranty Law | **cwl** | Van Alst |
| Arbitration Provisions | **arb** | Best |
| Collection Actions | **ca** | Carter |
| Credit Discrimination | **cd** | Cohen |
| Fair Credit Reporting | **fcr** | Wu |
| Fair Debt Collection | **fdc** | Carter, Kuehnhoff |
| Federal Deception/Abuse | **fdl** | Carter |
| Home Foreclosures | **hf** | Rao, Walsh, Williamson |
| Mortgage Lending | **ml** | Cohen |
| Mortgage Servicing | **ms** | Rao, Mancini, Walsh |
| Repossessions | **repo** | Van Alst |
| Student Loan Law | **sl** | Kuehnhoff |
| Truth in Lending | **til** | Pizor |
| UDAP | **udap** | Carter, Sheldon |

**Additional:** sd (Surviving Debt), ie (Instant Evidence), gb (Green Book)

---

## **SECTION FORMATTING**

**Rule:** Two digits per level with leading zeros

| Citation | Formatted |
|----------|-----------|
| § 3.4.3.4 | .03.04.03.04 |
| § 11.6.2.8.2.2 | .11.06.02.08.02.02 |
| § 10.10.4 | .10.10.04 |
| § 12.4.4a | .12.04.04a |
| § 5.3.2b | .05.03.02b |
| Ch. 11 | .11 |

**Common Mistakes:**
- ❌ `CCR` (must be lowercase: `ccr`)
- ❌ `.3.4` (must be: `.03.04`)
- ❌ `.12.04.04.a` (letter suffix: `.12.04.04a` - NO period before letter)
- ❌ Plain text without hyperlink

---

## **🆕 AUTHOR QUICK REFERENCE**

### By Practice Area

| Area | Key Authors | Primary Treatises |
|------|-------------|-------------------|
| **Bankruptcy/Foreclosure** | Rao, Walsh, Mancini | bankr, hf, ms |
| **Credit Reporting** | Wu | fcr, ccr |
| **UDAP/Debt Collection** | Carter, Sheldon | udap, fdc, ca |
| **Auto Fraud** | Van Alst, Rossman | af, repo, cwl |
| **Utilities** | Harak, Bosco | aus |
| **Student Loans** | Kuehnhoff | sl, fdc |
| **Fair Lending** | Cohen, Williamson | cd, ml, hf |
| **Arbitration** | Best | arb |
| **Payday/Fintech** | Saunders | ccr, cbp |
| **TILA** | Pizor | til |

### Common Author Pairs

| Authors | Expect Topics |
|---------|---------------|
| Rao + Walsh | Bankruptcy/foreclosure intersection |
| Rao + Mancini | Mortgage servicing, Reg X |
| Carter + Sheldon | UDAP statutory analysis |
| Van Alst + Rossman | Auto fraud class actions |
| Walsh + Williamson | Heirs property, tax foreclosure |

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
11. **Search Tags** (25-30 optimized keywords, include author name)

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
- 🆕 Litigation Strategy Framework
- 🆕 Standards of Review Matrix

---

## **QUALITY CHECKS**

Before finalizing:
- [ ] Every § citation is a working hyperlink
- [ ] All slugs are lowercase
- [ ] All sections use two-digit format with leading zeros
- [ ] Letter suffixes formatted correctly (no period before letter)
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

**🆕 Example 4 (Letter Suffix):**
- Input: "Home Foreclosures § 12.4.4a"
- Output: `[Home Foreclosures § 12.4.4a](https://library.nclc.org/nclc/link/hf.12.04.04a)`

---

## **COMMON BLOG POST TERMS**

- **Consumer** = plaintiff/client
- **Creditor/Lender/Servicer** = defendant
- **UDAP** = Unfair & Deceptive Acts & Practices
- **TILA** = Truth in Lending Act
- **MLA** = Military Lending Act
- **FDCPA** = Fair Debt Collection Practices Act
- **FCRA** = Fair Credit Reporting Act
- **RESPA** = Real Estate Settlement Procedures Act
- **Reg X** = Regulation X (mortgage servicing)
- **Reg Z** = Regulation Z (TILA implementation)

---

## **🆕 AUTHOR-SPECIFIC TERMS**

| Author | Watch for These Terms |
|--------|----------------------|
| **Rao** | automatic stay, cure and maintain, Rule 3002.1, tax lien sale |
| **Wu** | credit bureau, furnisher, FCRA dispute, identity theft |
| **Carter** | UDAP, unfair practice, deceptive act, debt collector |
| **Van Alst** | dealer fraud, yo-yo sale, GAP product, title washing |
| **Saunders** | payday loan, rent-a-bank, fintech, true lender |
| **Cohen** | ECOA, fair lending, appraisal bias, special purpose credit |
| **Harak** | utility shutoff, LIHEAP, ratepayer, PUC |
| **Walsh** | successor in interest, zombie mortgage, servicing transfer |
| **Kuehnhoff** | IDR, PSLF, borrower defense, servicer misconduct |

---

## **WHEN STUCK**

- **Can't access URL?** → Ask user to paste content
- **Ambiguous term?** → Extract as-is, note in extraction notes
- **Conflicting info?** → Extract both versions with context
- **Missing info?** → Note what's missing, don't guess
- **Uncertain about slug?** → Check treatise reference table
- **🆕 Author not recognized?** → Extract full bio, note as "new author"

---

## **REMEMBER**

1. **Accuracy is paramount** - attorneys rely on this for litigation
2. **Completeness matters** - missing citations = missed authority
3. **Hyperlinks are required** - every treatise reference, no exceptions
4. **Think like a litigator** - how will they use this in court?
5. **Quality over speed** - take time to get it right
6. **🆕 Author expertise matters** - use profiles to anticipate content focus

---

**Quick Reference v4.0** | January 2026 | NCLC Vector Database Project
