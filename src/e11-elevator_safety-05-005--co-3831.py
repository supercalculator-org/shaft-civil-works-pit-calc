# Auto-exported from items_workspaces/CO-3831.json -> implementation.python_code
# Calculator CO-3831 | slug e11-elevator_safety-05-005--co-3831 | https://www.supercalculator.top/calc/e11-elevator_safety-05-005--co-3831
# Standard ref: EXT11-GB50310
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def num(v, d):
        if isinstance(v, bool):
            return d
        if isinstance(v, (int, float)) and math.isfinite(v):
            return float(v)
        return d

    def get(k, d):
        return num(inp.get(k, d), d)

    def uf(k, table, defu):
        un = u.get(k, defu)
        if not isinstance(un, str):
            un = defu
        f = table.get(un)
        if isinstance(f, (int, float)) and math.isfinite(f) and f > 0:
            return float(f)
        return float(table[defu])

    def rnd(v, n):
        if not math.isfinite(v):
            return 0.0
        p = 10 ** n
        return math.floor(v * p + 0.5) / p

    F_S = {"m": 1.0, "mm": 0.001, "ft": 0.3048}
    F_H = {"m": 1.0, "mm": 0.001}
    F_MM = {"mm": 1.0, "m": 1000.0}
    F_FC = {"MPa": 1e6, "kPa": 1e3, "Pa": 1.0}
    F_N = {"kN": 1e3, "N": 1.0, "tf": 9806.65}
    F_FY = {"MPa": 1e6, "kPa": 1e3}
    F_D = {"mm": 1.0, "m": 1000.0}

    s_m = get("s_beam", 3.0) * uf("s_beam", F_S, "m")
    h_m = get("h_wall", 0.24) * uf("h_wall", F_H, "m")
    a_mm = get("a_plate", 300.0) * uf("a_plate", F_MM, "mm")
    b_mm = get("b_plate", 300.0) * uf("b_plate", F_MM, "mm")
    t_mm = get("t_plate", 10.0) * uf("t_plate", F_MM, "mm")
    fc_mpa = get("f_c", 1.5) * uf("f_c", F_FC, "MPa") / 1e6
    n_kn = get("N_load", 50.0) * uf("N_load", F_N, "kN") / 1e3
    fy_mpa = get("f_y", 210.0) * uf("f_y", F_FY, "MPa") / 1e6
    d_mm = get("d_anchor", 12.0) * uf("d_anchor", F_D, "mm")
    n_anchor = get("n_anchor", 4.0)
    phi = get("phi", 0.85)
    mu1 = get("mu1", 1.0)
    mu2 = get("mu2", 1.0)
    beta_allow = get("beta_allow", 24.0)

    steps = []
    sn = [1]

    def push(key, formula, substituted, value, unit):
        steps.append({
            "step_no": sn[0],
            "key": key,
            "formula": formula,
            "substituted": substituted,
            "value": value,
            "unit": unit,
        })
        sn[0] += 1

    push("s_beam", "s = s_in × k_unit", "%.4f m" % s_m, s_m, "m")
    push("h_wall", "h = h_in × k_unit", "%.4f m" % h_m, h_m, "m")
    push("A_plate", "A = a × b", "%.1f × %.1f" % (a_mm, b_mm), a_mm * b_mm, "mm²")

    beta_actual = s_m / h_m if h_m > 0 else 0.0
    push("beta_actual", "β = s / h", "%.3f / %.3f" % (s_m, h_m), beta_actual, "—")

    beta_limit = mu1 * mu2 * beta_allow
    push("beta_limit", "[β] = μ1·μ2·[β0]", "%g × %g × %g" % (mu1, mu2, beta_allow), beta_limit, "—")

    beta_ratio = beta_actual / beta_limit if beta_limit > 0 else 0.0
    push("beta_ratio", "r_β = β / [β]", "%.3f / %.3f" % (beta_actual, beta_limit), beta_ratio, "—")

    a_plate = a_mm * b_mm
    n_cap_kn = phi * fc_mpa * a_plate / 1000.0
    push("N_capacity", "N_R = φ·f·A / 1000", "%g × %.3f × %.0f / 1000" % (phi, fc_mpa, a_plate), n_cap_kn, "kN")

    n_ratio = n_kn / n_cap_kn if n_cap_kn > 0 else 0.0
    push("N_ratio", "r_N = N / N_R", "%.2f / %.2f" % (n_kn, n_cap_kn), n_ratio, "—")

    a_s = n_anchor * math.pi * d_mm * d_mm / 4.0
    push("A_s", "A_s = n·π·d² / 4", "%g × π × %.1f² / 4" % (n_anchor, d_mm), a_s, "mm²")

    n_anchor_kn = a_s * fy_mpa / 1000.0
    push("N_anchor", "N_a = A_s·f_y / 1000", "%.1f × %.1f / 1000" % (a_s, fy_mpa), n_anchor_kn, "kN")

    anchor_ratio = n_kn / n_anchor_kn if n_anchor_kn > 0 else 0.0
    push("anchor_ratio", "r_a = N / N_a", "%.2f / %.2f" % (n_kn, n_anchor_kn), anchor_ratio, "—")

    s_max = beta_limit * h_m
    push("s_max", "s_max = [β]·h", "%.3f × %.3f" % (beta_limit, h_m), s_max, "m")

    governing = max(beta_ratio, n_ratio, anchor_ratio)
    push("governing_ratio", "r = max(r_β, r_N, r_a)", "max(%.3f, %.3f, %.3f)" % (beta_ratio, n_ratio, anchor_ratio), governing, "—")

    status = "safe"
    idx = 0
    if governing > 1.0:
        status = "critical"
        idx = 2
    elif governing > 0.85:
        status = "warning"
        idx = 1

    return {
        "outputs": {
            "beta_actual": rnd(beta_actual, 3),
            "beta_limit": rnd(beta_limit, 3),
            "beta_ratio": rnd(beta_ratio, 4),
            "A_plate": rnd(a_plate, 1),
            "N_capacity": rnd(n_cap_kn, 3),
            "N_ratio": rnd(n_ratio, 4),
            "A_s": rnd(a_s, 2),
            "N_anchor": rnd(n_anchor_kn, 3),
            "anchor_ratio": rnd(anchor_ratio, 4),
            "s_max": rnd(s_max, 3),
            "governing_ratio": rnd(governing, 4),
        },
        "steps": steps,
        "status": status,
        "triggered_threshold_index": idx,
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'s_beam': 3, 'h_wall': 0.24, 'a_plate': 300, 'b_plate': 300, 't_plate': 10, 'f_c': 1.5, 'N_load': 50, 'f_y': 210, 'd_anchor': 12, 'n_anchor': 4, 'phi': 0.85, 'mu1': 1, 'mu2': 1, 'beta_allow': 24}, {'s_beam': 'm', 'h_wall': 'm', 'a_plate': 'mm', 'b_plate': 'mm', 't_plate': 'mm', 'f_c': 'MPa', 'N_load': 'kN', 'f_y': 'MPa', 'd_anchor': 'mm', 'n_anchor': 'empty', 'phi': 'empty', 'mu1': 'empty', 'mu2': 'empty', 'beta_allow': 'empty'}), ensure_ascii=False, indent=2))
