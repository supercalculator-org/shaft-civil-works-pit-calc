[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.6316 到 5.1578：井道預埋鋼板 4 組引數，把「臨界區」直接打成了超限

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**四組可復現引數、一個控制比值、零緩衝帶——safe 與 warning 之間只隔一次荷載調整。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Construction & Civil / 建筑与土木 (`CO`) |
| 二級子類 | Masonry & Timber / 砌体与木结构 (`CO-04`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00861` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> N_load 從 60 kN 升到 490 kN，governing_ratio 同步從 0.6316 線性抬升到 5.1578（+716.62%，8.17 倍）；而標註為「warning 臨界區」的第二組實測已是 2.2105，達到允許限值 1.0 的 2.21 倍。

### 完整報告中的高頻問題

- **為什麼第二組標著「warning 臨界區」，結果卻判定為 critical？**
- **0.6316 到 5.1578 的抬升主要來自哪個輸入？**
- **第 3、4 組的結果能否直接用於設計取值？**
- **如果想單獨看砌體本體引數，應該用哪個計算器？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
| --- | --- | --- | ---: | --- | --- |
| `e11-elevator_safety-05-005--co-3831` | `s_beam` | number | 3 | m | m, mm, ft |
| `e11-elevator_safety-05-005--co-3831` | `h_wall` | number | 0.24 | m | m, mm |
| `e11-elevator_safety-05-005--co-3831` | `a_plate` | number | 300 | mm | mm, m |
| `e11-elevator_safety-05-005--co-3831` | `b_plate` | number | 300 | mm | mm, m |
| `e11-elevator_safety-05-005--co-3831` | `t_plate` | number | 10 | mm | mm, m |
| `e11-elevator_safety-05-005--co-3831` | `f_c` | number | 1.5 | MPa | MPa, kPa, Pa |
| `e11-elevator_safety-05-005--co-3831` | `N_load` | number | 50 | kN | kN, N, tf |
| `e11-elevator_safety-05-005--co-3831` | `f_y` | number | 210 | MPa | MPa, kPa |
| `e11-elevator_safety-05-005--co-3831` | `d_anchor` | number | 12 | mm | mm, m |
| `e11-elevator_safety-05-005--co-3831` | `n_anchor` | number | 4 | empty | empty |
| `e11-elevator_safety-05-005--co-3831` | `phi` | number | 0.85 | empty | empty |
| `e11-elevator_safety-05-005--co-3831` | `mu1` | number | 1 | empty | empty |
| `e11-elevator_safety-05-005--co-3831` | `mu2` | number | 1 | empty | empty |
| `e11-elevator_safety-05-005--co-3831` | `beta_allow` | number | 24 | empty | empty |
| `co-04-015--co-1254` | `wall_thickness` | number | 240 | mm | mm, cm, m, in |
| `co-04-015--co-1254` | `effective_height` | number | 3000 | mm | mm, cm, m, in, ft |
| `co-04-015--co-1254` | `wall_length` | number | 4000 | mm | mm, cm, m, in, ft |
| `co-04-015--co-1254` | `eccentricity` | number | 0 | mm | mm, cm, m, in |
| `co-04-015--co-1254` | `axial_force` | number | 60 | kN | kN, N, tf, lbf, kip |
| `co-04-015--co-1254` | `masonry_strength` | number | 1.83 | MPa | MPa, N/mm2, kPa, psi, ksi |
| `co-04-015--co-1254` | `mortar_grade` | select | M5 | empty | - |
| `co-04-015--co-1254` | `opening_ratio` | number | 0 | empty | - |
| `co-04-015--co-1254` | `allowable_ratio_beta` | number | 26 | empty | - |

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
| --- | --- | --- | ---: | :---: |
| `e11-elevator_safety-05-005--co-3831` | `beta_actual` | — | 3 |  |
| `e11-elevator_safety-05-005--co-3831` | `beta_limit` | — | 3 |  |
| `e11-elevator_safety-05-005--co-3831` | `beta_ratio` | — | 4 |  |
| `e11-elevator_safety-05-005--co-3831` | `A_plate` | mm² | 1 |  |
| `e11-elevator_safety-05-005--co-3831` | `N_capacity` | kN | 3 |  |
| `e11-elevator_safety-05-005--co-3831` | `N_ratio` | — | 4 |  |
| `e11-elevator_safety-05-005--co-3831` | `A_s` | mm² | 2 |  |
| `e11-elevator_safety-05-005--co-3831` | `N_anchor` | kN | 3 |  |
| `e11-elevator_safety-05-005--co-3831` | `anchor_ratio` | — | 4 |  |
| `e11-elevator_safety-05-005--co-3831` | `s_max` | m | 3 |  |
| `e11-elevator_safety-05-005--co-3831` | `governing_ratio` | — | 4 | ✓ |
| `co-04-015--co-1254` | `axial_capacity_kN` | kN | 3 | ✓ |
| `co-04-015--co-1254` | `load_ratio` | empty | 3 |  |
| `co-04-015--co-1254` | `slenderness_ratio` | empty | 3 |  |
| `co-04-015--co-1254` | `allowable_slenderness_ratio` | empty | 3 |  |
| `co-04-015--co-1254` | `slenderness_utilization` | empty | 3 |  |
| `co-04-015--co-1254` | `stability_coefficient` | empty | 4 |  |
| `co-04-015--co-1254` | `stability_coefficient_0` | empty | 4 |  |
| `co-04-015--co-1254` | `area_mm2` | mm² | 1 |  |
| `co-04-015--co-1254` | `capacity_margin` | empty | 3 |  |
| `co-04-015--co-1254` | `mu1` | empty | 3 |  |
| `co-04-015--co-1254` | `mu2` | empty | 3 |  |
| `co-04-015--co-1254` | `eccentricity_ratio` | empty | 3 |  |
| `co-04-015--co-1254` | `status_code` | empty | 0 |  |

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e11-elevator_safety-05-005--co-3831` | `s = s_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `h = h_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `A = a × b` |
| `e11-elevator_safety-05-005--co-3831` | `β = s / h` |
| `co-04-015--co-1254` | — |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[井道土建與頂層底坑 · 預埋鋼板 · 圈樑間距 m 計算器](https://www.supercalculator.top/zh-tw/calc/e11-elevator_safety-05-005--co-3831)** — `CO-3831` / `e11-elevator_safety-05-005--co-3831`
  - 輸入參數: s_beam (m), h_wall (m), a_plate (mm), b_plate (mm), t_plate (mm), f_c (MPa), N_load (kN), f_y (MPa), d_anchor (mm), n_anchor (empty), phi (empty), mu1 (empty), mu2 (empty), beta_allow (empty)
  - 輸出結果: beta_actual (—), beta_limit (—), beta_ratio (—), A_plate (mm²), N_capacity (kN), N_ratio (—), A_s (mm²), N_anchor (kN), anchor_ratio (—), s_max (m), governing_ratio (—)
  - 標準依據: `EXT11-GB50310` · 原始碼: `src/e11-elevator_safety-05-005--co-3831.js`, `src/e11-elevator_safety-05-005--co-3831.py`
- **[自承重牆 · 砌塊強度校核計算器](https://www.supercalculator.top/zh-tw/calc/co-04-015--co-1254)** — `CO-1254` / `co-04-015--co-1254`
  - 輸入參數: wall_thickness (mm), effective_height (mm), wall_length (mm), eccentricity (mm), axial_force (kN), masonry_strength (MPa), mortar_grade (empty), opening_ratio (empty), allowable_ratio_beta (empty)
  - 輸出結果: axial_capacity_kN (kN), load_ratio (empty), slenderness_ratio (empty), allowable_slenderness_ratio (empty), slenderness_utilization (empty), stability_coefficient (empty), stability_coefficient_0 (empty), area_mm2 (mm²), capacity_margin (empty), mu1 (empty), mu2 (empty), eccentricity_ratio (empty), status_code (empty)
  - 標準依據: `REF-CO-04` · 原始碼: `src/co-04-015--co-1254.js`, `src/co-04-015--co-1254.py`

## 儲存庫結構

```text
0-6316-to-5-1578-in-one-parameter-step-the-warning-tier-is-already-over-limit/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/zh-tw/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e11-elevator_safety-05-005--co-3831.js"); console.log(calculate({"s_beam":3,"h_wall":0.24,"a_plate":300,"b_plate":300,"t_plate":10,"f_c":1.5,"N_load":50,"f_y":210,"d_anchor":12,"n_anchor":4,"phi":0.85,"mu1":1,"mu2":1,"beta_allow":24}, {"s_beam":"m","h_wall":"m","a_plate":"mm","b_plate":"mm","t_plate":"mm","f_c":"MPa","N_load":"kN","f_y":"MPa","d_anchor":"mm","n_anchor":"empty","phi":"empty","mu1":"empty","mu2":"empty","beta_allow":"empty"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-05-005--co-3831.py'); print(m['calculate']({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
