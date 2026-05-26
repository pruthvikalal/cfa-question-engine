# Visual Schema Reference — 7 Structured JSON Types

Every feedback visual must be valid JSON matching the schema for its declared type. The frontend renders these consistently. Invalid JSON or missing required fields trigger automatic rejection (V9).

---

## 1. formula_breakdown

Best for: Calculation items — step-by-step formula substitution with highlighted error step.

**Required fields:** `formula`, `steps` (array), each step has `label` and `expression`. Optional: `highlight_step` (index), `note`.

```json
{
  "formula": "PV = FV / (1 + r)^n",
  "steps": [
    {"label": "Identify variables", "expression": "FV = 10000, r = 0.06, n = 5"},
    {"label": "Substitute", "expression": "PV = 10000 / (1.06)^5"},
    {"label": "Compute denominator", "expression": "(1.06)^5 = 1.3382"},
    {"label": "Divide", "expression": "PV = 10000 / 1.3382 = 7472.58"}
  ],
  "highlight_step": 2,
  "note": "The student's error occurred at step 2 — using (1 + r x n) instead of (1 + r)^n."
}
```

## 2. decision_diagram

Best for: Method selection — branching logic (z vs t test, which mean type, etc.).

**Required fields:** `nodes` (array of {id, label, type}), `edges` (array of {from, to, label}). Optional: `highlight_path` (array of node ids), `note`.

Node types: `decision`, `outcome`.

```json
{
  "nodes": [
    {"id": "start", "label": "Is population sigma known?", "type": "decision"},
    {"id": "yes_sigma", "label": "Use z-test", "type": "outcome"},
    {"id": "no_sigma", "label": "Is n >= 30?", "type": "decision"},
    {"id": "large_n", "label": "Use z-test (CLT applies)", "type": "outcome"},
    {"id": "small_n", "label": "Use t-test (df = n-1)", "type": "outcome"}
  ],
  "edges": [
    {"from": "start", "to": "yes_sigma", "label": "Yes"},
    {"from": "start", "to": "no_sigma", "label": "No"},
    {"from": "no_sigma", "to": "large_n", "label": "Yes"},
    {"from": "no_sigma", "to": "small_n", "label": "No"}
  ],
  "highlight_path": ["start", "no_sigma", "small_n"],
  "note": "Correct path highlighted. The student followed the 'Yes' branch at the first node."
}
```

## 3. worked_timeline

Best for: TVM, cash flow timing, bond pricing, annuity problems.

**Required fields:** `axis_label`, `points` (array of {position, label, value, type}). Optional: `arrows` (array of {from, to, label}), `result`.

Point types: `unknown`, `cashflow`, `value`.

```json
{
  "axis_label": "Time (years)",
  "points": [
    {"position": 0, "label": "Today", "value": "PV = ?", "type": "unknown"},
    {"position": 1, "label": "Year 1", "value": "CF = 500", "type": "cashflow"},
    {"position": 2, "label": "Year 2", "value": "CF = 500", "type": "cashflow"},
    {"position": 3, "label": "Year 3", "value": "CF = 500 + 10000", "type": "cashflow"}
  ],
  "arrows": [
    {"from": 1, "to": 0, "label": "/ 1.06^1"},
    {"from": 2, "to": 0, "label": "/ 1.06^2"},
    {"from": 3, "to": 0, "label": "/ 1.06^3"}
  ],
  "result": "PV = 471.70 + 445.00 + 8811.34 = 9728.04"
}
```

## 4. annotated_exhibit

Best for: When the stem already has an exhibit that can be annotated to show the solution path.

**Required fields:** `base_exhibit_ref`, `annotations` (array of {target, label, style}).

Styles: `highlight_green`, `highlight_red`, `callout`, `strikethrough`.

```json
{
  "base_exhibit_ref": "stem_exhibit",
  "annotations": [
    {"target": "cell_B3", "label": "Correct value to use", "style": "highlight_green"},
    {"target": "cell_B5", "label": "Student likely used this (wrong row)", "style": "highlight_red"},
    {"target": "header_row", "label": "Note: rates are quarterly, not annual", "style": "callout"}
  ]
}
```

## 5. comparison_panel

Best for: Showing correct approach vs. common mistake side by side.

**Required fields:** `left_title`, `right_title`, `rows` (array of {left, right}). Optional: `verdict`.

```json
{
  "left_title": "Correct approach",
  "right_title": "Common mistake",
  "rows": [
    {"left": "Use geometric mean for compound returns", "right": "Use arithmetic mean"},
    {"left": "(1.10 x 0.95 x 1.08)^(1/3) - 1", "right": "(10% + (-5%) + 8%) / 3"},
    {"left": "= 4.17%", "right": "= 4.33%"}
  ],
  "verdict": "The arithmetic mean overstates compound growth by 0.16%."
}
```

## 6. number_line

Best for: Hypothesis testing — critical values, test statistics, rejection regions.

**Required fields:** `min`, `max`, `axis_label`, `markers` (array of {position, label, style}). Optional: `regions` (array of {from, to, label, style}), `note`.

Marker styles: `critical`, `result`, `reference`.
Region styles: `shaded`, `rejection`, `acceptance`.

```json
{
  "min": -3, "max": 3,
  "axis_label": "Standard deviations",
  "markers": [
    {"position": -1.96, "label": "-z_0.025", "style": "critical"},
    {"position": 1.96, "label": "+z_0.025", "style": "critical"},
    {"position": 2.15, "label": "Test statistic", "style": "result"}
  ],
  "regions": [
    {"from": -3, "to": -1.96, "label": "Reject", "style": "shaded"},
    {"from": 1.96, "to": 3, "label": "Reject", "style": "shaded"}
  ],
  "note": "Test statistic falls in the rejection region -> reject H0."
}
```

## 7. distribution_curve

Best for: Distribution shape, tail areas, test statistics on distribution overlay.

**Required fields:** `distribution`, `parameters`, `markers` (array of {position, label, style}). Optional: `shaded_regions` (array of {from, to, label, style}).

Distribution types: `normal`, `t`, `chi_square`, `f`.

```json
{
  "distribution": "normal",
  "parameters": {"mean": 0, "sd": 1},
  "markers": [
    {"position": 1.645, "label": "Critical value", "style": "dashed_line"},
    {"position": 2.10, "label": "Test stat = 2.10", "style": "solid_line"}
  ],
  "shaded_regions": [
    {"from": 1.645, "to": "inf", "label": "alpha = 0.05", "style": "rejection"}
  ]
}
```

---

## Validation Rule (V9)

Every `feedback_visual_data` field is validated against the schema for its declared `feedback_visual_type`:
- JSON must parse without errors
- All required fields must be present
- Field types must match (arrays are arrays, numbers are numbers)
- Node/edge references in decision_diagram must be internally consistent (no orphan edges)
- Step references in formula_breakdown must be sequential

Invalid JSON or schema mismatch = automatic reject.
