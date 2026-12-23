---
name: 0-6316-to-5-1578-in-one-parameter-step-the-warning-tier-is-already-over-limit
description: 'Data comparison report: 0.6316 to 5.1578 in One Parameter Step: the ''Warning'' Tier Is Already Over the Limit. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0.6316 to 5.1578 in One Parameter Step: the ''Warning'' Tier Is Already Over the Limit'
  - 'hoistway civil works'
  - 'embedded steel plate'
  - 'ring beam spacing'
  - 'elevator safety'
  - 'masonry and timber'
  - 'e11-elevator_safety-05-005--co-3831'
  - 'co-04-015--co-1254'
---

# 0.6316 to 5.1578 in One Parameter Step: the 'Warning' Tier Is Already Over the Limit

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Four reproducible parameter sets, one governing ratio, zero real early-warning buffer.

Domain: **Construction & Civil / 建筑与土木** (`CO`), sub-category `CO-04` (Masonry & Timber). Article `TRD-00861`, key `co-04-threshold-governing-ratio-elevator-hoistway-3831`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `CO-3831` — Shaft Civil Works & Pit Headroom — Embedded Steel Plate / Ring Beam Spacing (m) Calculator

- Slug: `e11-elevator_safety-05-005--co-3831` · Site: https://www.supercalculator.top/calc/e11-elevator_safety-05-005--co-3831 · Standard: `EXT11-GB50310`
- Source: `src/e11-elevator_safety-05-005--co-3831.js` / `src/e11-elevator_safety-05-005--co-3831.py`
- Inputs:
  - `s_beam` (number, default `3`, unit `m`, allowed: m / mm / ft)
  - `h_wall` (number, default `0.24`, unit `m`, allowed: m / mm)
  - `a_plate` (number, default `300`, unit `mm`, allowed: mm / m)
  - `b_plate` (number, default `300`, unit `mm`, allowed: mm / m)
  - `t_plate` (number, default `10`, unit `mm`, allowed: mm / m)
  - `f_c` (number, default `1.5`, unit `MPa`, allowed: MPa / kPa / Pa)
  - `N_load` (number, default `50`, unit `kN`, allowed: kN / N / tf)
  - `f_y` (number, default `210`, unit `MPa`, allowed: MPa / kPa)
  - `d_anchor` (number, default `12`, unit `mm`, allowed: mm / m)
  - `n_anchor` (number, default `4`, unit `empty`, allowed: empty)
  - `phi` (number, default `0.85`, unit `empty`, allowed: empty)
  - `mu1` (number, default `1`, unit `empty`, allowed: empty)
  - `mu2` (number, default `1`, unit `empty`, allowed: empty)
  - `beta_allow` (number, default `24`, unit `empty`, allowed: empty)
- Outputs:
  - `beta_actual` (unit `—`, precision 3)
  - `beta_limit` (unit `—`, precision 3)
  - `beta_ratio` (unit `—`, precision 4)
  - `A_plate` (unit `mm²`, precision 1)
  - `N_capacity` (unit `kN`, precision 3)
  - `N_ratio` (unit `—`, precision 4)
  - `A_s` (unit `mm²`, precision 2)
  - `N_anchor` (unit `kN`, precision 3)
  - `anchor_ratio` (unit `—`, precision 4)
  - `s_max` (unit `m`, precision 3)
  - `governing_ratio` (unit `—`, precision 4, PRIMARY)
- Formulas:
  - `s = s_in × k_unit`
  - `h = h_in × k_unit`
  - `A = a × b`
  - `β = s / h`

### `CO-1254` — Self-Supporting Wall · Block Strength Verification Calculator

- Slug: `co-04-015--co-1254` · Site: https://www.supercalculator.top/calc/co-04-015--co-1254 · Standard: `REF-CO-04`
- Source: `src/co-04-015--co-1254.js` / `src/co-04-015--co-1254.py`
- Inputs:
  - `wall_thickness` (number, default `240`, unit `mm`, allowed: mm / cm / m / in)
  - `effective_height` (number, default `3000`, unit `mm`, allowed: mm / cm / m / in / ft)
  - `wall_length` (number, default `4000`, unit `mm`, allowed: mm / cm / m / in / ft)
  - `eccentricity` (number, default `0`, unit `mm`, allowed: mm / cm / m / in)
  - `axial_force` (number, default `60`, unit `kN`, allowed: kN / N / tf / lbf / kip)
  - `masonry_strength` (number, default `1.83`, unit `MPa`, allowed: MPa / N/mm2 / kPa / psi / ksi)
  - `mortar_grade` (select, default `M5`, unit `empty`, allowed: -)
  - `opening_ratio` (number, default `0`, unit `empty`, allowed: -)
  - `allowable_ratio_beta` (number, default `26`, unit `empty`, allowed: -)
- Outputs:
  - `axial_capacity_kN` (unit `kN`, precision 3, PRIMARY)
  - `load_ratio` (unit `empty`, precision 3)
  - `slenderness_ratio` (unit `empty`, precision 3)
  - `allowable_slenderness_ratio` (unit `empty`, precision 3)
  - `slenderness_utilization` (unit `empty`, precision 3)
  - `stability_coefficient` (unit `empty`, precision 4)
  - `stability_coefficient_0` (unit `empty`, precision 4)
  - `area_mm2` (unit `mm²`, precision 1)
  - `capacity_margin` (unit `empty`, precision 3)
  - `mu1` (unit `empty`, precision 3)
  - `mu2` (unit `empty`, precision 3)
  - `eccentricity_ratio` (unit `empty`, precision 3)
  - `status_code` (unit `empty`, precision 0)

## When to use

- Answering quantitative questions in Construction & Civil / Masonry & Timber, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e11-elevator_safety-05-005--co-3831.js"); console.log(calculate({"s_beam":3,"h_wall":0.24,"a_plate":300,"b_plate":300,"t_plate":10,"f_c":1.5,"N_load":50,"f_y":210,"d_anchor":12,"n_anchor":4,"phi":0.85,"mu1":1,"mu2":1,"beta_allow":24}, {"s_beam":"m","h_wall":"m","a_plate":"mm","b_plate":"mm","t_plate":"mm","f_c":"MPa","N_load":"kN","f_y":"MPa","d_anchor":"mm","n_anchor":"empty","phi":"empty","mu1":"empty","mu2":"empty","beta_allow":"empty"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-05-005--co-3831.py'); print(m['calculate']({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
