# R57｜两端素因子记录能给多大预测优势？以及完整对数分区的误差

本地研究稿。三篇 lead 稿各有三份非作者纸核，未经过外审或形式化。下面 1–3 的上界依赖 R56、[Hughes v1 定理 36](https://arxiv.org/html/2612.15815v1#S10) 原述和经典估计；第 1、3 节的下界只用经典估计。

## 1. R56 的三个误差指数不能再改好

[sharp.md](sharp.md)（F8C0FFC0）。在 \(X<p\le2X\) 随机抽素数，\(L=\log X\)。令 \(B\) 为 \(p-h\) 的 \(\le U=\exp(L^\alpha)\) 全部素因子之积，\(T\) 为 \(>Z=\exp(L^\theta)\) 的全积，计重数，\(0<\alpha<\theta<1/2\)，h 固定非零。只给两端，不另给 p。取 \(h=2\) 即对应素数前移两步。

- 预测 \(p-h\) 的素因子总数奇偶的最优成功率是 \(1/2+L^{\alpha-\theta+o(1)}\)。
- 两张表联合起来（无论是否再给奇偶），与 [R56 比较律](../../round56/lead/exterior.md) 的总变差距离是 \(L^{\alpha-\theta+o(1)}\)。
- 只给大素因子表 T，与普通整数大表的距离是 \(L^{-\theta+o(1)}\)。

最简单的猜法已经达到正确指数。若 \(BT\in(X-h,2X-h]\)，猜总数奇偶等于两表之和的奇偶；否则猜相反。因为前一种情形等价于没有隐藏因子。这条规则的优势精确到任意固定对数幂误差为 \(s-s^2/2\)，\(s=\prod_{U<l\le Z}(1-1/(l-1))\)。这是**指定规则**的优势，未称最优常数。

## 2. 完整的大小分区有定量近似

[partition.md](partition.md)（1158D30E）。把每个素因子 r 写成 \(\log r/\log(p-h)\)，按从大到小排成总和 1 的序列。把整列和总奇偶一起与“Poisson–Dirichlet(1) 随机分区加独立公平符号”耦合，除 \(O_\varepsilon(L^{-1/2+\varepsilon})\) 的概率外，符号相同、整列各项绝对误差之和至多 \(6/\sqrt L\)。对最大的任意固定 k 项，所有联合阈值的概率误差也为 \(O_{k,\varepsilon}(L^{-1/2+\varepsilon})\)。允许保留小素表时，误差概率改为 \(O_\varepsilon(L^{\alpha-1/2+\varepsilon})\)。

注意对实数分区用的是耦合和距离，不是总变差。\(p-1\) 的定性极限已有[公开预印本](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/01-introduction.tex)，这里不把定性结论当作首创。上述结果还适用于规定的对数短窗和小模既约类。

## 3. 隐藏个数与隐藏奇偶不同

[interlaced.md](../correlation/interlaced.md)（D1793206）、[poisson.md](../correlation/poisson.md)（3EC11A6F）、[count-obstruction.md](count-obstruction.md)（560B00E2）。在 \((U,Z]\) 隐藏选定区间中的素数，其他素因子都可见。若每个对数倍增带至多有固定数目的隐藏区间，且隐藏素数的倒数和 \(\sigma\to\infty\)，把完整的隐藏个数换成独立的 Poisson(\(\sigma\))，与两张可见表一起比较的总变差距离恰为 \(\asymp1/\sqrt\sigma\)。误差不可再小的原因是：可见表已经泄露了隐藏因子的对数总量。下界甚至不需要区间结构。奇偶近似独立的误差却可以小得多。

另有 [compact-registers.md](../repository/compact-registers.md)（D92EE38A），在 R50、52 的**改写证明**路线尝试用 6 个素标签处理近多对数乘数的反向行，若要求行指标为素数则 8 个。此项不用于 1–3。

**没有推出孪生素数。** 当 \(h=2\)，偶有中间表为空也不意味着两端合计只有一个素因子。概率约 \(1/L\) 的目标仍可藏在误差里。
