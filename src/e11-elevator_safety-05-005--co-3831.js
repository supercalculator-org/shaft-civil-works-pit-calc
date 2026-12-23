/* eslint-disable */
// Auto-exported from items_workspaces/CO-3831.json -> implementation.js_code
// Calculator CO-3831 | slug e11-elevator_safety-05-005--co-3831 | https://www.supercalculator.top/calc/e11-elevator_safety-05-005--co-3831
// Standard ref: EXT11-GB50310
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => (typeof v === 'number' && isFinite(v)) ? v : d;
  const get = (k, d) => num(inp[k], d);
  const uf = (k, table, def) => {
    const un = u[k] || def;
    const f = table[un];
    return (typeof f === 'number' && isFinite(f) && f > 0) ? f : table[def];
  };
  const rnd = (v, n) => {
    if (!isFinite(v)) return 0;
    const p = Math.pow(10, n);
    return Math.round(v * p) / p;
  };

  const F_S = { m: 1, mm: 0.001, ft: 0.3048 };
  const F_H = { m: 1, mm: 0.001 };
  const F_MM = { mm: 1, m: 1000 };
  const F_FC = { MPa: 1e6, kPa: 1e3, Pa: 1 };
  const F_N = { kN: 1e3, N: 1, tf: 9806.65 };
  const F_FY = { MPa: 1e6, kPa: 1e3 };
  const F_D = { mm: 1, m: 1000 };

  const s_m = get('s_beam', 3.0) * uf('s_beam', F_S, 'm');
  const h_m = get('h_wall', 0.24) * uf('h_wall', F_H, 'm');
  const a_mm = get('a_plate', 300) * uf('a_plate', F_MM, 'mm');
  const b_mm = get('b_plate', 300) * uf('b_plate', F_MM, 'mm');
  const t_mm = get('t_plate', 10) * uf('t_plate', F_MM, 'mm');
  const fc_MPa = get('f_c', 1.5) * uf('f_c', F_FC, 'MPa') / 1e6;
  const N_kN = get('N_load', 50) * uf('N_load', F_N, 'kN') / 1e3;
  const fy_MPa = get('f_y', 210) * uf('f_y', F_FY, 'MPa') / 1e6;
  const d_mm = get('d_anchor', 12) * uf('d_anchor', F_D, 'mm');
  const n_anchor = get('n_anchor', 4);
  const phi = get('phi', 0.85);
  const mu1 = get('mu1', 1.0);
  const mu2 = get('mu2', 1.0);
  const beta_allow = get('beta_allow', 24);

  const steps = [];
  let sn = 1;
  const push = (key, formula, substituted, value, unit) => {
    steps.push({ step_no: sn++, key: key, formula: formula, substituted: substituted, value: value, unit: unit });
  };

  push('s_beam', 's = s_in × k_unit', s_m.toFixed(4) + ' m', s_m, 'm');
  push('h_wall', 'h = h_in × k_unit', h_m.toFixed(4) + ' m', h_m, 'm');
  push('A_plate', 'A = a × b', a_mm.toFixed(1) + ' × ' + b_mm.toFixed(1), a_mm * b_mm, 'mm²');

  const beta_actual = h_m > 0 ? s_m / h_m : 0;
  push('beta_actual', 'β = s / h', s_m.toFixed(3) + ' / ' + h_m.toFixed(3), beta_actual, '—');

  const beta_limit = mu1 * mu2 * beta_allow;
  push('beta_limit', '[β] = μ1·μ2·[β0]', mu1 + ' × ' + mu2 + ' × ' + beta_allow, beta_limit, '—');

  const beta_ratio = beta_limit > 0 ? beta_actual / beta_limit : 0;
  push('beta_ratio', 'r_β = β / [β]', beta_actual.toFixed(3) + ' / ' + beta_limit.toFixed(3), beta_ratio, '—');

  const A_plate = a_mm * b_mm;
  const N_cap_kN = phi * fc_MPa * A_plate / 1000;
  push('N_capacity', 'N_R = φ·f·A / 1000', phi + ' × ' + fc_MPa.toFixed(3) + ' × ' + A_plate.toFixed(0) + ' / 1000', N_cap_kN, 'kN');

  const N_ratio = N_cap_kN > 0 ? N_kN / N_cap_kN : 0;
  push('N_ratio', 'r_N = N / N_R', N_kN.toFixed(2) + ' / ' + N_cap_kN.toFixed(2), N_ratio, '—');

  const A_s = n_anchor * Math.PI * d_mm * d_mm / 4;
  push('A_s', 'A_s = n·π·d² / 4', n_anchor + ' × π × ' + d_mm.toFixed(1) + '² / 4', A_s, 'mm²');

  const N_anchor_kN = A_s * fy_MPa / 1000;
  push('N_anchor', 'N_a = A_s·f_y / 1000', A_s.toFixed(1) + ' × ' + fy_MPa.toFixed(1) + ' / 1000', N_anchor_kN, 'kN');

  const anchor_ratio = N_anchor_kN > 0 ? N_kN / N_anchor_kN : 0;
  push('anchor_ratio', 'r_a = N / N_a', N_kN.toFixed(2) + ' / ' + N_anchor_kN.toFixed(2), anchor_ratio, '—');

  const s_max = beta_limit * h_m;
  push('s_max', 's_max = [β]·h', beta_limit.toFixed(3) + ' × ' + h_m.toFixed(3), s_max, 'm');

  const governing = Math.max(beta_ratio, N_ratio, anchor_ratio);
  push('governing_ratio', 'r = max(r_β, r_N, r_a)', 'max(' + beta_ratio.toFixed(3) + ', ' + N_ratio.toFixed(3) + ', ' + anchor_ratio.toFixed(3) + ')', governing, '—');

  let status = 'safe';
  let idx = 0;
  if (governing > 1.0) { status = 'critical'; idx = 2; }
  else if (governing > 0.85) { status = 'warning'; idx = 1; }

  return {
    outputs: {
      beta_actual: rnd(beta_actual, 3),
      beta_limit: rnd(beta_limit, 3),
      beta_ratio: rnd(beta_ratio, 4),
      A_plate: rnd(A_plate, 1),
      N_capacity: rnd(N_cap_kN, 3),
      N_ratio: rnd(N_ratio, 4),
      A_s: rnd(A_s, 2),
      N_anchor: rnd(N_anchor_kN, 3),
      anchor_ratio: rnd(anchor_ratio, 4),
      s_max: rnd(s_max, 3),
      governing_ratio: rnd(governing, 4)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
