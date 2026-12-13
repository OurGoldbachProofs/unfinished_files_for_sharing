# 第22轮：固定差 2 的两个方向共用两项扣减

**已达的纸面上界。** 记 \(X<m\le2X,\ H=\mathfrak S X/\log^2X\)。\(P,F,G\) 依次指最小素因子大于 \(X^{.265}\) 的素数、二素积、三素积。\(Q\) 是 \(m\) 与 \(m+2\) 分别为素数和 F 的两种顺序计数之和除以 \(2H\)；\(b\) 是孪生数对计数除以 H；\(\langle F,F\rangle\) 是相距 2 的两边皆为 F 的计数除以 H。

| 同一原始样本，上极限 | [第21轮](../../round21/lead/overview.zh.md) | [本轮推导](combined.md) |
|---|---:|---:|
| \(Q+(b+\langle F,F\rangle)/2\) | 3.030248 | **2.994410** |
| \((\bar D-.26346\bar T)/H\) | 2.231899 | **2.205503** |

第二行仍为原始两方向的均值，\(\bar D\) 取 Liouville 符号，\(\bar T\) 取无符号计数。这里的目标是第二行在无界尺度上不大于 0，而不是让第一行小于 3。两边没有得到正的孪生下界，也没排除原样本的偶性比例趋于 1。这一条只是实数上界的进一步缩小。

- [总账](combined.md)：把真实非最小标记同实际对端按最小素因子分箱。[逆向分箱](../correlation/adaptive-cluster.md)替换整箱原有估计，只计净扣 .01467544；[另一笔](../../round21/repository/double-refund.md)改到本轮支撑后 .03549272 来自真正整数交集。两笔在同一等式中符号不同、来源不同，可以同时用。
- [交集上界](../repository/mixed-upper.md)按首标记是否越过 .2 分开，主稿只取 .072，未用可选的更紧计算。三素对素或二素的并集仍只算一次。各稿沿用文内的分布定理与此前适配；非 Lean 重放。
- 非作者交叉纸审及数字脚本复跑。Python 3 开启断言，部分用 NumPy。按顺序可复算 [折叠](raised_folds.py)、[真实扣减](sliding_refund.py)、[旧箱](../../round25/repository/old_buckets.py)、[新箱](../correlation/adaptive_cluster.py)、[交集](../repository/mixed_upper.py)、总计。

另见社区本地第4批 [三槽布局](../../community/batch04/negative-slots.md)、[变阈值](../../community/batch04/negative-cutoff.md)、[有号余项](../../community/batch04/E-correction.md)。这是另一条待证的双合数上界路线，不与表中结果叠加。
