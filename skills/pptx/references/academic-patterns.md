# Slide Patterns for Academic Presentations

Implementation patterns for each required academic slide type. Use alongside [../SKILL.md](../SKILL.md) for `pptxgenjs` gotchas, `apply_theme.js` (if building a [structured deck](../SKILL.md#structured-decks)), and required QA (`scripts/slide_text.py`, `scripts/office/validate.py`, `scripts/office/soffice.py`).

All coordinates assume `LAYOUT_16x9` (10" x 5.625"). Adjust proportionally for other layouts. Every `addText` call without a `placeholder` passes `isTextBox: true` for accessibility, and slide titles do not end with a period or use horizontal underline rules.

---

## Global Defaults

Apply these across an academic deck (safe-list font `Arial` or `Calibri` ensures LibreOffice QA width checks match Office):

```javascript
const COLORS = {
  bg:        "FFFFFF",  // White background
  primary:   "1F4E79",  // Dark navy: titles, dark sandwich slides
  accent:    "2E75B6",  // Mid-blue: headers, focal chart highlights
  body:      "2D2D2D",  // Near-black: body text
  muted:     "777777",  // Gray: citations, captions
  grid:      "E2E8F0",  // Light gray: subtle chart gridlines
  highlight: "FFF2CC",  // Soft yellow: focal callout box (use sparingly)
  tint:      "EBF3FA",  // Soft blue tint: callout cards
};

const FONTS = {
  face: "Arial",        // Single safe-list typeface throughout (or "Calibri")
  title: 26,            // Action title: 24-28 pt
  sectionHeader: 22,    // Within-slide section headers
  body: 20,             // Body bullets: 20 pt minimum
  label: 16,            // Chart annotations, inline labels
  cite: 13,             // In-slide citations, footnotes
};

const MARGIN = 0.5;     // Minimum margin from slide edge (inches)
```

---

## 1. Title Slide

**Purpose:** Establish the presentation; give the audience complete attribution.

```javascript
// Dark background treatment (sandwich opening)
slide.background = { color: COLORS.primary };

// Main title: framed as a statement or question, no trailing period
slide.addText(
  "Treatment effect of early childhood interventions\npersists into adulthood across all income quartiles",
  {
    x: 0.7, y: 1.35, w: 8.6, h: 1.75,
    fontSize: 32, fontFace: FONTS.face, color: "FFFFFF",
    bold: true, align: "left", valign: "top", isTextBox: true
  }
);

// Subtitle / conference context
slide.addText("Annual Conference of the Society for Labor Economics  |  May 2025", {
  x: 0.7, y: 3.25, w: 8.6, h: 0.4,
  fontSize: 16, fontFace: FONTS.face, color: "A0BBDD",
  align: "left", isTextBox: true
});

// Author and affiliation
slide.addText("Jane Smith¹  ·  John Doe²\n¹ University of X   ² Laboratory for Y", {
  x: 0.7, y: 3.85, w: 8.6, h: 0.65,
  fontSize: 15, fontFace: FONTS.face, color: "CADCFC",
  align: "left", isTextBox: true
});
```

**Do not include:** Decorative images, animated logos, institution crests (unless explicitly requested), or clip art.

---

## 2. Motivation / Context Slide

**Purpose:** Establish the situation and complication: why this question matters and what is missing.

Layout: Single-column narrative (default for conference talks) or two-column (context left, gap/problem right).

```javascript
// Action title (no underline rule; whitespace separates title and body)
slide.addText("Existing interventions show strong short-run effects but evidence on persistence is sparse", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.85,
  fontSize: FONTS.title, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, valign: "top", isTextBox: true
});

// Body bullets
slide.addText([
  { text: "Short-run gains well established: ", options: { bold: true, bullet: true } },
  { text: "meta-analyses confirm positive effects at ages 5-8 (Heckman et al. 2013).", options: { breakLine: true } },
  { text: "Long-run evidence is scarce: ", options: { bold: true, bullet: true } },
  { text: "only 3 RCTs track outcomes past age 25; none cover lower-income countries.", options: { breakLine: true } },
  { text: "Mechanism is unresolved: ", options: { bold: true, bullet: true } },
  { text: "cognitive vs. non-cognitive channels remain debated (Appendix A)." }
], {
  x: MARGIN, y: 1.3, w: 9.0, h: 3.2,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 12, isTextBox: true
});

// In-slide citation
slide.addText("Heckman et al. (2013), Science; Cunha & Heckman (2007), AER", {
  x: MARGIN, y: 5.05, w: 9.0, h: 0.35,
  fontSize: FONTS.cite, fontFace: FONTS.face, color: COLORS.muted,
  align: "left", isTextBox: true
});
```

---

## 3. Research Question Slide

**Purpose:** Give the audience the anchor they need to evaluate everything that follows. Keep this on its own slide.

```javascript
// Action title
slide.addText("This paper asks: do early childhood effects persist to age 35,\nand through which channels?", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.9,
  fontSize: FONTS.title, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, isTextBox: true
});

// Research question in a tinted callout box
slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x: 1.2, y: 1.45, w: 7.6, h: 1.65,
  fill: { color: COLORS.tint }, line: { color: COLORS.accent, width: 1.5 }, rectRadius: 0.1
});

slide.addText(
  "Do effects of the X program on cognitive and socio-emotional skills at age 8\npersist to age 35 outcomes (earnings, health, crime),\nand does the pathway run through skills or schooling attainment?",
  {
    x: 1.4, y: 1.55, w: 7.2, h: 1.45,
    fontSize: 19, fontFace: FONTS.face, color: COLORS.primary,
    align: "center", valign: "middle", isTextBox: true
  }
);

// Contribution note
slide.addText([
  { text: "Contribution: ", options: { bold: true } },
  { text: "First study following a randomized cohort from ages 3-5 to 35 via linked administrative earnings and health records." }
], {
  x: MARGIN, y: 3.4, w: 9.0, h: 1.1,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body, isTextBox: true
});
```

---

## 4. Methods Slide

**Purpose:** Give the audience only what they need to evaluate the findings. Move procedural detail to the appendix.

Target: 1-2 slides.

```javascript
// Action title
slide.addText("Regression discontinuity exploits a sharp household income threshold\nwhere treatment is as-good-as-random near the cutoff", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.9,
  fontSize: FONTS.title, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, isTextBox: true
});

// Left column: Design
slide.addText("Design", {
  x: MARGIN, y: 1.35, w: 4.2, h: 0.35,
  fontSize: FONTS.sectionHeader, fontFace: FONTS.face, color: COLORS.accent,
  bold: true, margin: 0, isTextBox: true
});

slide.addText([
  { text: "Cohort: ", options: { bold: true, bullet: true } },
  { text: "2,400 children born 1985-90 across three counties", options: { breakLine: true } },
  { text: "Assignment: ", options: { bold: true, bullet: true } },
  { text: "income < 185% FPL at age 3 -> eligible (N = 1,150)", options: { breakLine: true } },
  { text: "Follow-up: ", options: { bold: true, bullet: true } },
  { text: "ages 5, 8, 18, 25, 35 via linked admin records" }
], {
  x: MARGIN, y: 1.8, w: 4.2, h: 2.6,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 10, isTextBox: true
});

// Right column: Key outcomes
slide.addText("Key outcomes", {
  x: 5.3, y: 1.35, w: 4.2, h: 0.35,
  fontSize: FONTS.sectionHeader, fontFace: FONTS.face, color: COLORS.accent,
  bold: true, margin: 0, isTextBox: true
});

slide.addText([
  { text: "Primary: ", options: { bold: true, bullet: true } },
  { text: "age-35 log earnings and employment", options: { breakLine: true } },
  { text: "Secondary: ", options: { bold: true, bullet: true } },
  { text: "health index, criminal record indicator", options: { breakLine: true } },
  { text: "Mechanism: ", options: { bold: true, bullet: true } },
  { text: "age-8 cognitive score, years of schooling" }
], {
  x: 5.3, y: 1.8, w: 4.2, h: 2.6,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 10, isTextBox: true
});

// Appendix pointer
slide.addText("Full identification assumptions and robustness checks -> Appendix B", {
  x: MARGIN, y: 5.05, w: 9.0, h: 0.35,
  fontSize: FONTS.cite, fontFace: FONTS.face, color: COLORS.muted,
  align: "left", isTextBox: true
});
```

---

## 5. Results Slide

**Purpose:** Present one finding and make it impossible to miss.

Layout: Figure left (~5.4"), interpretive text right (~3.3"). Action title states the result.

```javascript
// Action title states the finding
slide.addText("Treated children earn 18% more at age 35, led by the bottom income quartile", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.85,
  fontSize: FONTS.title, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, isTextBox: true
});

// Native chart (left side), rebuilt rather than pasted from paper PDF
slide.addChart(pres.charts.BAR, [{
  name: "Treatment effect (%)",
  labels: ["Q1 (lowest)", "Q2", "Q3", "Q4 (highest)"],
  values: [28, 22, 15, 8]
}], {
  x: MARGIN, y: 1.25, w: 5.4, h: 3.7,
  barDir: "col",
  showTitle: false,
  chartColors: [COLORS.accent],
  chartArea: { fill: { color: COLORS.bg } },
  catAxisLabelColor: COLORS.muted,
  catAxisLabelFontSize: 14,
  valAxisLabelColor: COLORS.muted,
  valAxisLabelFontSize: 14,
  valGridLine: { color: COLORS.grid, size: 0.5 },
  catGridLine: { style: "none" },
  showValue: true,
  dataLabelPosition: "outEnd",
  dataLabelColor: "1E293B",
  dataLabelFontSize: 14,
  showLegend: false,
  valAxisTitle: "Log earnings effect (%)",
  showValAxisTitle: true,
  valAxisTitleColor: COLORS.muted,
  valAxisTitleFontSize: 14
});

// Direct key-finding annotation over the focal region
slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
  x: 0.65, y: 1.3, w: 1.9, h: 0.48,
  fill: { color: COLORS.highlight }, line: { color: "E6C800", width: 1 }, rectRadius: 0.06
});
slide.addText("↑ 28% for Q1", {
  x: 0.65, y: 1.3, w: 1.9, h: 0.48,
  fontSize: 15, fontFace: FONTS.face, color: "7A5200",
  bold: true, align: "center", valign: "middle", isTextBox: true
});

// Interpretive text (right side)
slide.addText("What to take away", {
  x: 6.2, y: 1.25, w: 3.3, h: 0.35,
  fontSize: FONTS.sectionHeader, fontFace: FONTS.face, color: COLORS.accent,
  bold: true, margin: 0, isTextBox: true
});

slide.addText([
  { text: "Average effect: 18% earnings gain (p < 0.001)", options: { bullet: true, breakLine: true } },
  { text: "Heterogeneity: Q1 effect is 3.5x larger than Q4", options: { bullet: true, breakLine: true } },
  { text: "Precision: 95% CI = [14%, 22%] pooled", options: { bullet: true } }
], {
  x: 6.2, y: 1.7, w: 3.3, h: 2.6,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 12, isTextBox: true
});

// In-slide citation
slide.addText("Source: Social Security Administration administrative earnings records (accessed 2024)", {
  x: MARGIN, y: 5.1, w: 9.0, h: 0.3,
  fontSize: FONTS.cite, fontFace: FONTS.face, color: COLORS.muted, isTextBox: true
});
```

**Critical checks for results slides:**
- Action title states the finding, not the topic
- Key result is annotated directly on the chart
- Source cited at the bottom
- No second chart or second finding on the same slide

---

## 6. Discussion / Implications Slide

**Purpose:** Interpret the findings, connect back to the opening research question, and address the main limitation directly.

```javascript
// Action title
slide.addText("Results support a skill-formation pathway: age-8 cognitive scores\nfully mediate the earnings effect, rather than years of schooling", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.9,
  fontSize: FONTS.title, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, isTextBox: true
});

// Interpretation
slide.addText("Interpretation", {
  x: MARGIN, y: 1.3, w: 9.0, h: 0.35,
  fontSize: FONTS.sectionHeader, fontFace: FONTS.face, color: COLORS.accent,
  bold: true, margin: 0, isTextBox: true
});

slide.addText([
  { text: "Matches Cunha-Heckman (2007) skill complementarity: early gains compound through later years.", options: { bullet: true, breakLine: true } },
  { text: "Schooling coefficient drops to zero once conditioning on age-8 cognitive score (Appendix C).", options: { bullet: true } }
], {
  x: MARGIN, y: 1.7, w: 9.0, h: 1.3,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 10, isTextBox: true
});

// Main limitation
slide.addText("Main limitation", {
  x: MARGIN, y: 3.15, w: 9.0, h: 0.35,
  fontSize: FONTS.sectionHeader, fontFace: FONTS.face, color: COLORS.accent,
  bold: true, margin: 0, isTextBox: true
});

slide.addText([
  { text: "External validity: ", options: { bold: true, bullet: true } },
  { text: "evaluated across three U.S. counties; generalizability elsewhere needs caution.", options: { breakLine: true } },
  { text: "Partial identification: ", options: { bold: true, bullet: true } },
  { text: "11% missing admin records (attrition bounds in Appendix D)." }
], {
  x: MARGIN, y: 3.55, w: 9.0, h: 1.3,
  fontSize: FONTS.body, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 10, isTextBox: true
});
```

---

## 7. Conclusions Slide

**Purpose:** Restate 2-4 key takeaways. **This slide stays on screen for the entire Q&A.**

Do not follow it with "Thank You," a blank slide, or an appendix transition during Q&A.

```javascript
// Dark background treatment mirrors the title slide (sandwich structure)
slide.background = { color: COLORS.primary };

slide.addText("Conclusions", {
  x: MARGIN, y: 0.3, w: 9.0, h: 0.5,
  fontSize: 22, fontFace: FONTS.face, color: "A0BBDD",
  bold: true, align: "left", margin: 0, isTextBox: true
});

// Key takeaways, numbered for easy Q&A reference
slide.addText([
  { text: "1. Early childhood effects persist: ", options: { bold: true } },
  { text: "an 18% earnings premium holds at age 35, 30 years post-treatment.", options: { breakLine: true } },
  { text: "2. Gains concentrate among the disadvantaged: ", options: { bold: true } },
  { text: "the Q1 premium (28%) is 3.5x the Q4 effect (8%).", options: { breakLine: true } },
  { text: "3. Cognitive skills drive the pathway: ", options: { bold: true } },
  { text: "effects operate through age-8 skills rather than schooling years.", options: {} }
], {
  x: MARGIN, y: 1.0, w: 9.0, h: 3.4,
  fontSize: FONTS.body + 1, fontFace: FONTS.face, color: "FFFFFF",
  paraSpaceAfter: 20, isTextBox: true
});

// Contact + link
slide.addText("jane.smith@university.edu  |  Working paper: bit.ly/smith2025", {
  x: MARGIN, y: 4.85, w: 7.4, h: 0.4,
  fontSize: 14, fontFace: FONTS.face, color: "A0BBDD",
  align: "left", isTextBox: true
});

// Optional QR code (add as image)
// slide.addImage({ path: "qr_preprint.png", x: 8.5, y: 4.5, w: 0.9, h: 0.9, altText: "QR code to preprint" });
```

---

## 8. Section Divider (for decks > 15 slides)

**Purpose:** Orient the audience at the start of each major section.

```javascript
slide.background = { color: "1A3A5C" };

slide.addText("Part 2", {
  x: MARGIN, y: 1.85, w: 9.0, h: 0.4,
  fontSize: 16, fontFace: FONTS.face, color: "7BAFD4",
  align: "left", isTextBox: true
});

slide.addText("Empirical Strategy", {
  x: MARGIN, y: 2.25, w: 9.0, h: 1.0,
  fontSize: 36, fontFace: FONTS.face, color: "FFFFFF",
  bold: true, align: "left", isTextBox: true
});
```

---

## 9. Breadcrumb Indicator (optional, for long talks)

A light text navigation line showing the current section for talks > 15 minutes (keeps clean whitespace without adding a full-width decorative banner bar):

```javascript
const sections = ["Motivation", "Data", "Strategy", "Results", "Discussion"];
const currentSection = "Results";

const sectionW = 9.0 / sections.length;
sections.forEach((section, i) => {
  const isActive = section === currentSection;
  slide.addText(section, {
    x: MARGIN + i * sectionW, y: 0.08, w: sectionW, h: 0.24,
    fontSize: 10, fontFace: FONTS.face,
    color: isActive ? COLORS.accent : COLORS.muted,
    bold: isActive, align: "center", valign: "middle", isTextBox: true
  });
});

// Shift slide title y down slightly (e.g. y: 0.42) so nothing collides with the breadcrumb
```

---

## 10. References Slide

**Purpose:** Complete citations for all sources cited in the deck. Required before any appendix slides.

```javascript
slide.background = { color: COLORS.bg };

slide.addText("References", {
  x: MARGIN, y: 0.25, w: 9.0, h: 0.5,
  fontSize: 24, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, margin: 0, isTextBox: true
});

const refs = [
  "Cunha, F. & Heckman, J.J. (2007). The Technology of Skill Formation. American Economic Review, 97(2), 31-47.",
  "Heckman, J.J., Moon, S.H., Pinto, R., Savelyev, P.A., & Yavitz, A. (2013). The Rate of Return to the HighScope Perry Preschool Program. Journal of Public Economics, 94(1), 114-128.",
  "Smith, J. & Doe, J. (2025). Long-Run Returns to Early Childhood Intervention: Evidence from a Randomized Trial. Working paper."
];

const refItems = refs.map((r, i) => ({
  text: r,
  options: i < refs.length - 1 ? { breakLine: true } : {}
}));

slide.addText(refItems, {
  x: MARGIN, y: 0.9, w: 9.0, h: 4.3,
  fontSize: 13, fontFace: FONTS.face, color: COLORS.body,
  paraSpaceAfter: 10, isTextBox: true
});
```

---

## 11. Appendix Slide

**Purpose:** Pre-built Q&A answer slides, clearly labeled for fast navigation.

```javascript
slide.addText("Appendix B: Robustness Checks", {
  x: MARGIN, y: 0.2, w: 9.0, h: 0.35,
  fontSize: 14, fontFace: FONTS.face, color: COLORS.muted,
  italic: true, margin: 0, isTextBox: true
});

// Action title still required on appendix slides
slide.addText("Earnings effect is stable across bandwidth choices and polynomial specifications", {
  x: MARGIN, y: 0.58, w: 9.0, h: 0.75,
  fontSize: FONTS.title - 2, fontFace: FONTS.face, color: COLORS.primary,
  bold: true, isTextBox: true
});
```

---

## Quick Checks Before Delivery

```
[ ] Title slide: statement/question title, author, affiliation, venue, date
[ ] Every content slide: action title (complete sentence stating takeaway, no period)
[ ] Ghost deck test: titles alone tell the complete argument
[ ] Results slides: one exhibit each, key finding annotated on the chart
[ ] Every borrowed figure/data point: in-slide citation
[ ] References slide: complete, consistently formatted, placed before appendix
[ ] Conclusions slide: last main slide, stays on screen during Q&A
[ ] Contact info / QR code on conclusions or final main slide
[ ] Body text >= 20 pt throughout, <= ~40 words per content slide
[ ] Appendix slides labeled with pre-built Q&A answers
[ ] QA scripts pass: slide_text.py, validate.py, and soffice.py + pdftoppm visual inspection
```
