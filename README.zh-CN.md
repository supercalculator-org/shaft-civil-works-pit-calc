[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0.6316 到 5.1578：井道预埋钢板 4 组参数，把「临界区」直接打成了超限

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**四组可复现参数、一个控制比值、零缓冲带——safe 与 warning 之间只隔一次荷载调整。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Construction & Civil / 建筑与土木 (`CO`) |
| 二级子类 | Masonry & Timber / 砌体与木结构 (`CO-04`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-00861` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> N_load 从 60 kN 升到 490 kN，governing_ratio 同步从 0.6316 线性抬升到 5.1578（+716.62%，8.17 倍）；而标注为「warning 临界区」的第二组实测已是 2.2105，达到允许限值 1.0 的 2.21 倍。

### 完整报告中的高频问题

- **为什么第二组标着「warning 临界区」，结果却判定为 critical？**
- **0.6316 到 5.1578 的抬升主要来自哪个输入？**
- **第 3、4 组的结果能否直接用于设计取值？**
- **如果想单独看砌体本体参数，应该用哪个计算器？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e11-elevator_safety-05-005--co-3831` | `s = s_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `h = h_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `A = a × b` |
| `e11-elevator_safety-05-005--co-3831` | `β = s / h` |
| `co-04-015--co-1254` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[井道土建与顶层底坑 · 预埋钢板 · 圈梁间距 m 计算器](https://www.supercalculator.top/zh-cn/calc/e11-elevator_safety-05-005--co-3831)** — `CO-3831` / `e11-elevator_safety-05-005--co-3831`
  - 输入参数: s_beam (m), h_wall (m), a_plate (mm), b_plate (mm), t_plate (mm), f_c (MPa), N_load (kN), f_y (MPa), d_anchor (mm), n_anchor (empty), phi (empty), mu1 (empty), mu2 (empty), beta_allow (empty)
  - 输出结果: beta_actual (—), beta_limit (—), beta_ratio (—), A_plate (mm²), N_capacity (kN), N_ratio (—), A_s (mm²), N_anchor (kN), anchor_ratio (—), s_max (m), governing_ratio (—)
  - 标准依据: `EXT11-GB50310` · 源码: `src/e11-elevator_safety-05-005--co-3831.js`, `src/e11-elevator_safety-05-005--co-3831.py`
- **[自承重墙 · 砌块强度校核计算器](https://www.supercalculator.top/zh-cn/calc/co-04-015--co-1254)** — `CO-1254` / `co-04-015--co-1254`
  - 输入参数: wall_thickness (mm), effective_height (mm), wall_length (mm), eccentricity (mm), axial_force (kN), masonry_strength (MPa), mortar_grade (empty), opening_ratio (empty), allowable_ratio_beta (empty)
  - 输出结果: axial_capacity_kN (kN), load_ratio (empty), slenderness_ratio (empty), allowable_slenderness_ratio (empty), slenderness_utilization (empty), stability_coefficient (empty), stability_coefficient_0 (empty), area_mm2 (mm²), capacity_margin (empty), mu1 (empty), mu2 (empty), eccentricity_ratio (empty), status_code (empty)
  - 标准依据: `REF-CO-04` · 源码: `src/co-04-015--co-1254.js`, `src/co-04-015--co-1254.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/zh-cn/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e11-elevator_safety-05-005--co-3831.js"); console.log(calculate({"s_beam":3,"h_wall":0.24,"a_plate":300,"b_plate":300,"t_plate":10,"f_c":1.5,"N_load":50,"f_y":210,"d_anchor":12,"n_anchor":4,"phi":0.85,"mu1":1,"mu2":1,"beta_allow":24}, {"s_beam":"m","h_wall":"m","a_plate":"mm","b_plate":"mm","t_plate":"mm","f_c":"MPa","N_load":"kN","f_y":"MPa","d_anchor":"mm","n_anchor":"empty","phi":"empty","mu1":"empty","mu2":"empty","beta_allow":"empty"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-05-005--co-3831.py'); print(m['calculate']({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
