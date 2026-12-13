# 哥猜研究进展 · 2026 年 12 月 12 日 15:35 纽约时间

**我们证明了几条能排除反例的充分条件，也查清了其中一套旧工具为什么不够。还没有证明这些条件对每个充分大偶数都成立。** 现有 42 题在 20:35:10 UTC 回读时，平台标为已证 39 题，待解的是第 38、39、40 题。尚未在本地逐一重放社区证明。

计划 · [上一版逐线记录](PROGRESS-1511.zh.md) · [OpenAI 新稿 12 篇的工具及限制](deep/README.zh.md) · [外部检索与古籍](scout/live-exploration.md) · 对外说明

## 1　优先路线

假设偶数 $N$ 没有双素数表示。取 $x=N/2$、$L=\log x$、$\Pi=x/(2L)$。在 $x/2<n\le x$ 上，$a_n$ 表示 $N-n$ 为素数时的对数权，$b_n$ 是排除小素因子的模型，两者除以同一奇异级数。研究 $w=a-b$。有两种可供尝试的充分条件。

1. **有符号的边界和。** [改权稿](round2/triple-deformation.md)给特定三个大素因子的除数加倍计权。若 $N$ 是反例，取 $\nu=0.1511$ 且固定足够小的 $\varepsilon>0$，最小素因子低于 $x^{\nu-2\varepsilon}$ 的边界和至少为 $0.00030\Pi$。因此对所有足够大的候选反例将同一个和压到 $0.00029\Pi$ 就足够。后者没证。[$0.1515$ 的版本](scout/mu-window.md)换了权，数值不能直接比较。[纸面核对](round2/audit-triple-paper.md)和[单独数值检查](round2/audit-triple-numeric.md)均通过。
2. **两个不同素数的联合计数。** 固定整数 $r$，让 $p,q$ 是不同素数，$pr,qr$ 在上述范围内。看 $N-pr$ 与 $N-qr$ 同时为素数的加权计数 $Q$，和明确基准 $V$ 比较。[恒等式及误差](round2/ford-variance.md)和[核对](round2/audit-ford-variance.md)把超额变成一个非负方差。前一款反例在特定光滑截断和参数下迫使 $\liminf (Q-V)/\Pi\ge 4c^2/D_*$，其中 $c$ 是截断后保留的正余量，$D_*$ 见[参数说明](round2/audit-window-addenda.md)。[改进系数的复核](round2/audit-prime-free-numeric.md)限于指定单调截断和 $\zeta>0.15$，不能直接搬给更小的指数。现在的[真实配对上界](round2/pair-upper.md)经[审核](round2/audit-pair-upper.md)，倍数在选参极限仍约为 4，所需倍数非常接近 1。

**已知障碍。** [无素数模型](round2/prime-free-wall.md)将所有素数位置清零，却保留每个 $d\le\sqrt x$ 上的整除总量，也完全保留带有 $\le x^{0.15}$ 素因子的项。未取整时每个位置至多为模型的 $3.943$ 倍。即使知道这些整除总量和小因子信息，再加四倍上界也不能强迫出现一个素数。[数学复核](round2/audit-prime-free-wall.md)与[数值复核](round2/audit-prime-free-numeric.md)均已完成。它是人为分配的权重，不是实际哥猜反例。$0.1511$ 与 $0.15$ 之间的差距衡量所需工具的作用范围，不能按猜想完成度解释。

**新输入正在核对。** [Karalis 与 Cleveland 预印本第 14–15 页](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=14)使用超过半水平的换序分布估计。若其特定上界能严格转到本题需要的五因子区域，倍率约为 3.442，就会排除上面的这个模型。还须独立核对换序与误差，并且仍需处理真实有符号和。

## 2　其他路线的保留结论

| 方向 | 能提供什么 | 关键局限 |
|---|---|---|
| 零点与平均 | [C1](round2/audit-c1.md) 和 [C2](round2/audit-c2.md) 给出频谱重建与短等差列上的控制 | 还可能留下孤立漏点 |
| 比值相关 | [频带](round2/c3-strip.md)与[倍数传播](round2/audit-progression-amplification.md)量化漏点所需的异常集 | 在项目全导子本原 Dirichlet GRH 输入下仍缺逐点界。项目输入本轮没有本地内核重放 |
| 算术张量 | [分组计数](round2/signed-upgrade.md)迫使某组有 33.615% 的超额。另一套参数把共享因子二阶矩上界降为 32.30271 | 前者缺统一上界，后者须小于 1，两套参数不能相拼 |
| 实际素数尾部 | [半素数贡献与尾部](round2/audit-c4c5.md)明确了缺的比较 | 尚不能把合数上界转成同一个偶数的素数尾部界 |
| 带指定小因子的子集 | [Hughes 的反射迁移](scout/hughes-reflected.md)和 [K1 简化](scout/audit-marked-window.md)可处理带指定标记的部分 | 用到预印本输入，剩下的未标记部分仍可能承担整个误差 |

目前只把独立核对通过的具体推导记作相应范围内的结果。发出的题供社区证明其中的有限或局部步骤。没有启动猜想证明的 Lean 整体构建，没有宣布完整解答或上传证明。
