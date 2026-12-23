/* eslint-disable */
// Auto-exported from items_workspaces/CO-1254.json -> implementation.js_code
// Calculator CO-1254 | slug co-04-015--co-1254 | https://www.supercalculator.top/calc/co-04-015--co-1254
// Standard ref: REF-CO-04
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = (inputs && typeof inputs === 'object') ? inputs : {};
  const u = (units && typeof units === 'object') ? units : {};

  const num = (v, d) => {
    if (v === undefined || v === null || v === '') return d;
    const n = typeof v === 'number' ? v : parseFloat(v);
    return Number.isFinite(n) ? n : d;
  };
  const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const LEN = { mm: 1, cm: 10, m: 1000, in: 25.4, ft: 304.8 };
  const FOR = { kN: 1, N: 0.001, tf: 9.80665, lbf: 0.004448222, kip: 4.448222 };
  const STR = { MPa: 1, 'N/mm2': 1, kPa: 0.001, psi: 0.006894757, ksi: 6.894757 };
  const fac = (tbl, key) => {
    const k = u[key];
    if (k === undefined || k === null) return 1;
    const s = String(k).trim();
    return has(tbl, s) ? tbl[s] : 1;
  };
  const r = (x, n) => {
    const p = Math.pow(10, n === undefined ? 6 : n);
    return Math.round(x * p) / p;
  };
  const fx = (x, n) => {
    const d = (n === undefined) ? 3 : n;
    const p = Math.pow(10, d);
    return (Math.round(x * p) / p).toFixed(d);
  };

  const hRaw = num(inp.wall_thickness, 240) * fac(LEN, 'wall_thickness');
  const H0Raw = num(inp.effective_height, 3000) * fac(LEN, 'effective_height');
  const LRaw = num(inp.wall_length, 4000) * fac(LEN, 'wall_length');
  const eRaw = num(inp.eccentricity, 0) * fac(LEN, 'eccentricity');
  const NRaw = num(inp.axial_force, 60) * fac(FOR, 'axial_force');
  const fRaw = num(inp.masonry_strength, 1.83) * fac(STR, 'masonry_strength');

  const h = Math.min(Math.max(hRaw, 50), 3000);
  const H0 = Math.min(Math.max(H0Raw, 100), 30000);
  const Lw = Math.min(Math.max(LRaw, 200), 60000);
  const e = Math.max(eRaw, 0);
  const Nd = Math.max(NRaw, 0);
  const f = Math.min(Math.max(fRaw, 0.05), 60);
  const openRatio = Math.min(Math.max(num(inp.opening_ratio, 0), 0), 0.75);
  const betaBase = Math.min(Math.max(num(inp.allowable_ratio_beta, 26), 6), 40);

  const mortarIn = inp.mortar_grade;
  const mortar = (typeof mortarIn === 'string' && mortarIn.length > 0) ? mortarIn : 'M5';
  const ALPHA = { 'M10': 0.0015, 'M7.5': 0.0015, 'M5': 0.0015, 'M2.5': 0.002, 'M1': 0.003, 'M0.4': 0.0045 };
  const alpha = has(ALPHA, mortar) ? ALPHA[mortar] : 0.0015;

  const A = h * Lw;
  const beta = H0 / h;

  let mu1 = 1.2;
  if (h >= 240) { mu1 = 1.2; } else if (h <= 90) { mu1 = 1.5; } else { mu1 = 1.2 + 0.3 * (240 - h) / 150; }

  const mu2 = Math.max(1 - 0.4 * openRatio, 0.7);
  const betaAllowEff = mu1 * mu2 * betaBase;

  const phi0 = 1 / (1 + alpha * beta * beta);
  const root = Math.sqrt(Math.max((1 / phi0 - 1) / 12, 0));
  const eRatio = e / h;
  const phi = 1 / (1 + 12 * Math.pow(eRatio + root, 2));

  const Nu = Math.max(phi * f * A / 1000, 1e-9);
  const loadRatio = Nd / Nu;
  const betaUtil = beta / betaAllowEff;
  const margin = Nd > 1e-9 ? Nu / Nd - 1 : 999;

  let idx = 0;
  if (loadRatio > 1.0 || betaUtil > 1.0 || eRatio > 0.30) { idx = 2; } else if (loadRatio > 0.85 || betaUtil > 0.90) { idx = 1; }
  const status = ['safe', 'warning', 'critical'][idx];

  const steps = [
    { step_no: 1, key: 'unit_normalization', formula: 'x_SI = x_input × k_unit', substituted: 'h=' + fx(hRaw, 1) + 'mm; H0=' + fx(H0Raw, 1) + 'mm; L=' + fx(LRaw, 1) + 'mm; f=' + fx(fRaw, 3) + 'MPa; N=' + fx(NRaw, 3) + 'kN', value: r(h, 3), unit: 'mm' },
    { step_no: 2, key: 'section_area', formula: 'A = h × L', substituted: fx(h, 1) + ' × ' + fx(Lw, 1), value: r(A, 3), unit: 'mm²' },
    { step_no: 3, key: 'slenderness_ratio', formula: 'β = H0 / h', substituted: fx(H0, 1) + ' / ' + fx(h, 1), value: r(beta, 6), unit: '-' },
    { step_no: 4, key: 'allowable_slenderness', formula: '[β]eff = μ1 × μ2 × [β]', substituted: fx(mu1, 3) + ' × ' + fx(mu2, 3) + ' × ' + fx(betaBase, 1), value: r(betaAllowEff, 6), unit: '-' },
    { step_no: 5, key: 'stability_coefficient', formula: 'φ0 = 1/(1+αβ²); φ = 1/(1+12[e/h+√((1/φ0-1)/12)]²)', substituted: 'α=' + fx(alpha, 4) + '; β=' + fx(beta, 3) + '; e/h=' + fx(eRatio, 4), value: r(phi, 6), unit: '-' },
    { step_no: 6, key: 'axial_capacity', formula: 'Nu = φ·f·A/1000', substituted: fx(phi, 4) + ' × ' + fx(f, 3) + ' × ' + fx(A, 1) + ' / 1000', value: r(Nu, 3), unit: 'kN' },
    { step_no: 7, key: 'load_ratio', formula: 'η = N / Nu', substituted: fx(Nd, 3) + ' / ' + fx(Nu, 3), value: r(loadRatio, 6), unit: '-' }
  ];

  return {
    outputs: {
      axial_capacity_kN: r(Nu, 3),
      load_ratio: r(loadRatio, 6),
      slenderness_ratio: r(beta, 6),
      allowable_slenderness_ratio: r(betaAllowEff, 6),
      slenderness_utilization: r(betaUtil, 6),
      stability_coefficient: r(phi, 6),
      stability_coefficient_0: r(phi0, 6),
      area_mm2: r(A, 3),
      capacity_margin: r(margin, 6),
      mu1: r(mu1, 4),
      mu2: r(mu2, 4),
      eccentricity_ratio: r(eRatio, 6),
      status_code: idx
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
