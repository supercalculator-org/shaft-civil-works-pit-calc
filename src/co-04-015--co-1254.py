# Auto-exported from items_workspaces/CO-1254.json -> implementation.python_code
# Calculator CO-1254 | slug co-04-015--co-1254 | https://www.supercalculator.top/calc/co-04-015--co-1254
# Standard ref: REF-CO-04
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def _num(d, key, default):
    if not isinstance(d, dict):
        return float(default)
    v = d.get(key, default)
    if v is None or v == '':
        return float(default)
    try:
        x = float(v)
    except (TypeError, ValueError):
        return float(default)
    if not math.isfinite(x):
        return float(default)
    return x


def _fac(d, key, table):
    if not isinstance(d, dict):
        return 1.0
    k = d.get(key, None)
    if k is None:
        return 1.0
    s = str(k).strip()
    if s in table:
        return float(table[s])
    return 1.0


def _r(x, n=6):
    p = 10.0 ** n
    y = x * p
    if y >= 0:
        return math.floor(y + 0.5) / p
    return -math.floor(-y + 0.5) / p


def _fx(x, n=3):
    return format(_r(x, n), '.' + str(n) + 'f')


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    uu = units if isinstance(units, dict) else {}

    LEN = {'mm': 1.0, 'cm': 10.0, 'm': 1000.0, 'in': 25.4, 'ft': 304.8}
    FOR = {'kN': 1.0, 'N': 0.001, 'tf': 9.80665, 'lbf': 0.004448222, 'kip': 4.448222}
    STR = {'MPa': 1.0, 'N/mm2': 1.0, 'kPa': 0.001, 'psi': 0.006894757, 'ksi': 6.894757}

    h_raw = _num(inp, 'wall_thickness', 240.0) * _fac(uu, 'wall_thickness', LEN)
    h0_raw = _num(inp, 'effective_height', 3000.0) * _fac(uu, 'effective_height', LEN)
    l_raw = _num(inp, 'wall_length', 4000.0) * _fac(uu, 'wall_length', LEN)
    e_raw = _num(inp, 'eccentricity', 0.0) * _fac(uu, 'eccentricity', LEN)
    n_raw = _num(inp, 'axial_force', 60.0) * _fac(uu, 'axial_force', FOR)
    f_raw = _num(inp, 'masonry_strength', 1.83) * _fac(uu, 'masonry_strength', STR)

    h = min(max(h_raw, 50.0), 3000.0)
    h0 = min(max(h0_raw, 100.0), 30000.0)
    lw = min(max(l_raw, 200.0), 60000.0)
    e = max(e_raw, 0.0)
    nd = max(n_raw, 0.0)
    f = min(max(f_raw, 0.05), 60.0)
    open_ratio = min(max(_num(inp, 'opening_ratio', 0.0), 0.0), 0.75)
    beta_base = min(max(_num(inp, 'allowable_ratio_beta', 26.0), 6.0), 40.0)

    mortar = inp.get('mortar_grade', 'M5')
    if not isinstance(mortar, str) or len(mortar.strip()) == 0:
        mortar = 'M5'
    alpha_tbl = {'M10': 0.0015, 'M7.5': 0.0015, 'M5': 0.0015,
                 'M2.5': 0.002, 'M1': 0.003, 'M0.4': 0.0045}
    alpha = float(alpha_tbl.get(mortar, 0.0015))

    area = h * lw
    beta = h0 / h

    if h >= 240.0:
        mu1 = 1.2
    elif h <= 90.0:
        mu1 = 1.5
    else:
        mu1 = 1.2 + 0.3 * (240.0 - h) / 150.0

    mu2 = max(1.0 - 0.4 * open_ratio, 0.7)
    beta_allow_eff = mu1 * mu2 * beta_base

    phi0 = 1.0 / (1.0 + alpha * beta * beta)
    root = math.sqrt(max((1.0 / phi0 - 1.0) / 12.0, 0.0))
    e_ratio = e / h
    phi = 1.0 / (1.0 + 12.0 * math.pow(e_ratio + root, 2))

    nu = max(phi * f * area / 1000.0, 1e-9)
    load_ratio = nd / nu
    beta_util = beta / beta_allow_eff
    margin = (nu / nd - 1.0) if nd > 1e-9 else 999.0

    idx = 0
    if load_ratio > 1.0 or beta_util > 1.0 or e_ratio > 0.30:
        idx = 2
    elif load_ratio > 0.85 or beta_util > 0.90:
        idx = 1
    status = ['safe', 'warning', 'critical'][idx]

    steps = [
        {'step_no': 1, 'key': 'unit_normalization', 'formula': 'x_SI = x_input × k_unit',
         'substituted': 'h=' + _fx(h_raw, 1) + 'mm; H0=' + _fx(h0_raw, 1) + 'mm; L=' + _fx(l_raw, 1) + 'mm; f=' + _fx(f_raw, 3) + 'MPa; N=' + _fx(n_raw, 3) + 'kN',
         'value': _r(h, 3), 'unit': 'mm'},
        {'step_no': 2, 'key': 'section_area', 'formula': 'A = h × L',
         'substituted': _fx(h, 1) + ' × ' + _fx(lw, 1),
         'value': _r(area, 3), 'unit': 'mm²'},
        {'step_no': 3, 'key': 'slenderness_ratio', 'formula': 'β = H0 / h',
         'substituted': _fx(h0, 1) + ' / ' + _fx(h, 1),
         'value': _r(beta, 6), 'unit': '-'},
        {'step_no': 4, 'key': 'allowable_slenderness', 'formula': '[β]eff = μ1 × μ2 × [β]',
         'substituted': _fx(mu1, 3) + ' × ' + _fx(mu2, 3) + ' × ' + _fx(beta_base, 1),
         'value': _r(beta_allow_eff, 6), 'unit': '-'},
        {'step_no': 5, 'key': 'stability_coefficient', 'formula': 'φ0 = 1/(1+αβ²); φ = 1/(1+12[e/h+√((1/φ0-1)/12)]²)',
         'substituted': 'α=' + _fx(alpha, 4) + '; β=' + _fx(beta, 3) + '; e/h=' + _fx(e_ratio, 4),
         'value': _r(phi, 6), 'unit': '-'},
        {'step_no': 6, 'key': 'axial_capacity', 'formula': 'Nu = φ·f·A/1000',
         'substituted': _fx(phi, 4) + ' × ' + _fx(f, 3) + ' × ' + _fx(area, 1) + ' / 1000',
         'value': _r(nu, 3), 'unit': 'kN'},
        {'step_no': 7, 'key': 'load_ratio', 'formula': 'η = N / Nu',
         'substituted': _fx(nd, 3) + ' / ' + _fx(nu, 3),
         'value': _r(load_ratio, 6), 'unit': '-'}
    ]

    return {
        'outputs': {
            'axial_capacity_kN': _r(nu, 3),
            'load_ratio': _r(load_ratio, 6),
            'slenderness_ratio': _r(beta, 6),
            'allowable_slenderness_ratio': _r(beta_allow_eff, 6),
            'slenderness_utilization': _r(beta_util, 6),
            'stability_coefficient': _r(phi, 6),
            'stability_coefficient_0': _r(phi0, 6),
            'area_mm2': _r(area, 3),
            'capacity_margin': _r(margin, 6),
            'mu1': _r(mu1, 4),
            'mu2': _r(mu2, 4),
            'eccentricity_ratio': _r(e_ratio, 6),
            'status_code': idx
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'wall_thickness': 240, 'effective_height': 3000, 'wall_length': 4000, 'eccentricity': 0, 'axial_force': 60, 'masonry_strength': 1.83, 'mortar_grade': 'M5', 'opening_ratio': 0, 'allowable_ratio_beta': 26}, {'wall_thickness': 'mm', 'effective_height': 'mm', 'wall_length': 'mm', 'eccentricity': 'mm', 'axial_force': 'kN', 'masonry_strength': 'MPa'}), ensure_ascii=False, indent=2))
