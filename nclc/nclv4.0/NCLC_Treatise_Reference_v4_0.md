# NCLC Treatise Reference Guide v4.0

Quick reference for creating hyperlinks to NCLC treatises in the vector database.

---

## **COMPLETE TREATISE LIST WITH SLUGS AND AUTHORS**

| # | Treatise Title | Lowercase Slug | Primary Authors | Practice Area |
|---|----------------|----------------|-----------------|---------------|
| 1 | Access to Utility Service | **aus** | Harak, Bosco | Utilities & Energy |
| 2 | Automobile Fraud | **af** | Van Alst, Rossman | Auto & Consumer Products |
| 3 | Consumer Banking and Payments Law | **cbp** | Saunders | Consumer Credit & Payments |
| 4 | Consumer Bankruptcy Law and Practice | **bankr** | Rao | Bankruptcy & Foreclosure |
| 5 | Consumer Class Actions | **class** | Rossman | Litigation |
| 6 | Consumer Credit Regulation | **ccr** | Saunders, Carter, Wu | Consumer Credit & Payments |
| 7 | Consumer Law Pleadings | **clp** | Rossman | Litigation |
| 8 | Consumer Warranty Law | **cwl** | Van Alst | Auto & Consumer Products |
| 9 | Consumer and Worker Arbitration Provisions | **arb** | Best | Litigation |
| 10 | Collection Actions | **ca** | Carter | Debt Collection |
| 11 | Credit Discrimination | **cd** | Cohen | Fair Lending |
| 12 | Fair Credit Reporting | **fcr** | Wu | Credit Reporting |
| 13 | Fair Debt Collection | **fdc** | Carter, Kuehnhoff | Debt Collection |
| 14 | Federal Deception & Abuse Law | **fdl** | Carter | Consumer Protection |
| 15 | Home Foreclosures | **hf** | Rao, Walsh, Williamson | Bankruptcy & Foreclosure |
| 16 | Mortgage Lending | **ml** | Cohen | Fair Lending |
| 17 | Mortgage Servicing and Loan Modifications | **ms** | Rao, Mancini, Walsh | Mortgage Servicing |
| 18 | Repossessions | **repo** | Van Alst | Auto & Consumer Products |
| 19 | Student Loan Law | **sl** | Kuehnhoff | Student Loans |
| 20 | Truth in Lending | **til** | Pizor | Consumer Credit |
| 21 | Unfair and Deceptive Acts and Practices | **udap** | Carter, Sheldon | Consumer Protection |

### **Additional Resources**
| Title | Lowercase Slug | Purpose |
|-------|----------------|---------|
| Surviving Debt | **sd** | Consumer guide |
| Instant Evidence | **ie** | Litigation tool |
| HUD Housing Programs: Tenants' Rights (Green Book) | **gb** | HUD programs |

---

## **🆕 TREATISES BY AUTHOR**

### **John Rao**
- Consumer Bankruptcy Law and Practice (**bankr**) - Editor
- Mortgage Servicing and Loan Modifications (**ms**) - Co-author
- Home Foreclosures (**hf**) - Co-author

### **Carolyn Carter**
- Unfair and Deceptive Acts and Practices (**udap**) - Co-author
- Consumer Credit Regulation (**ccr**) - Co-author
- Collection Actions (**ca**) - Contributing author
- Fair Debt Collection (**fdc**) - Contributing author
- Federal Deception & Abuse Law (**fdl**) - Author

### **Chi Chi Wu**
- Fair Credit Reporting (**fcr**) - Co-author
- Consumer Credit Regulation (**ccr**) - Contributing author

### **Stuart Rossman**
- Consumer Class Actions (**class**) - Co-author
- Automobile Fraud (**af**) - Co-author
- Consumer Law Pleadings (**clp**) - Editor

### **Lauren Saunders**
- Consumer Credit Regulation (**ccr**) - Contributing editor
- Consumer Banking and Payments Law (**cbp**) - Contributing author

### **John Van Alst**
- Automobile Fraud (**af**) - Contributing author
- Consumer Warranty Law (**cwl**) - Contributing author
- Repossessions (**repo**) - Contributing author

### **Geoff Walsh**
- Home Foreclosures (**hf**) - Contributing author
- Mortgage Servicing and Loan Modifications (**ms**) - Contributing author

### **Sarah Mancini**
- Mortgage Servicing and Loan Modifications (**ms**) - Co-author

### **Alys Cohen**
- Credit Discrimination (**cd**) - Contributing author
- Mortgage Lending (**ml**) - Contributing author

### **Odette Williamson**
- Home Foreclosures (**hf**) - Contributing author

### **Charlie Harak**
- Access to Utility Service (**aus**) - Co-author

### **Jenifer Bosco**
- Access to Utility Service (**aus**) - Contributing author

### **April Kuehnhoff**
- Student Loan Law (**sl**) - Contributing author
- Fair Debt Collection (**fdc**) - Contributing author

### **Michael Best**
- Consumer and Worker Arbitration Provisions (**arb**) - Contributing author

### **Andrew Pizor**
- Truth in Lending (**til**) - Contributing author

### **Jon Sheldon**
- Unfair and Deceptive Acts and Practices (**udap**) - Founder/Original Author (now emeritus)

---

## **HYPERLINKING RULES**

### **URL Structure**
```
https://library.nclc.org/nclc/link/{lowercase-slug}.{formatted-section}
```

### **Section Formatting Algorithm**

1. **Identify treatise** → Look up lowercase slug
2. **Extract section number** → § X.X.X or Ch. X
3. **Format each level with 2 digits and leading zeros**
4. **Handle letter suffixes** → Append directly (NO period before letter)
5. **Construct URL**
6. **Create markdown link**

---

## **SECTION FORMATTING EXAMPLES**

### Standard Sections

| Article Citation | Formatted Section | Complete URL |
|------------------|-------------------|--------------|
| § 3.4.3.4 | .03.04.03.04 | `/nclc/link/ccr.03.04.03.04` |
| § 11.6.2.8.2.2 | .11.06.02.08.02.02 | `/nclc/link/bankr.11.06.02.08.02.02` |
| § 2.2.5 | .02.02.05 | `/nclc/link/til.02.02.05` |
| § 10.10.4 | .10.10.04 | `/nclc/link/ccr.10.10.04` |
| § 5.9.2.6 | .05.09.02.06 | `/nclc/link/ccr.05.09.02.06` |
| Ch. 4 | .04 | `/nclc/link/bankr.04` |
| Ch. 11 | .11 | `/nclc/link/bankr.11` |

### 🆕 Letter Suffix Sections

| Article Citation | Formatted Section | Complete URL |
|------------------|-------------------|--------------|
| § 12.4.4a | .12.04.04a | `/nclc/link/hf.12.04.04a` |
| § 12.12a | .12.12a | `/nclc/link/hf.12.12a` |
| § 5.3.2b | .05.03.02b | `/nclc/link/ccr.05.03.02b` |
| § 3.4.4c | .03.04.04c | `/nclc/link/til.03.04.04c` |

**Rule:** Append letter directly after final formatted number. NO period before letter.

### Deep Sections (5+ Levels)

| Article Citation | Formatted Section |
|------------------|-------------------|
| § 5.13.2.4.2 | .05.13.02.04.02 |
| § 11.6.2.8.2.2 | .11.06.02.08.02.02 |
| § 4.7.5.2.3 | .04.07.05.02.03 |

---

## **COMPLETE EXAMPLES**

### **Example 1: Multi-level Section**
**Input:** "NCLC's Consumer Credit Regulation § 10.10.4.3.2"

**Step-by-step:**
1. Treatise: Consumer Credit Regulation → slug: `ccr`
2. Section: § 10.10.4.3.2
3. Format: `.10.10.04.03.02`
4. URL: `https://library.nclc.org/nclc/link/ccr.10.10.04.03.02`

**Output:**
```markdown
[NCLC's Consumer Credit Regulation § 10.10.4.3.2](https://library.nclc.org/nclc/link/ccr.10.10.04.03.02)
```

### **Example 2: Simple Section**
**Input:** "See NCLC's Truth in Lending § 2.8"

**Step-by-step:**
1. Treatise: Truth in Lending → slug: `til`
2. Section: § 2.8
3. Format: `.02.08`
4. URL: `https://library.nclc.org/nclc/link/til.02.08`

**Output:**
```markdown
[NCLC's Truth in Lending § 2.8](https://library.nclc.org/nclc/link/til.02.08)
```

### **Example 3: Chapter Reference**
**Input:** "Consumer Bankruptcy Law and Practice Ch. 11"

**Step-by-step:**
1. Treatise: Consumer Bankruptcy Law and Practice → slug: `bankr`
2. Chapter: Ch. 11
3. Format: `.11`
4. URL: `https://library.nclc.org/nclc/link/bankr.11`

**Output:**
```markdown
[Consumer Bankruptcy Law and Practice Ch. 11](https://library.nclc.org/nclc/link/bankr.11)
```

### **Example 4: Deep Section**
**Input:** "Consumer Bankruptcy Law and Practice § 11.6.2.8.2.2"

**Step-by-step:**
1. Treatise: Consumer Bankruptcy Law and Practice → slug: `bankr`
2. Section: § 11.6.2.8.2.2
3. Format: `.11.06.02.08.02.02`
4. URL: `https://library.nclc.org/nclc/link/bankr.11.06.02.08.02.02`

**Output:**
```markdown
[Consumer Bankruptcy Law and Practice § 11.6.2.8.2.2](https://library.nclc.org/nclc/link/bankr.11.06.02.08.02.02)
```

### **🆕 Example 5: Letter Suffix Section**
**Input:** "NCLC's Home Foreclosures § 12.4.4a"

**Step-by-step:**
1. Treatise: Home Foreclosures → slug: `hf`
2. Section: § 12.4.4a
3. Format: `.12.04.04a` (letter appends directly, no period)
4. URL: `https://library.nclc.org/nclc/link/hf.12.04.04a`

**Output:**
```markdown
[NCLC's Home Foreclosures § 12.4.4a](https://library.nclc.org/nclc/link/hf.12.04.04a)
```

---

## **COMMON MISTAKES**

❌ **Wrong: Uppercase slug**
```
https://library.nclc.org/nclc/link/CCR.03.04.03.04
```

❌ **Wrong: Missing leading zeros**
```
https://library.nclc.org/nclc/link/ccr.3.4.3.4
```

❌ **Wrong: Inconsistent formatting**
```
https://library.nclc.org/nclc/link/ccr.03.04.3.4
```

❌ **Wrong: Period before letter suffix**
```
https://library.nclc.org/nclc/link/hf.12.04.04.a
```

❌ **Wrong: Plain text (no hyperlink)**
```
NCLC's Consumer Credit Regulation § 3.4.3.4
```

✅ **Correct:**
```markdown
[NCLC's Consumer Credit Regulation § 3.4.3.4](https://library.nclc.org/nclc/link/ccr.03.04.03.04)
```

✅ **Correct (letter suffix):**
```markdown
[NCLC's Home Foreclosures § 12.4.4a](https://library.nclc.org/nclc/link/hf.12.04.04a)
```

---

## **SPECIAL CASES**

### **Appendix References**
**Examples:** "Appx. B", "Appx. D.4", "Appx. A"

**Handling:** Note these references as-is. The linking format for appendices may differ from standard sections. Mark as appendix reference in extraction.

**Example extraction:**
```
Appendix References:
- Appx. B (Official Forms) - not hyperlinked
- Appx. D.4 (Bankruptcy Forms) - not hyperlinked
- Appx. G.5 (Sample Motions) - not hyperlinked
```

### **Chapter-Only References**
**Examples:** "Ch. 4", "Ch. 11"

**Handling:** Use only the chapter number with leading zero if single digit.

**Example:**
- Ch. 4 → `.04`
- Ch. 11 → `.11`

### **🆕 Letter Suffix Sections**
**Examples:** "§ 12.4.4a", "§ 5.3.2b"

**Handling:** Append letter directly after final formatted number. NO period before letter.

**Example:**
- § 12.4.4a → `.12.04.04a` ✅
- § 12.4.4.a → `.12.04.04.a` ❌ (wrong - extra period)
- § 5.3.2b → `.05.03.02b` ✅

### **"See Generally" or Range References**
**Example:** "See generally §§ 3.4.3-3.4.5"

**Handling:** Link each distinct section mentioned:
```markdown
See generally [§ 3.4.3](https://library.nclc.org/nclc/link/ccr.03.04.03), 
[§ 3.4.4](https://library.nclc.org/nclc/link/ccr.03.04.04), 
[§ 3.4.5](https://library.nclc.org/nclc/link/ccr.03.04.05)
```

---

## **QUICK LOOKUP TABLE BY PRACTICE AREA**

### **Debtor Rights**
- **aus** - Access to Utility Service (Harak, Bosco)
- **bankr** - Consumer Bankruptcy Law and Practice (Rao)
- **fdc** - Fair Debt Collection (Carter, Kuehnhoff)
- **repo** - Repossessions (Van Alst)
- **sl** - Student Loan Law (Kuehnhoff)

### **Mortgages & Foreclosures**
- **hf** - Home Foreclosures (Rao, Walsh, Williamson)
- **ml** - Mortgage Lending (Cohen)
- **ms** - Mortgage Servicing and Loan Modifications (Rao, Mancini, Walsh)

### **Credit & Banking**
- **cbp** - Consumer Banking and Payments Law (Saunders)
- **ccr** - Consumer Credit Regulation (Saunders, Carter, Wu)
- **cd** - Credit Discrimination (Cohen)
- **fcr** - Fair Credit Reporting (Wu)
- **til** - Truth in Lending (Pizor)

### **Deception & Warranties**
- **af** - Automobile Fraud (Van Alst, Rossman)
- **cwl** - Consumer Warranty Law (Van Alst)
- **fdl** - Federal Deception & Abuse Law (Carter)
- **udap** - Unfair and Deceptive Acts and Practices (Carter, Sheldon)

### **Consumer Litigation**
- **ca** - Collection Actions (Carter)
- **arb** - Consumer and Worker Arbitration Provisions (Best)
- **class** - Consumer Class Actions (Rossman)
- **clp** - Consumer Law Pleadings (Rossman)

---

## **🆕 TREATISE ALTERNATE NAMES**

| Alternate Name Used in Article | Full Treatise Title | Slug |
|--------------------------------|---------------------|------|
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
| "Arbitration treatise" | Consumer and Worker Arbitration Provisions | arb |
| "Class Actions" | Consumer Class Actions | class |

---

## **VERIFICATION CHECKLIST**

Before finalizing any extraction with treatise references:

- [ ] Every § citation has been converted to a hyperlink
- [ ] All slugs are lowercase
- [ ] All chapter numbers use two-digit format with leading zeros
- [ ] 🆕 Letter suffixes append directly (no period before letter)
- [ ] Slug matches treatise title correctly
- [ ] Original citation text is preserved in link text
- [ ] Links use markdown format: `[text](url)`
- [ ] URL structure is: `https://library.nclc.org/nclc/link/{slug}.{section}`
- [ ] 🆕 Treatise matches author's typical expertise (verification check)

---

**Quick Reference Version:** v4.0  
**Last Updated:** January 2026  
**Changes from v3.0:** Added author information for each treatise; Added treatises by author section; Added letter suffix formatting rules with examples; Added treatise alternate names table; Enhanced practice area lookup with author attribution
