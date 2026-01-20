# Accessibility Audit: Design Review Items

**Total Items:** 23
**WCAG Criteria:** 1.4.3 (Contrast Minimum), 1.4.11 (Non-text Contrast)
**Priority:** Serious

These items require UX/design decisions on color palette adjustments to meet WCAG 2.1 AA contrast requirements.

---

## Summary by Issue Type

### 1. Input Field Focus Indicators (7 items)
**Issue:** Input field borders have insufficient contrast ratio when focused.
**WCAG:** 1.4.11 Non-text Contrast (3:1 minimum)
**Recommendation:** Increase border contrast on focus state to at least 3:1 ratio.

| Defect | Page | Screenshot |
|--------|------|------------|
| 24106 | Header/footer (Global) | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ed56dc1beee_image.png) |
| 24144 | Address Book | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ee681b1d5c5_image.png) |
| 24230 | Annotations | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68eeccd867744_image.png) |
| 24244 | Bankruptcy Calculator | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68efc3604bc40_image.png) |
| 24304 | Contact NCLC | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f1115c768b4_image.png) |
| 24501 | Product | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f7c24b303cd_image.png) |

---

### 2. Text Color Contrast (8 items)
**Issue:** Text color has insufficient contrast against background.
**WCAG:** 1.4.3 Contrast Minimum (4.5:1 for normal text, 3:1 for large text)
**Recommendation:** Darken text color or lighten/darken background to achieve required ratio.

| Defect | Page | Screenshot |
|--------|------|------------|
| 24113 | Header/footer | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ed58641cfb4_image.png) |
| 24142 | Address Book | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ee628c8b4f0_image.png) |
| 24220 | Article Landing | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68eec2ff30a3d_image.png) |
| 24450 | Payment Methods | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f69736139ad_image.png) |
| 24557 | Case Connector | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f92d774bf1a_image.png) |
| 24665 | Cart | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ffd8f3a26c5_image.png) |
| 24668 | Checkout Billing | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ffe40bbafa7_image.png) |

---

### 3. Navigation Active State Indicators (4 items)
**Issue:** Current page/state indicator has insufficient contrast.
**WCAG:** 1.4.11 Non-text Contrast (3:1 minimum for UI components)
**Recommendation:** Use stronger visual indicator (border, background, or higher contrast color).

| Defect | Page | Screenshot |
|--------|------|------------|
| 24140 | Address Book (Account Nav) | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68ee607615ae2_image.png) |
| 24376 | Login (Account Nav) | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f2657836f6b_image.png) |
| 24617 | Bookstore (Tab States) | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68faa226f141e_image.png) |
| 24728 | Product (Tab States) | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/6901193807846_image.png) |

---

### 4. Progress Bar Contrast (1 item)
**Issue:** Progress bar filled/unfilled portions lack sufficient contrast.
**WCAG:** 1.4.11 Non-text Contrast (3:1 minimum)
**Recommendation:** Increase contrast between progress states.

| Defect | Page | Screenshot |
|--------|------|------------|
| 24556 | Case Connector | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f92cf90e7fb_image.png) |

---

### 5. Icon/Graphic Contrast (1 item)
**Issue:** Icons have insufficient contrast against background.
**WCAG:** 1.4.11 Non-text Contrast (3:1 minimum)
**Recommendation:** Darken icon color or add contrasting background.

| Defect | Page | Screenshot |
|--------|------|------------|
| 24558 | Case Connector | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f92e43f0a99_image.png) |

---

### 6. Other Contrast Issues (2 items)

| Defect | Page | Screenshot |
|--------|------|------------|
| 24266 | Conference Resources | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68efe99967f1c_image.png) |
| 24323 | Free @ NCLC | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f12a18a640a_image.png) |
| 24449 | Orders | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/68f907c03b36e_image.png) |
| 24500 | Product Subscribe | [View](https://pub-1fac2ba314924b0b82c2f9bfa33a9716.r2.dev/uploads/690118a658d51_image.png) |

---

## Recommended Color Adjustments

### Current Problem Colors (Examples)
These are common low-contrast colors that appear across multiple issues:

| Current Use | Issue | Suggested Fix |
|-------------|-------|---------------|
| Light gray text | Low text contrast | Use `#595959` or darker |
| Light gray borders | Low focus indicator contrast | Use `#767676` or darker |
| Light blue active state | Low nav indicator contrast | Add border or background change |

### WCAG Contrast Requirements
- **Normal text (< 18pt):** 4.5:1 minimum
- **Large text (>= 18pt or 14pt bold):** 3:1 minimum
- **UI components & graphics:** 3:1 minimum

### Tools for Testing
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [Colour Contrast Analyser](https://www.tpgi.com/color-contrast-checker/)
- Browser DevTools accessibility panel

---

## Action Required

Design team to:
1. Review screenshots and identify affected UI components
2. Propose new color values that meet WCAG requirements
3. Consider impact on brand consistency
4. Provide updated color specifications for development

Once approved, development can implement changes in SCSS variables:
- `$c-grey-light` → needs darker alternative for borders
- `$c-grey` → may need adjustment for text
- Focus state colors → need 3:1+ contrast

---

*Generated from NCLC Accessibility Audit - January 2026*
