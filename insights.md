# 0.6316 to 5.1578 in One Parameter Step: the 'Warning' Tier Is Already Over the Limit

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)

## English

**Four reproducible parameter sets, one governing ratio, zero real early-warning buffer.**

> **Key takeaway**: Raising N_load from 60 kN to 490 kN pushes governing_ratio from 0.6316 to 5.1578 (+716.62%, 8.17×) linearly. The set labelled 'warning' already returns 2.2105 — 2.21× the allowable limit of 1.0.

## 0.6316 to 5.1578: it is not a tier that gets crossed, it is an order of magnitude

One threshold-sweep test compresses the distance from the safe zone to the over-limit zone into a single parameter move. Using *Hoistway Civil Works & Top Pit · Embedded Steel Plate · Ring Beam Spacing (m)* (EXT11-GB50310) as the anchor, we raised N_load (kN) and s_beam (m) in lockstep along the threshold axis and built four reproducible cases, one per official tier: safe, warning, critical and out-of-bounds BLOCK. The measured governing_ratio climbs from **0.6316 to 5.1578** (dimensionless), a cumulative **+716.62%** against the first safe case.

| Tier | N_load (kN) | s_beam (m) | governing_ratio | Status | vs baseline |
|---|---|---|---|---|---|
| safe | 60 | 3.191 | 0.6316 | safe | — |
| warning | 210 | 5.606 | 2.2105 | critical | +249.98% |
| critical | 375 | 8.263 | 3.9473 | critical | +524.97% |
| BLOCK boundary | 490 | 10.114 | 5.1578 | critical | +716.62% |

Locked for all four runs: h_wall 0.24 m, plate 300×300×10 mm, f_c 1.5 MPa, f_y 210 MPa, d_anchor 12 mm, n_anchor 4, φ 0.85, μ1 = μ2 = 1, β_allow 24. Every case took exactly 13 calculation steps — the decision path never changes, so the entire spread comes from the numbers.

## Three reversals in the data

1. **The tier labelled 'warning' is no longer a warning.** Case 2 (N_load 210 kN, s_beam 5.606 m) returns 2.2105, which is 2.21× the allowable limit of 1.0, and the engine already flags it critical. Between 0.6316 and 2.2105 there is no usable buffer zone at all: the tier label describes the input pressure band, while the verdict only checks whether governing_ratio passes 1.0. In this sweep the two actively contradict each other.
2. **The governing ratio tracks the load strictly linearly.** N_load grows 8.17× from 60 to 490 kN, and governing_ratio grows the same 8.17× (0.6316 × 8.17 ≈ 5.1578). Ring-beam spacing from 3.191 m to 10.114 m acts as a secondary amplifier, not the controlling term — the governing item is the bearing/anchor check, not the span itself. This is also why delta_vs_baseline lands on an even ladder: 0 / +249.98% / +524.97% / +716.62%.
3. **Threshold indexing saturates at tier 2.** The safe case hits index 0; all three heavier cases stop at index 2. The engine has only two levels of overload sensitivity, so 2.2105 and 5.1578 collapse into the same tier. A tier label alone cannot tell severity apart — you have to read the raw ratio.

## Extreme-condition boundary (stated explicitly)

Cases 3 and 4 (375 kN / 8.263 m and 490 kN / 10.114 m) are deliberately constructed **extreme-condition boundaries**: a 10.114 m ring-beam spacing combined with a 1.5 MPa masonry compressive strength rarely coexists in real hoistway construction, and 490 kN sits close to the practical ceiling for this plate-and-anchor configuration. Treat 3.9473 and 5.1578 as **extrapolated boundary pressure references**, not buildable design states. Case 2 (210 kN / 5.606 m) is the one closest to a realistic discussion range. These numbers support comparative risk screening only and do not replace a clause-by-clause EXT11-GB50310 check signed off by a structural engineer.

## Recompute it yourself

Paste the same parameter sets into the [Hoistway Civil Works & Top Pit · Embedded Steel Plate · Ring Beam Spacing calculator](https://www.supercalculator.top/calc/e11-elevator_safety-05-005--co-3831) to reproduce the full 0.6316-to-5.1578 ladder. To isolate masonry block strength, open [Self-bearing wall · Masonry block strength](https://www.supercalculator.top/calc/co-04-015--co-1254). Both share the CO-04 masonry and timber scope, so hoistway loads and block capacity can be compared on a single sheet.

## FAQ

### Why does the case labelled 'warning' already come out critical?

Because its governing_ratio reaches 2.2105 — 2.21× the allowable limit of 1.0. The tier label only marks which input pressure band the case sits in; the verdict depends solely on whether governing_ratio passes 1.0. In this sweep the label and the verdict disagree.

### Which input drives the 0.6316 to 5.1578 climb?

Almost entirely N_load. Going from 60 kN to 490 kN is an 8.17× increase, and governing_ratio scales by the same 8.17×. Ring-beam spacing from 3.191 m to 10.114 m only adds a secondary amplification.

### Can the Case 3 and Case 4 results be used as design values?

No. Those two are extreme-condition boundary references: a 10.114 m spacing with 1.5 MPa masonry compressive strength rarely occurs together in real hoistways, and 490 kN is near the practical load ceiling for this plate configuration. Use them as pressure comparisons only and verify against EXT11-GB50310 clause by clause.

### Which calculator should I open to inspect masonry strength on its own?

Use Self-bearing wall · Masonry block strength, which shares the CO-04 masonry and timber scope with the hoistway calculator, so hoistway loads and block strength can be compared on one sheet.

---

## 简体中文

**四组可复现参数、一个控制比值、零缓冲带——safe 与 warning 之间只隔一次荷载调整。**

> **核心结论**：N_load 从 60 kN 升到 490 kN，governing_ratio 同步从 0.6316 线性抬升到 5.1578（+716.62%，8.17 倍）；而标注为「warning 临界区」的第二组实测已是 2.2105，达到允许限值 1.0 的 2.21 倍。

## 0.6316 → 5.1578：真正被跨越的不是一档，而是一个量级

一次阈值分档压力测试，把「安全区」到「超限区」的距离压缩到一次参数调整。本次以《井道土建与顶层底坑 · 预埋钢板 · 圈梁间距 m》（EXT11-GB50310）为锚点，沿阈值轴同步抬升 N_load（kN）与 s_beam（m），构造 4 组可复现参数，分别落在 safe、warning、critical、越界 BLOCK 四个分档，实测控制比值 governing_ratio 从 **0.6316 爬到 5.1578**（无量纲），相对首个安全组累计抬升 **+716.62%**。

| 分档 | N_load (kN) | s_beam (m) | governing_ratio | 判定 | 相对基线 |
|---|---|---|---|---|---|
| safe 安全区 | 60 | 3.191 | 0.6316 | safe | — |
| warning 临界区 | 210 | 5.606 | 2.2105 | critical | +249.98% |
| critical 超限区 | 375 | 8.263 | 3.9473 | critical | +524.97% |
| 越界 BLOCK 边界 | 490 | 10.114 | 5.1578 | critical | +716.62% |

全程锁定的参数为：h_wall 0.24 m、预埋钢板 300×300×10 mm、f_c 1.5 MPa、f_y 210 MPa、d_anchor 12 mm、n_anchor 4、φ 0.85、μ1 = μ2 = 1、β_allow 24。四组计算步骤数均为 13 步——判定路径完全没变，差异全部来自数值本身。

## 三个数据反差

1. **标注为「临界区」的那组，判定已经不是临界。** 第二组 N_load 210 kN、s_beam 5.606 m，输出 2.2105，是允许限值 1.0 的 2.21 倍，最终状态直接记为 critical。从 0.6316 跳到 2.2105，中间不存在任何可用的预警缓冲带——分档标签描述的是输入所处的压力层，判定却只认控制比值是否越过 1.0，两者在这次扫描里正面打架。
2. **控制比值与荷载严格线性同步。** N_load 由 60 kN 放大到 490 kN 为 8.17 倍，governing_ratio 恰好同样放大 8.17 倍（0.6316 × 8.17 ≈ 5.1578）；圈梁间距由 3.191 m 拉到 10.114 m 只承担次要叠加放大，主导项是受压与锚固控制项，而不是梁跨本身。这也解释了为什么 delta_vs_baseline 呈 0 / +249.98% / +524.97% / +716.62% 的等步进分布。
3. **阈值触发档位在第 2 档封顶。** safe 组命中 index 0，后三组全部停在 index 2。也就是说，该算子对过载只有两级敏感度，2.2105 与 5.1578 被折叠进同一档，只看档位无法判断严重程度，必须回读原始比值。

## 极端工况边界参考（务必标注）

第 3 组（375 kN / 8.263 m）与第 4 组（490 kN / 10.114 m）属于刻意构造的**极端工况边界**：10.114 m 的圈梁间距叠加 1.5 MPa 的低砌体抗压强度，在真实井道土建中极少同时成立；490 kN 也已逼近该类预埋钢板常见荷载上限。因此 3.9473 与 5.1578 应视为**边界外推的压力对照值**，而非可施工的设计工况。相对更贴近现实讨论区间的是第 2 组（210 kN / 5.606 m）。本组数据仅用于工程风险评估的横向筛查，不能替代按 EXT11-GB50310 的逐项复核与结构工程师签章。

## 如何自己复算

在 [井道土建与顶层底坑 · 预埋钢板 · 圈梁间距 m](https://www.supercalculator.top/zh-cn/calc/e11-elevator_safety-05-005--co-3831) 输入上表同一组参数即可复现 0.6316 至 5.1578 的完整阶梯。若想单独考察砌体本体承载能力，请打开同属 CO-04 的 [自承重墙 · 砌块强度](https://www.supercalculator.top/zh-cn/calc/co-04-015--co-1254)，两者共用砌体与木结构口径，可把井道土建荷载与砌块强度放到同一张表上比较。

## 常见问题

### 为什么第二组标着「warning 临界区」，结果却判定为 critical？

因为该组控制比值已经达到 2.2105，是允许限值 1.0 的 2.21 倍。分档标签只表示输入落在哪一压力层，最终判定只看 governing_ratio 是否越过 1.0，所以这次扫描中标签与判定并不一致。

### 0.6316 到 5.1578 的抬升主要来自哪个输入？

几乎全部来自 N_load。N_load 由 60 kN 增至 490 kN 是 8.17 倍，governing_ratio 同步放大 8.17 倍；圈梁间距从 3.191 m 到 10.114 m 属于叠加放大项，不是主导项。

### 第 3、4 组的结果能否直接用于设计取值？

不能。这两组是极端工况边界参考：10.114 m 圈梁间距与 1.5 MPa 砌体抗压强度在真实井道中极少同时出现，490 kN 也接近该预埋钢板常见荷载上限，只能作为压力对照，需按 EXT11-GB50310 逐项复核。

### 如果想单独看砌体本体参数，应该用哪个计算器？

用同属 CO-04 的「自承重墙 · 砌块强度」计算器，它与井道土建计算器共用砌体与木结构口径，可以把井道荷载与砌块强度直接放到同一张表上对比。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831](https://www.supercalculator.top/insights/co-04-threshold-governing-ratio-elevator-hoistway-3831)
