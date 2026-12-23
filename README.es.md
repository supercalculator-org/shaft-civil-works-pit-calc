[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0,6316 a 5,1578 en un solo paso de parámetro: el nivel «warning» ya está fuera de límite

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-04-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Cuatro conjuntos reproducibles, un ratio de control, cero zona de amortiguación real.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Construction & Civil / 建筑与土木 (`CO`) |
| Subcategoría | Masonry & Timber / 砌体与木结构 (`CO-04`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-00861` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> Subir N_load de 60 kN a 490 kN lleva governing_ratio de 0,6316 a 5,1578 (+716,62 %, 8,17×) de forma estrictamente lineal. El conjunto etiquetado «warning» ya devuelve 2,2105, es decir 2,21× el límite admisible de 1,0.

### Preguntas respondidas en el informe completo

- **¿Por qué el conjunto etiquetado «warning» ya sale como critical?**
- **¿Qué entrada explica el salto de 0,6316 a 5,1578?**
- **¿Se pueden usar los resultados de los conjuntos 3 y 4 como valores de proyecto?**
- **¿Qué calculadora abrir para revisar la mampostería por separado?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `e11-elevator_safety-05-005--co-3831` | `s = s_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `h = h_in × k_unit` |
| `e11-elevator_safety-05-005--co-3831` | `A = a × b` |
| `e11-elevator_safety-05-005--co-3831` | `β = s / h` |
| `co-04-015--co-1254` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Obra civil del hueco y foso superior — Placa embebida / Separación de vigas de arriostramiento (m)](https://www.supercalculator.top/es/calc/e11-elevator_safety-05-005--co-3831)** — `CO-3831` / `e11-elevator_safety-05-005--co-3831`
  - Entradas: s_beam (m), h_wall (m), a_plate (mm), b_plate (mm), t_plate (mm), f_c (MPa), N_load (kN), f_y (MPa), d_anchor (mm), n_anchor (empty), phi (empty), mu1 (empty), mu2 (empty), beta_allow (empty)
  - Salidas: beta_actual (—), beta_limit (—), beta_ratio (—), A_plate (mm²), N_capacity (kN), N_ratio (—), A_s (mm²), N_anchor (kN), anchor_ratio (—), s_max (m), governing_ratio (—)
  - Referencia normativa: `EXT11-GB50310` · Código fuente: `src/e11-elevator_safety-05-005--co-3831.js`, `src/e11-elevator_safety-05-005--co-3831.py`
- **[Calculadora de verificación de muro autorresistente · resistencia de bloques](https://www.supercalculator.top/es/calc/co-04-015--co-1254)** — `CO-1254` / `co-04-015--co-1254`
  - Entradas: wall_thickness (mm), effective_height (mm), wall_length (mm), eccentricity (mm), axial_force (kN), masonry_strength (MPa), mortar_grade (empty), opening_ratio (empty), allowable_ratio_beta (empty)
  - Salidas: axial_capacity_kN (kN), load_ratio (empty), slenderness_ratio (empty), allowable_slenderness_ratio (empty), slenderness_utilization (empty), stability_coefficient (empty), stability_coefficient_0 (empty), area_mm2 (mm²), capacity_margin (empty), mu1 (empty), mu2 (empty), eccentricity_ratio (empty), status_code (empty)
  - Referencia normativa: `REF-CO-04` · Código fuente: `src/co-04-015--co-1254.js`, `src/co-04-015--co-1254.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/es/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/e11-elevator_safety-05-005--co-3831.js"); console.log(calculate({"s_beam":3,"h_wall":0.24,"a_plate":300,"b_plate":300,"t_plate":10,"f_c":1.5,"N_load":50,"f_y":210,"d_anchor":12,"n_anchor":4,"phi":0.85,"mu1":1,"mu2":1,"beta_allow":24}, {"s_beam":"m","h_wall":"m","a_plate":"mm","b_plate":"mm","t_plate":"mm","f_c":"MPa","N_load":"kN","f_y":"MPa","d_anchor":"mm","n_anchor":"empty","phi":"empty","mu1":"empty","mu2":"empty","beta_allow":"empty"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/e11-elevator_safety-05-005--co-3831.py'); print(m['calculate']({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
