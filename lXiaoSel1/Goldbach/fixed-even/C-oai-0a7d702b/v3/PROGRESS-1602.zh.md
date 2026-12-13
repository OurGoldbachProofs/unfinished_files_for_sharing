# 哥猜 · 2026 年 12 月 12 日 16:02 纽约时间

**已经收窄了足以排除大偶数反例的算术条件。还没有得到所需的逐偶数上界。** 目前没有完整的证明。研究台的形式化子题与最终证明分开处理。

50 题及链接 · [旧六线总表](PROGRESS-1511.zh.md) · [从有号边界到双素数配对](PROGRESS-1535.zh.md) · [12 篇新稿内部工具](deep/README.zh.md) · [持续查新记录](scout/live-exploration.md)

## 1　最值得接着算的一个数

写 $x=N/2$、$L=\log x$、$\Pi=x/(2L)$。在 $x/2<n\le x$ 上考察 $N-n$ 为真素数的对数权和小素因子模型权之差 $w_n$。二者同除以奇异级数。假设 $N$ 是一个充分大的漏点。对每行固定足够小的 $\varepsilon>0$，令 $z=x^{\nu-2\varepsilon}$，$d_+$ 为 $d$ 中所有不小于 $z$ 的素因子的乘积，保留重数。计算
\[
 \mathcal M=\sum_{P^-(n)<z} w_n
 \sum_{\substack{d\mid n,\ d\le x^{1/2-\varepsilon}\\d_+\le x^{1/2-2\varepsilon}}}
              \mu(d)\,j(d_+).
\]
仅在 $d_+$ 由三个素因子组成时更换 $j$，其他时候它等于一。

| $\nu$ | 三因子乘数 | 大漏点必需的 $\mathcal M/\Pi$ 下界 | 一个足够的反向上界，尚未证明 |
|---:|---|---:|---:|
| 0.14975 | 1 | 0.000060 | 0.000050 |
| **0.14970** | **2** | **0.000160** | **0.000150** |
| 0.14965 | 按最大因子与总和分组，取 2 或 5 | 0.000035 | 0.000030 |

优先第二行。它的权重只要记住是否有三个大素因子，容许的误差也比其他行大。第三行只在缩小范围这方面更好。每行都要拿自己的权重与范围做比较。数字不是哥猜完成百分比。

[三行推导](round2/paired-boxes.md) · [数学复核](round2/audit-paired-boxes-paper.md) · [独立整数重算](round2/audit-paired-boxes-numeric.md) · [旧上界下改变固定倍数仍不够的证据](round2/audit-local-triple-numeric.md)

## 2　哪些工具真正接上了

- [Karalis 与 Cleveland 预印本](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18)第 7、8 节给出允许大移位的分布输入。本组分别复核了[第 7 节](round2/audit-k5-section7.md)、[第 8 节](round2/audit-k5-section8.md)、[用于五因子区域的步骤](round2/audit-k5-window.md)和[数值](round2/audit-k5-numeric.md)。论文仍为预印本。我们使用已引用的谱论定理，没有从头复证全部引用。这条路线不依赖 GRH。
- [1980 年 Iwaniec 论文](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2)的上筛允许指定两个分解范围。和新稿组合后，五个因子中可选择最合适的两个作为一边，另三个作为另一边。区域上界从 3.443 降到最低约 3.3464。[推导](scout/paired-prime-cap.md)和[复核](round2/audit-paired-prime-cap.md)明确了选择范围。计数只取十个候选中的最好一个，避免重复。
- [按三个因子选权](round2/local-triple-price.md)和[复核补证](round2/audit-local-triple-paper.md)算出了各区域的真实损益。只有五因子中恰有一个大对时能从额外加权获益，四、五、六因子都可能产生代价。上述两种改进付在互不相交的区域。
- 反模型组构造了[全局上限 3.30 的新分配](round2/variable-cap-wall.md)，可通过直接整除信息、指定的短边检验和分组上界。它没有素数位置上的质量。[有限与极限判据](round2/audit-variable-cap-criterion.md)及[实际构造核对](round2/audit-variable-cap-realization.md)只针对这类分配。它不是哥猜反例。

## 3　一条保留的估计和一处撤回

取三个素数在以 $x$ 为底的指数区间 $[.149,.14901]$、$[.150,.15001]$、$[.20120,.20121]$，令 $q$ 为其乘积并要求 $(q,N)=1$。记 $T=\sum_q 1/q$。对每个充分大的偶数，素数 $v\in[x,3x/2)$ 满足 $q\mid N-v$ 的配对数，以 $\Pi T$ 为基准，极限上界不超过 1.449。该结果使用上述预印本命题 7.1。[分解复核](round2/audit-direct-factor.md)和[筛法计数复核](round2/audit-direct-sieve.md)覆盖此项。

**撤回 1.612 的模型下界和由它得出的区分结论。** 在[原稿](round2/direct-box.md)第 5 节，五素数项增量只有 $\Pi T$ 量级，按对数权计的整行基准却是 $L\Pi T/S(N)$。归一化增量含 $S(N)/L$，不能计为固定正数。[专门复核](round2/audit-direct-separation.md)保留了精度要求。研究台第七批四题没有用到这一错误。

## 4　社区进度与下一步

截至 21:00:32 UTC 回读，50 项中 46 项平台标为已证，47–50 新发可认领。旧第 5 题原版被反驳，另留历史记录。这里没有逐项在本机重放证明。未提交母题证明。

接下来优先检验对有符号和或双素数配对方差有实际约束的结果。只改变上界小数位而仍让 3.30 模型通过的路线，不能单独承担排除漏点这一步。
