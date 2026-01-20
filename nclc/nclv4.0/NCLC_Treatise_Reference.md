# NCLC Treatise Reference Guide

Quick reference for creating hyperlinks to NCLC treatises in the vector database.

---

## **COMPLETE TREATISE LIST WITH SLUGS**

| # | Treatise Title | Lowercase Slug | Subscription Page |
|---|----------------|----------------|-------------------|
| 1 | Access to Utility Service | **aus** | /AUS/subscribe |
| 2 | Automobile Fraud | **af** | /AF/subscribe |
| 3 | Consumer Banking and Payments Law | **cbp** | /CBP/subscribe |
| 4 | Consumer Bankruptcy Law and Practice | **bankr** | /Bankr/subscribe |
| 5 | Consumer Class Actions | **class** | /Class/subscribe |
| 6 | Consumer Credit Regulation | **ccr** | /CCR/subscribe |
| 7 | Consumer Law Pleadings | **clp** | /CLP/subscribe |
| 8 | Consumer Warranty Law | **cwl** | /CWL/subscribe |
| 9 | Consumer and Worker Arbitration Provisions | **arb** | /ARB/subscribe |
| 10 | Collection Actions | **ca** | /CA/subscribe |
| 11 | Credit Discrimination | **cd** | /CD/subscribe |
| 12 | Fair Credit Reporting | **fcr** | /FCR/subscribe |
| 13 | Fair Debt Collection | **fdc** | /FDC/subscribe |
| 14 | Federal Deception & Abuse Law | **fdl** | /FDL/subscribe |
| 15 | Home Foreclosures | **hf** | /HF/subscribe |
| 16 | Mortgage Lending | **ml** | /ML/subscribe |
| 17 | Mortgage Servicing and Loan Modifications | **ms** | /MS/subscribe |
| 18 | Repossessions | **repo** | /Repo/subscribe |
| 19 | Student Loan Law | **sl** | /SL/subscribe |
| 20 | Truth in Lending | **til** | /TIL/subscribe |
| 21 | Unfair and Deceptive Acts and Practices | **udap** | /UDAP/subscribe |

### **Additional Resources**
| Title | Lowercase Slug | Page |
|-------|----------------|------|
| Surviving Debt | **sd** | /SD/subscribe |
| Instant Evidence | **ie** | /IE/subscribe |
| HUD Housing Programs: Tenants' Rights (Green Book) | **gb** | /GB/subscribe |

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
4. **Construct URL**
5. **Create markdown link**

---

## **SECTION FORMATTING EXAMPLES**

| Article Citation | Formatted Section | Complete URL |
|------------------|-------------------|--------------|
| § 3.4.3.4 | .03.04.03.04 | `/nclc/link/ccr.03.04.03.04` |
| § 11.6.2.8.2.2 | .11.06.02.08.02.02 | `/nclc/link/bankr.11.06.02.08.02.02` |
| § 2.2.5 | .02.02.05 | `/nclc/link/til.02.02.05` |
| § 10.10.4 | .10.10.04 | `/nclc/link/ccr.10.10.04` |
| § 5.9.2.6 | .05.09.02.06 | `/nclc/link/ccr.05.09.02.06` |
| Ch. 4 | .04 | `/nclc/link/bankr.04` |
| Ch. 11 | .11 | `/nclc/link/bankr.11` |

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

❌ **Wrong: Plain text (no hyperlink)**
```
NCLC's Consumer Credit Regulation § 3.4.3.4
```

✅ **Correct:**
```markdown
[NCLC's Consumer Credit Regulation § 3.4.3.4](https://library.nclc.org/nclc/link/ccr.03.04.03.04)
```

---

## **SPECIAL CASES**

### **Appendix References**
**Examples:** "Appx. B", "Appx. D.4", "Appx. A"

**Handling:** Note these references as-is. The linking format for appendices may differ from standard sections. Mark as appendix reference in extraction.

**Example extraction:**
```
Appendix References:
- Appx. B (Official Forms)
- Appx. D.4 (Bankruptcy Forms)
```

### **Chapter-Only References**
**Examples:** "Ch. 4", "Ch. 11"

**Handling:** Use only the chapter number with leading zero.

**Example:**
- Ch. 4 → `.04`
- Ch. 11 → `.11`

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
- **aus** - Access to Utility Service
- **bankr** - Consumer Bankruptcy Law and Practice
- **fdc** - Fair Debt Collection
- **repo** - Repossessions
- **sl** - Student Loan Law

### **Mortgages & Foreclosures**
- **hf** - Home Foreclosures
- **ml** - Mortgage Lending
- **ms** - Mortgage Servicing and Loan Modifications

### **Credit & Banking**
- **cbp** - Consumer Banking and Payments Law
- **ccr** - Consumer Credit Regulation
- **cd** - Credit Discrimination
- **fcr** - Fair Credit Reporting
- **til** - Truth in Lending

### **Deception & Warranties**
- **af** - Automobile Fraud
- **cwl** - Consumer Warranty Law
- **fdl** - Federal Deception & Abuse Law
- **udap** - Unfair and Deceptive Acts and Practices

### **Consumer Litigation**
- **ca** - Collection Actions
- **arb** - Consumer and Worker Arbitration Provisions
- **class** - Consumer Class Actions
- **clp** - Consumer Law Pleadings

---

## **VERIFICATION CHECKLIST**

Before finalizing any extraction with treatise references:

- [ ] Every § citation has been converted to a hyperlink
- [ ] All slugs are lowercase
- [ ] All chapter numbers use two-digit format with leading zeros
- [ ] Slug matches treatise title correctly
- [ ] Original citation text is preserved in link text
- [ ] Links use markdown format: `[text](url)`
- [ ] URL structure is: `https://library.nclc.org/nclc/link/{slug}.{section}`

---

**Quick Reference Version:** v3.0  
**Last Updated:** December 2025
