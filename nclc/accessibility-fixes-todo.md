# NCLC Accessibility Fixes - Todo List

Last updated: 2026-01-16 (PR #691 added)

## Summary

- **Total defects in audit:** 626
- **Has PR (code fix submitted):** 235
- **Content issues (editor fix needed):** 268
- **Contrib (drupal.org issue needed):** 94
- **Core (Drupal core issue):** 29
- **Third-party (Mailchimp/Vimeo):** 12
- **Disagreements (disputed/usability):** 61
- **Needs Discussion (design decision):** 64

*Note: Items may be in multiple categories.*

---

## TODO: Fixable in Custom Code

These items can be fixed in the NCLC custom theme/modules without changing contrib or core.

### CSS/Template Fixes

All CSS/Template fixes completed.

#### Completed CSS/Template Fixes (2026-01-14/15)
| Defect | Page | Issue | Status |
|--------|------|-------|--------|
| 24707, 24737, 24628 | Various | Hidden content read by screen readers | FIXED - field.html.twig uses span for visually-hidden labels |
| 24173 | Article - 12 Ways | Links truncate at 400% zoom | FIXED - Added word-wrap/overflow-wrap CSS to _global.scss |
| 24122, 24116 | Header/footer | Redundant "navigation" in aria-label | FIXED - Updated a11y-landmarks.js to not include "navigation" in labels |
| 24170 | Article - 12 Ways | Links need unique names | FIXED - Added aria-labels with book title to nclc_book.module and nclc_commerce.module |
| 24622 | Bookstore | Empty link read by screen readers | FIXED - Moved skip link target id to <main> element in page.html.twig |
| 24395, 24550 | Search/Case Connector | Tab order doesn't match visual order | FIXED - DOM reorder in page.html.twig (sidebar_first before content) |
| 24133, 24158, 24218, 24238, 24239, 24251, 24255, 24256, 24276, 24277, 24285, 24289, 24290, 24293, 24348, 24365, 24372, 24380, 24388, 24461, 24467, 24472, 24473, 24491, 24494, 24503, 24513, 24523, 24533, 24578, 24583, 24599, 24603, 24626, 24632, 24646, 24663, 24684, 24740, 24742, 24744 | Various | Empty paragraphs read by screen readers (41 defects) | FIXED - FilterEmptyParagraphs Drupal filter strips empty `<p>` tags |

### JavaScript Fixes

All JavaScript fixes completed.

#### Completed JavaScript Fixes (2026-01-15)
| Defect | Page | Issue | Status |
|--------|------|-------|--------|
| 24112, 24726, 24754 | Various | Loading indicator not announced | FIXED - Added aria-live regions via a11y-ajax-progress.js |
| 24309 | Digital Library Features | Back to top not working | Content issue - moved to Disagreements (page-specific, not theme code) |

### Book Reader React Fixes

**MANUAL TESTING REQUIRED:** Book Reader JavaScript/interactivity fixes must be manually tested in browser with screen reader.

| Defect | Page | Issue | Status |
|--------|------|-------|--------|
| 25148 | Book Reader | Animated content needs pause | FIXED - Added prefers-reduced-motion CSS to App.scss |
| 25145 | Book Reader | Focus lost after adding annotation | PR #684 - Focus returns to annotation list after save, **NEEDS MANUAL TEST** |
| 24790 | Book Reader | Focus lost from Contents/Appendix | PR #684 - Focus to main content in chapter.js, **NEEDS MANUAL TEST** |
| 25147 | Book Reader | Annotation edit focus | PR #684 - CKEditor auto-focuses on edit, **NEEDS MANUAL TEST** |
| 24784 | Book Reader | Mobile menu disclosure focus | PR #684 - Full disclosure pattern with button, aria-expanded, focus management |
| 24711 | Book Reader | Index letter focus lost after selection | PR #687 - Implemented with tabindex="-1" and focus() in indexMenu.js |
| 25149 | Book Reader | Focus lost after deleting annotation | PR #687 - Focus moves to Close button after last annotation deleted |
| 25138 | Book Reader | Tab stops after interactions | FEATURE REQUEST - Not a WCAG requirement, keyboard shortcuts are usability enhancement |
| 24767 | Book Reader | Color only indicator | PR #683 - Documented (Book Reader flags already have icons) |

#### Testing Plan for Book Reader Fixes (PRs #684 and #687):
1. **25145:** Create annotation → verify focus moves to annotation list after save
2. **24790:** Click chapter in Contents → verify focus moves to main content area
3. **25147:** Click edit on annotation → verify focus moves to CKEditor
4. **24784:** Expand mobile menu tabs → verify focus moves to expanded content
5. **24711:** Click index letter → verify focus moves to letter section after scroll
6. **25149:** Delete last annotation → verify focus moves to Close button

---

## Needs Design Decision

These items require UX/design decisions before code can be written.

### Color Contrast - PR #683 (Implemented)
Form input border contrast fixed (was 1.08:1, now 4.6:1):
- ✅ 24106, 24140, 24144, 24230, 24244, 24304, 24376, 24501, 24617, 24728 (non-text contrast) - FIXED in PR #683

Remaining text contrast items (need design decision on new color palette):
- 24113, 24142, 24220, 24266, 24164, 24323, 24450, 24500, 24449, 24557, 24665, 24668, 24693 (text contrast)
- 24558, 24556 (other non-text contrast)

### Other Design Decisions - PR #683 Status
| Defect | Issue | Status |
|--------|-------|--------|
| 24397 | New window link warning | ✅ PR #683 - External link icon + screen reader text |
| 24126 | Multiple ways to locate page | ✅ No action needed - site has search + nav + breadcrumbs |

### Remaining Coding Tasks (Not Design Decisions)
| Defect | Issue | Status |
|--------|-------|--------|
| 25141 | Text selection keyboard handling | ✅ PR #691 - Keyboard selection with Enter/Ctrl+Shift+A |
| 25143 | Remember editor selection preference | ✅ PR #691 - localStorage visibility preference |

---

## Third-Party (Cannot Fix)

These are embedded third-party services we cannot modify.

### Mailchimp Embed
| Defect | Issue |
|--------|-------|
| 24103 | iframe without title |
| 24104, 24107, 24108, 24109, 24110, 24111 | Form accessibility issues |
| 24219, 24268, 24318 | Form control associations |

### Vimeo Player
| Defect | Issue |
|--------|-------|
| 24315 | Video player role/accessibility |
| 24416 | Video player role/accessibility |

---

## Drupal Core Issues

These issues are caused by Drupal core behavior and require either core patches or local workarounds.

### HTML5 Form Validation (FIXED)
**Drupal Core Issue:** [#1797438](https://www.drupal.org/project/drupal/issues/1797438)
**Status:** ✅ FIXED via local workaround in `nclc_core_form_alter()`

| Defect | Page | Status |
|--------|------|--------|
| 24146 | Address Book | FIXED - novalidate on profile_* forms |
| 24262 | Contact NCLC | FIXED - novalidate on contact_message_* forms |
| 24331 | Checkout Step 2 | FIXED - novalidate on commerce_checkout_* forms |
| 24359 | Edit Profile | FIXED - novalidate on user_* forms |
| 24360 | Forgot Password | FIXED - novalidate on user_* forms |
| 24377 | Login | FIXED - novalidate on user_* forms |
| 24382 | Login | FIXED - novalidate on user_* forms |
| 24383 | Login | FIXED - novalidate on user_* forms |
| 24431 | Password Reset | FIXED - novalidate on user_* forms |
| 24591 | Subscriptions | FIXED - novalidate on commerce_subscription_* forms |

### Remaining Core Issues

| Defect | Page | Issue | Drupal.org Issue | Action |
|--------|------|-------|------------------|--------|
| 24153 | Various | Table scope attributes | N/A | ✅ FIXED - table.html.twig override (PR #652) |
| 24229 | Annotations (Admin) | Missing TH label | N/A | ✅ FIXED - Changed VBO label to "Select" in views.view.annotation.yml |
| 24363 | Edit Profile | Password confirm field association | Needs new issue filed | ✅ FIXED locally - `_nclc_core_password_confirm_process()` adds aria-describedby |
| 24384 | Forgot Password | Element missing accessible name | Needs new issue filed | ✅ FIXED locally - aria-label added via `nclc_core_form_alter()` |
| 24680 | Login | Autofocus disrupts screen readers | [#90324](https://www.drupal.org/project/drupal/issues/90324) (won't fix) | ✅ FIXED locally - autofocus removed via `nclc_core_form_alter()` |

### Drupal.org Issues to File

**24363 - Password Confirm aria-describedby:**
- Title: `PasswordConfirm element should associate #description with password fields via aria-describedby`
- Component: forms system
- WCAG: 1.3.1 Info and Relationships, 3.3.2 Labels or Instructions
- Problem: `#description` on password_confirm not passed to child password fields
- **Patch:** `drupal/patches/core/password-confirm-aria-describedby.patch`

**24384 - Password Reset Form Accessible Name:**
- Title: `UserPasswordForm should have accessible name for WCAG 4.1.2`
- Component: user.module
- WCAG: 4.1.2 Name, Role, Value
- Problem: Form element may need aria-label for assistive technology
- **Patch:** `drupal/patches/core/user-password-form-accessibility.patch`

**24680 - Login Form Autofocus (for reference):**
- Title: `Remove autofocus from login form for accessibility (WCAG 2.4.3)`
- Component: user.module
- Related: [#90324](https://www.drupal.org/project/drupal/issues/90324) (closed won't fix)
- **Patch:** `drupal/patches/core/user-login-form-remove-autofocus.patch`

---

## Completed - Custom Theme/Module Fixes

These PRs contain fixes in the NCLC custom theme or modules.

### PR #652 - Main platform fixes
**Defects:** 24160, 24237, 24243, 24250, 24279, 24307, 24374, 24554, 24555
**Status:** In Progress
- [x] Strikethrough prices (24135, 24662, 24725) - Added accessible price template
- [x] Form error messages (24108, 24320, 24321, 24322) - Added role="alert"
- [x] Table header scope (24153, 24242, 24459) - Added scope="col"
- [x] Focus indicator contrast (WCAG 2.4.7) - Two-color ring
- [x] Autocomplete attributes (24105, 24261, 24265, 24316, 24357, 24379, 24385, 24738)

### PR #676 - JavaScript/template fixes
**Defects:** 24119, 24121, 24123, 24128, 24141, 24152, 24155, 24162, 24174, 24192, 24201, 24222, 24226, 24227, 24240, 24269, 24280, 24310, 24319, 24350, 24356, 24361, 24373, 24390, 24401, 24415, 24418, 24420, 24463, 24465, 24466, 24470, 24480, 24485, 24489, 24543, 24551, 24561, 24602, 24606, 24618, 24624, 24625, 24639, 24647, 24674, 24678, 24679, 24681, 24684, 24687, 24689, 24692, 24696, 24697, 24698, 24699, 24700, 24701, 24702, 24706, 24709, 24710, 24712, 24717, 24719, 24727, 24729, 24730, 24731, 24733, 24734, 24735, 24736, 24746, 24755, 24756, 24757, 24760, 24761, 24762, 24763, 24764, 24766, 24769, 24771, 24772, 24774, 24775, 24781, 24782, 24785, 24786, 24787, 24788, 24789
**Status:** In Progress
- [x] Empty links - Added aria-label to links with only icons
- [x] Decorative icons - Added aria-hidden to font icons
- [x] Tab list items - Added role="presentation"
- [x] Mobile nav ARIA - Fixed role, aria-expanded/controls

### PR #678 - Form/module fixes
**Defects:** 24117, 24120, 24127, 24178, 24182, 24190, 24197, 24200, 24352, 24355, 24396, 24405, 24442, 24443, 24447, 24448, 24540, 24548, 24553, 24584, 24652, 24690, 24723
**Status:** In Progress
- [x] Required field instructions (24145, 24337, 24358, 24381, 24425, 24528)
- [x] Alert block - Fixed Html::escape and Node::loadMultiple
- [x] Search redirect - Fixed URL construction

### PR #681 - Library/config fixes
**Defects:** 24125, 24297, 24305, 24326, 24339, 24346, 24347, 24407, 24409, 24460, 24481, 24495, 24514, 24538, 24627, 24649, 24667, 24724, 24750
**Status:** In Progress
- [x] JS library comments - Added documentation to nclc.libraries.yml

### PR #682 - Empty heading tags fix
**Module:** NCLC theme (custom)
**Defects:** 24255, 24277, 24289
**Status:** Needs Review
- [x] Add {% if label %} check to recently-viewed block template
- [x] Add {% if label %} check to book teaser supplement template

### PR #684 - Book Reader focus management
**Module:** Book Reader React app
**Defects:** 24790, 25145, 25147, 24784
**Status:** In Progress
- [x] Contents/Appendix navigation focus (24790)
- [x] Annotation save focus (25145)
- [x] CKEditor auto-focus on edit (25147)
- [x] Mobile menu disclosure pattern (24784)

### PR #687 - Book Reader accessibility improvements
**Module:** Book Reader React app
**Defects:** 24711, 25149
**Status:** In Progress
- [x] Index letter focus after selection (24711)
- [x] Annotation delete focus management (25149)
- [x] Label/input associations in index navigation
- [x] Interactive elements converted to proper buttons
- [x] SVGs marked as aria-hidden

### PR #683 - Design patterns for color contrast and external links
**Module:** NCLC theme (custom)
**Defects:** 24106, 24140, 24144, 24230, 24244, 24304, 24376, 24397, 24501, 24617, 24728, 24767, 24126
**Status:** In Progress
- [x] Form input border contrast (4.6:1, was 1.08:1)
- [x] Placeholder text contrast
- [x] External link warning icon + screen reader text (24397)
- [x] Color-only indicators documented (24767) - flags have icons
- [x] Multiple ways to locate (24126) - no action needed, site already has search + nav + breadcrumbs

### PR #691 - Keyboard text selection and annotation preferences
**Module:** Book Reader React app
**Defects:** 25141, 25143
**Status:** In Progress
- [x] Keyboard text selection detection (Shift+Arrow/Home/End/PageUp/PageDown)
- [x] Enter or Ctrl+Shift+A to create annotation from keyboard selection
- [x] aria-live announcement for screen readers
- [x] localStorage visibility preference (private/shared)

---

## TODO: Contrib/Core Patches Needed

These PRs have been created but require drupal.org issues to be filed for upstream fixes. The PRs contain workarounds or documentation of the issues.

| PR | Module | Defects | Issue | Status |
|----|--------|---------|-------|--------|
| #654 | commerce_authnet | 24328, 24330, 24336, 24426, 24428, 24429, 24670 | [#3566379](https://www.drupal.org/project/commerce_authnet/issues/3566379) | Issue created |
| #655 | commerce_payment | 24424, 24682 | [ ] Create drupal.org issue | Needs d.o issue |
| #656 | commerce_invoice | 24677 | [ ] Create drupal.org issue | Needs d.o issue |
| #658 | commerce (views) | 24441, 24446, 24675, 24676 | [#3566386](https://www.drupal.org/project/commerce/issues/3566386) | Issue created |
| #659 | commerce_recurring | 24560, 24594 | [#3566236](https://www.drupal.org/project/commerce_recurring/issues/3566236) | Issue created |
| #660 | commerce_checkout | 24332, 24341, 24342, 24408 | [ ] Create drupal.org issue | Needs d.o issue |
| #661 | captcha | 24263, 24537 | [ ] Create drupal.org issue | Needs d.o issue |
| #662 | facets | 24391, 24393, 24552, 24392, 24546, 24616, 24673 | [ ] Create drupal.org issue | Needs d.o issue |
| #663 | commerce_payment | 24539, 24683 | [ ] Create drupal.org issue | Needs d.o issue |
| #664 | commerce_order | 24143, 24451 | [ ] Create drupal.org issue | Needs d.o issue |
| #666 | Drupal Core | 24260 | [#3566687](https://www.drupal.org/project/drupal/issues/3566687) | Issue created |
| #667 | commerce_cart | 24303 | [ ] Create drupal.org issue | Needs d.o issue |
| #668 | commerce_promotion | 24338 | [ ] Create drupal.org issue | Needs d.o issue |
| #671 | simple_popup_blocks | 24101, 24124 | [ ] Create drupal.org issue | **Patch ready** - `drupal/patches/contrib/simple_popup_blocks-focus-management-3.5.patch` |

### Contrib Issue Descriptions

**PR #654 - Commerce Authnet**
- CSS background images need text alternatives on payment form
- Form labels not properly associated with credit card fields
- Missing autocomplete attributes on billing fields

**PR #655 - Commerce Payment (tables)**
- Payment methods table needs accessible name (caption/aria-label)

**PR #656 - Commerce Invoice**
- Invoice tables need scope attributes and accessible names

**PR #658 - Commerce Views**
- Account tables (Invoices, Orders, Annotations) need accessible names
- Table headers need proper scope attributes

**PR #659 - Commerce Recurring**
- Subscriptions table needs accessible name and proper headers

**PR #660 - Commerce Checkout**
- Checkout form accessibility improvements
- Field associations and error handling

**PR #661 - CAPTCHA**
- CAPTCHA instructions not associated with field (aria-describedby)
- Error messages not properly linked to CAPTCHA input

**PR #662 - Facets**
- Accordion triggers need proper button semantics
- Keyboard navigation and focus management for facet filters
- List markup used on filter content that may not semantically be a list (24392, 24546, 24616, 24673)

**PR #663 - Commerce Payment (focus)**
- Credit card input loses keyboard focus after selection
- Focus management for payment method interactions

**PR #664 - Commerce Order**
- "Edit" and "Delete" links in address book need unique accessible names
- Link purpose not clear without surrounding context

**PR #666 - Drupal Core**
- Missing instructions explaining "*" symbol for required fields
- Needs "Required fields are indicated with *" text before forms
- [Issue #3566687](https://www.drupal.org/project/drupal/issues/3566687) created (opened in response to Commerce Core issue report)

**PR #667 - Commerce Cart**
- Page title doesn't update after cart changes (item removal)
- Success/status not reflected in page title

**PR #668 - Commerce Promotion**
- Keyboard focus lost after adding coupon code
- Focus should move to "Remove" button after coupon applied

**PR #671 - Simple Popup Blocks** (PATCH READY)
- Focus doesn't move to subscription dialog when it appears
- Modal dialogs need proper focus trapping
- **Patch:** `drupal/patches/contrib/simple_popup_blocks-focus-management-3.5.patch`
- **WCAG:** 2.4.3 Focus Order
- **Fix includes:**
  - Focus moves to modal when opened
  - Focus is trapped within modal (Tab cycles through focusable elements)
  - Focus returns to trigger element when modal closes
  - ARIA attributes: `role="dialog"`, `aria-modal="true"`, `aria-labelledby`
- **Drupal.org issue to create:**
  - Title: `Add focus management for WCAG 2.4.3 Focus Order compliance`
  - Component: JavaScript
  - Problem: Focus not trapped in modal, doesn't return to trigger on close

---

## TODO: Moderate Severity Items (80 total)

These items are moderate severity and need review/action.

### Already Fixed (in PRs)
| Pattern | Count | Status |
|---------|-------|--------|
| Autocomplete attributes | 7 | PR #652 |
| Error identification | 3 | PR #652 |
| Focus indicator contrast | 2 | PR #652 |
| Required field instructions | 1 | PR #678 |
| Empty heading tags | 10 | PR #682 (template fixes) |

### Content Issues (Client Review)
| Pattern | Count | Defects |
|---------|-------|---------|
| Semantic markup misuse | 15 | 24691, 24462, 24404, 24438, 24232, 24245, 24246, 24300, 24334, 24386, 24435, 24535, 24587, 24301, 24345 |
| Headings used for styling | 4 | 24130, 24151, 24161, 24765 |
| Image alt text incorrect | 4 | 24134, 24168, 24171, 24752 |
| Visual list not marked up | 1 | 24258 |

### Contrib/Code Issues
| Pattern | Count | Defects | Module |
|---------|-------|---------|--------|
| Related inputs not grouped | 4 | 24394, 24547, 24586, 24732 | facets, commerce |
| Interactive element markup | 5 | 24299, 24590, 24402, 24429, 24670 | commerce |
| Button semantic markup | 2 | 24403, 24437 | commerce |
| Missing form labels | 2 | 24593, 24747 | commerce |
| Grouped input errors | 1 | 24573 | search |
| Form validation missing | 1 | 24574 | search |

### Template/CSS Issues
| Pattern | Count | Defects | Status |
|---------|-------|---------|--------|
| Repetitive content order | 3 | 24400, 24549, 24115 | Needs Discussion - responsive design requirement |
| Empty list items | 1 | 24317 | FIXED - item-list.html.twig override |
| New tab without warning | 1 | 24397 | ✅ PR #683 - External link icon + screen reader text |
| Hidden content read aloud | 3 | 24707, 24737, 24628 | TODO - Add aria-hidden or fix visibility CSS |
| Focus management | 1 | 24780 | Book Reader React app - complex fix |
| Menu block label not descriptive | 2 | 24154, 24375 | TODO - Change "Account" block label to "My Account" in Block Layout config |

### Third-Party/External
| Pattern | Count | Defects | Notes |
|---------|-------|---------|-------|
| iframe without title | 1 | 24103 | Mailchimp embed |
| Needs specific analysis | 2 | 24434, 24309 | Review screenshots |

---

## TODO: Minor Severity - Client Content (54 items)

These items are minor severity and require client content review, not code changes.

### Decorative Images (28 items)
Images that have incorrect alt text - either need meaningful descriptions or should be marked decorative (alt="").

| Defect | Page | Type |
|--------|------|------|
| 24132 | Homepage | Promotional image |
| 24165 | Article - 12 Ways to Recover | Book cover |
| 24176 | Bookstore | Book cover |
| 24215 | Article Landing | Decorative |
| 24221 | Checklists Landing | Decorative |
| 24228 | Author | Author photo |
| 24259 | CRLC Written Materials | Decorative |
| 24264 | Conference Resources | Decorative |
| 24288 | Consumer Law Pleadings | Book cover |
| 24314 | Free @ NCLC | Decorative |
| 24351 | Housing Toolkit | Toolkit image |
| 24366 | Medical Debt Toolkit | Toolkit image |
| 24370 | My NCLC | Account page |
| 24387 | NCLC Model State Laws | Book cover |
| 24412 | Natural Disasters | Book cover |
| 24469 | Student Loan Toolkit | Toolkit image |
| 24479 | Surviving Debt | Book cover |
| 24492 | Practice Suites | Decorative |
| 24506 | Product | Product image |
| 24516 | Federal Appellate Opinions | Book cover |
| 24518 | Support Center | Decorative |
| 24522 | Tangled Titles | Toolkit image |
| 24532 | Register | Registration page |
| 24582 | Book Reader Advantage | Decorative |
| 24601 | Training Materials | Decorative |
| 24612 | Zombie Second Mortgages | Toolkit image |
| 24664 | Cart | Product images |
| 24708 | Pleadings | Decorative |

### Heading Hierarchy (23 items)
Pages where heading levels skip (e.g., h1 to h3). Most are content structure issues.

| Defect | Page | Notes |
|--------|------|-------|
| 24169 | Bookstore | Content structure |
| 24216 | Article Landing | Content structure |
| 24224 | Alert | Content structure |
| 24233 | CRLC Videos | Content structure |
| 24272 | Conference - Mortgage | Content structure |
| 24287 | Consumer Law Pleadings | Content structure |
| 24294 | Current Editions | Content structure |
| 24327 | Checkout Step 2 | Contrib (commerce_checkout) |
| 24353 | Housing Toolkit | Content structure |
| 24367 | Medical Debt Toolkit | Content structure |
| 24369 | My NCLC | Content structure |
| 24378 | Login | Contrib (user module) |
| 24410 | Natural Disasters | Content structure |
| 24419 | Policy Analysis | Content structure |
| 24444 | Invoice Details | Contrib (commerce_invoice) |
| 24464 | Statutes, Regulations | Content structure |
| 24476 | Surviving Debt | Content structure |
| 24497 | Product | Content structure |
| 24510 | Property Tax Foreclosures | Content structure |
| 24521 | Tangled Titles | Content structure |
| 24531 | Register | Contrib (user module) |
| 24585 | Book Reader Advantage | Content structure |
| 24605 | Training Materials | Content structure |

### Empty Paragraphs (3 items)
WYSIWYG content with empty `<p>` tags - content editors need to remove.

| Defect | Page |
|--------|------|
| 24740 | Federal Appellate Opinions |
| 24742 | Statutes, Regulations |
| 24744 | Support Center |

---

## JavaScript Accessibility Files Analysis

The following JavaScript files provide accessibility fixes. Some are workarounds, some are failsafes.

### a11y-ajax-progress.js - DRUPAL CORE WORKAROUND
**Defects:** 24112, 24726, 24754
**Type:** Workaround for Drupal Core
**Action:** File Drupal core issue for `Drupal.theme.ajaxProgressThrobber` to add aria-live
**Keep Until:** Core is patched

Overrides `Drupal.theme.ajaxProgressThrobber` to add `role="status"` and `aria-live="polite"` so screen readers announce loading states.

### a11y-landmarks.js - TEMPLATE FAILSAFE
**Defects:** 24116, 24122, 24160, 24237, 24243, 24250, 24279, 24307, 24374, 24554, 24555
**Type:** Failsafe for templates
**Action:** Audit templates to add ARIA directly, keep JS as fallback
**Keep:** Yes - catches edge cases

Functions:
- Labels unlabeled `<nav>` elements
- Adds `role="search"` to search forms
- Labels `<section>` elements with headings
- Converts inappropriate `<aside>` to `role="region"`

### a11y-empty-links.js - CONTENT/TEMPLATE FAILSAFE
**Defects:** 24361, 24415, 24466, 24480, 24485, 24602, 24624, 24639, 24647, 24710, 24789
**Type:** Failsafe for content and templates
**Action:** Fix content (add link text), fix templates (add aria-labels)
**Keep:** Yes - catches contrib module issues

Adds `aria-label` to links that have no accessible name (icon-only links, etc.)

### a11y-font-icons.js - PERMANENT FAILSAFE
**Defects:** 24155, 24222, 24310, 24350, 24373, 24401, 24463, 24489, 24543, 24678, 24684, 24757
**Type:** Failsafe for templates and contrib modules
**Action:** None - keep as permanent catchall
**Keep:** Yes - catches icons from contrib modules

Adds `aria-hidden="true"` to decorative Font Awesome and SVG icons.

### a11y-blockquotes.js - CONTENT FAILSAFE
**Defects:** 24127, 24178, 24584, 24723
**Type:** Failsafe for content created incorrectly
**Action:** Content audit to use proper blockquote formatting
**Keep:** Yes - catches legacy and new content issues

Wraps content that looks like a quote but isn't semantically marked up.

---

## Template ARIA Audit - COMPLETED

Templates have been audited and already have proper ARIA attributes.

### Audit Results (2026-01-15)
| Template | Status | ARIA Attributes |
|----------|--------|-----------------|
| `page.html.twig` | ✅ Complete | `role="banner"`, `role="complementary"`, `role="contentinfo"`, aria-labels on sidebars, mobile nav with aria-expanded/controls |
| `block--system-menu-block.html.twig` | ✅ Complete | `role="navigation"`, `aria-labelledby` pointing to heading |
| `menu--main.html.twig` | ✅ Complete | `aria-expanded`, `aria-controls` on dropdown toggles |
| `views-exposed-form.html.twig` | ✅ Complete | `role="search"` and `aria-label` added via `nclc_form_alter()` in nclc.theme |

### JavaScript Failsafes Still Needed For:
- **Contrib modules** - icons, forms, and content from modules we don't control
- **AJAX-loaded content** - dynamic content added after page load
- **Edge cases** - content that doesn't match template patterns
- **Legacy content** - content created before proper formatting was enforced

---

## TODO: Review JavaScript Workarounds

Periodically check if permanent upstream fixes are available:

- [ ] **a11y-ajax-progress.js** - Check Drupal core issue queue for AJAX a11y
- [ ] **Mobile nav ARIA** - Check if Drupal core/contrib has native support
- [ ] **Empty links with aria-label** - Review if contrib modules have been updated
- [ ] **Tab list role="presentation"** - Check if Drupal tabs have upstream fixes

**When reviewing:**
1. Check drupal.org issue queues for relevant modules
2. Look for accessibility-tagged issues
3. If upstream fix exists, remove JS workaround and update module
4. Keep workaround if no upstream fix available

---

## Content Issues (Require Client Review)

These need content editors to fix, not code changes.

### Book Cover Alt Text
Most decorative image issues are book covers that need meaningful alt text from the client.

| Defect | Page | Type | Status |
|--------|------|------|--------|
| 24288 | Consumer Law Pleadings | Book cover | Client review needed |
| 24387 | NCLC Model State Laws | Book cover | Client review needed |
| 24412 | Natural Disasters | Book cover | Client review needed |
| 24479 | Surviving Debt | Book cover | Client review needed |
| 24506 | Product | Book cover | Client review needed |
| 24516 | Federal Appellate Opinions | Book cover | Client review needed |
| 24532 | Register | Book cover | Client review needed |
| 24582 | Book Reader Advantage | Book cover | Client review needed |
| 24664 | Cart | Book cover | Client review needed |
| 24708 | Pleadings | Book cover | Client review needed |

### Other Content Images
| Defect | Page | Type | Status |
|--------|------|------|--------|
| 24215 | Article Landing | Content | Client review needed |
| 24221 | Checklists Landing | Content | Client review needed |
| 24228 | Author | Content | Client review needed |
| 24264 | Conference Resources | Content | Client review needed |
| 24518 | Support Center | Content | Client review needed |
| 24601 | Training Materials | Content | Client review needed |

### Other Content Issues
- **Video transcripts** - Need transcripts/captions added
- **Complex image descriptions** - Need meaningful alt text written

---

## Notes

### How to test fixes
1. Run `drush cr` to clear cache after template changes
2. Use browser dev tools to inspect ARIA attributes
3. Test with screen reader (VoiceOver on Mac, NVDA on Windows)
4. Use axe DevTools browser extension

### Files Modified (2026-01-14)
- `templates/commerce/commerce-price-calculated.html.twig` - Strikethrough prices
- `scss/commerce/_commerce-price.scss` - Price styling
- `templates/form/form-element.html.twig` - Error message ARIA
- `templates/views/views-view-table.html.twig` - Table scope attributes
- `scss/00-base/_mixins.scss` - Focus indicator with two-color ring
- `nclc.theme` - Autocomplete attributes for form fields
- `templates/block/block--views-block--subsection-block-recently-viewed.html.twig` - Empty heading fix
- `templates/content/node--book--teaser-supplement.html.twig` - Empty heading fix
- `scss/00-base/_global.scss` - Link text wrap at 400% zoom (24173)
- `js/a11y-landmarks.js` - Removed redundant "navigation" from aria-labels (24116, 24122)
- `modules/custom/nclc_book/nclc_book.module` - Added unique aria-labels to book links (24170)
- `modules/custom/nclc_commerce/nclc_commerce.module` - Added unique aria-labels to book links (24170)
- `templates/layout/page.html.twig` - Moved skip link target to <main> element (24622)
- `js/a11y-ajax-progress.js` - Added aria-live to AJAX loading indicators (24112, 24726, 24754)
- `nclc.libraries.yml` - Added a11y-ajax-progress.js to global-scripts
- `react-app/src/App.scss` - Added prefers-reduced-motion for placeholder animations (25148)

### Files Modified (2026-01-15)
- `modules/custom/nclc_core/nclc_core.module` - Added novalidate to profile_* and commerce_subscription_* forms (24146, 24591) - HTML5 form validation accessibility fix now covers Address Book and Subscriptions pages
- `modules/custom/nclc_core/nclc_core.module` - Added autofocus removal, aria-label, and password confirm accessibility fixes (24363, 24384, 24680)
- `config/default/views.view.annotation.yml` - Changed VBO label from "Views bulk operations" to "Select" (24229)
- `react-app/src/components/controls/annotation.js` - Added focus management after annotation save (25145)
- `react-app/src/components/controls/annotation-edit.js` - Added onSaveComplete callback (25145)
- `react-app/src/components/navigation/chapter.js` - Added focus to main content after chapter navigation (24790)
- `themes/custom/nclc/scss/00-base/_accessibility.scss` - NEW - WCAG contrast fixes (24106, 24144, 24230, 24244, 24304, 24501, 24140, 24376, 24617, 24728)
- `patches/core/password-confirm-aria-describedby.patch` - NEW - Drupal Core patch for 24363
- `patches/core/user-password-form-accessibility.patch` - NEW - Drupal Core patch for 24384
- `patches/core/user-login-form-remove-autofocus.patch` - NEW - Drupal Core patch for 24680
- `patches/contrib/simple_popup_blocks-focus-management-3.5.patch` - NEW - Focus trapping for modal popups (24101, 24124)
