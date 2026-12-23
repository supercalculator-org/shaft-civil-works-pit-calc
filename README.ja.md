[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0.6316 → 5.1578：昇降路の埋込鋼板、4組の実測で「臨界区」がすでに超過判定に

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**再現可能な4組、支配比率は一つ、緩衝帯はゼロ。safe と warning の間はパラメータ1回分の差しかない。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Construction & Civil / 建筑与土木 (`CO`) |
| サブカテゴリ | Masonry & Timber / 砌体与木结构 (`CO-04`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00861` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> N_load を 60 kN から 490 kN へ上げると、governing_ratio は 0.6316 から 5.1578 へ直線的に上昇（+716.62%、8.17倍）。「warning 臨界区」と表示された2組目はすでに 2.2105 で、許容限界 1.0 の 2.21倍に達しています。

### 本レポートで回答するよくある質問

- **「warning 臨界区」と表示された2組目が critical 判定になるのはなぜですか？**
- **0.6316 から 5.1578 への上昇は主にどの入力に由来しますか？**
- **第3組・第4組の結果をそのまま設計値に使えますか？**
- **砌体本体のパラメータだけを見たい場合はどの計算機を使いますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e11-elevator_safety-05-005--co-3831` | `s = s_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `h = h_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `A = a × b` |
| `e11-elevator_safety-05-005--co-3831` | `β = s / h` |
| `co-04-015--co-1254` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[昇降路土工事・最上階ピット — 埋込鋼板／圈梁間隔 m 計算機](https://www.supercalculator.top/ja/calc/e11-elevator_safety-05-005--co-3831)** — `CO-3831` / `e11-elevator_safety-05-005--co-3831`
  - 入力パラメータ: s_beam (m), h_wall (m), a_plate (mm), b_plate (mm), t_plate (mm), f_c (MPa), N_load (kN), f_y (MPa), d_anchor (mm), n_anchor (empty), phi (empty), mu1 (empty), mu2 (empty), beta_allow (empty)
  - 出力結果: beta_actual (—), beta_limit (—), beta_ratio (—), A_plate (mm²), N_capacity (kN), N_ratio (—), A_s (mm²), N_anchor (kN), anchor_ratio (—), s_max (m), governing_ratio (—)
  - 準拠規格: `EXT11-GB50310` · ソース: `src/e11-elevator_safety-05-005--co-3831.js`, `src/e11-elevator_safety-05-005--co-3831.py`
- **[自承重壁・ブロック強度検定計算機](https://www.supercalculator.top/ja/calc/co-04-015--co-1254)** — `CO-1254` / `co-04-015--co-1254`
  - 入力パラメータ: wall_thickness (mm), effective_height (mm), wall_length (mm), eccentricity (mm), axial_force (kN), masonry_strength (MPa), mortar_grade (empty), opening_ratio (empty), allowable_ratio_beta (empty)
  - 出力結果: axial_capacity_kN (kN), load_ratio (empty), slenderness_ratio (empty), allowable_slenderness_ratio (empty), slenderness_utilization (empty), stability_coefficient (empty), stability_coefficient_0 (empty), area_mm2 (mm²), capacity_margin (empty), mu1 (empty), mu2 (empty), eccentricity_ratio (empty), status_code (empty)
  - 準拠規格: `REF-CO-04` · ソース: `src/co-04-015--co-1254.js`, `src/co-04-015--co-1254.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/ja/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e11-elevator_safety-05-005--co-3831.js"); console.log(calculate({"s_beam":3,"h_wall":0.24,"a_plate":300,"b_plate":300,"t_plate":10,"f_c":1.5,"N_load":50,"f_y":210,"d_anchor":12,"n_anchor":4,"phi":0.85,"mu1":1,"mu2":1,"beta_allow":24}, {"s_beam":"m","h_wall":"m","a_plate":"mm","b_plate":"mm","t_plate":"mm","f_c":"MPa","N_load":"kN","f_y":"MPa","d_anchor":"mm","n_anchor":"empty","phi":"empty","mu1":"empty","mu2":"empty","beta_allow":"empty"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-05-005--co-3831.py'); print(m['calculate']({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
