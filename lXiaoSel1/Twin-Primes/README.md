# 孪生素数 · 固定差 2

[项目总览](../README.md) · [研究路线](ROUTES.zh.md) · [分轮与社区题稿](ROUNDS.md) · [工作日志](status.md) · [R111 复算](REPLAYS-111.md) · [补遗复算](REPLAYS-113.md) · [文件索引](CATALOGUE.md)

**截至 2026 年 12 月 14 日美东 02:38，R113 已收尾。无条件孪生素数猜想仍未在本项目中得到证明。** 目标是找到无穷多个素数 $p$ 使 $p+2$ 也是素数。允许差值改变的[有界素数间隔](../Bounded-Gaps/README.md)另列。

## 本次更新

[R112](round97/brainstorm-r112/exchange-r112-final.zh.md) 保留两端的符号和素数标签，可估计分解中的一个局部项。把其余项和重复计数放回去，尚不能降低全量上界。见[原始推导](round97/brainstorm-r112/attack.md)、[反向检查](round97/brainstorm-r112/red-adjudication.md)和[角点复算](round97/brainstorm-r112/recompute.md)。

[R113](round97/brainstorm-r113/exchange-r113-final.zh.md) 在八个素因子对应的区域里找到了两块不相交的子区域。两笔贡献可在同一参考积分里相加、一次转移，把 R111 的上界从 4.73557249735470 降至 **4.73557242155150**。采用向上舍入的旧端点，只计至少 $7.58032\times10^{-8}$ 的改进。仍缺真实素数样本上的有号估计。见[逐点不等式](round97/brainstorm-r113/attack.md)、[独立计算](round97/brainstorm-r113/recompute.md)、[交叉复核](round97/brainstorm-r113/red-adjudication.md)和[复跑输出](REPLAYS-113.md)。

另一条[高斯角的逐点判据](round97/brainstorm-r113/invent-blind.zh.md)还需要同一素数样本上的平均估计。[代数检查](round97/brainstorm-r113/invent-algebra-review.zh.md)不提供这一步。此补遗没有新增 Lean 验收或主站题目。

## 理解前置推导的三个入口

1. [R111 中文数学稿](round97/brainstorm-r111/exchange-r111-final.zh.md)把全量上界、局部条件和另外两条探索路线放在同一组定义下比较。
2. [长合数模数的归约](round97/lead/deconvolve.md)解释哪条估计足以证明原题，以及为什么必须在同一列尺度上使用两个估计。
3. [L48 与 LD71 复核](round97/brainstorm-r111/recompute-extra.md)给出六素层计数的适用前提、边界修正和第二种算法。另有[实际复跑结果](REPLAYS-111.md)。

## 现有估计能推出什么

取 $X<n\le 2X$，令 $P$ 为素数指示，$H=\mathfrak S X/\log^2 X$，$B_X=H^{-1}\sum P(n)P(n+2)$。全程保留右端为真素数的条件。$M_X$ 是[原式 第 1 节](round97/lead/deconvolve.md)中的有号长合数模数和，保留 $m=1$。其中 $z$ 固定为[原筛权中的参数](round97/lead/smooth.md)。

沿用各稿列出的解析输入，内部纸面推导分别给出

$$
\liminf_{X\to\infty}\bigl(M_X+(1+z^2)B_X\bigr)>2.17586184757,
\qquad
\limsup_{X\to\infty} M_X\le 4.73557242155150.
$$

若能另证 $\liminf M_X\le 2.17586184757$，在使 $M_X$ 接近下极限的同一列尺度上，第一式就迫使 $B_X$ 保持正下界。**这一步尚缺。** 第二式比这条充分线高约 2.55971。两个界之差只衡量当前推导的差距，不能用来估计实际素数对数或研究完成比例。

|R111 中的工作|核对到哪一步|仍需证明|
|---|---|---|
|[六素层的计数改进](round97/long-divisors/six-credit.md)|在同一短平方估计中扣除一次，沿用已复核的保守常数。原稿写作时待核，后续见[独立计算 第 3 节](round97/brainstorm-r111/recompute-extra.md)。|怎样在原权重上进一步控制有号合数项。|
|[带两个素因子标记的局部估计](round97/lead/diagonal.md)|[两套网格](round97/brainstorm-r111/red-recompute-review.md)支持把一个局部充分条件放宽到 $\limsup\mathcal C_X\le0.000911$。|真实复合余商的有号和能否满足这个条件。即便成立也只处理一个局部项。|
|[把素数轴改写成偶数个素因子的合数层](round97/brainstorm-r111/attack.md)|[复核覆盖第 2、3 节](round97/brainstorm-r111/red-attack-review.md)。|在 $pqu+2=rs$ 中保留 $u$ 的素性，仍能否控制[第一个窄盒](round97/brainstorm-r111/attack-external01.md)。|
|[乘法表的四个角](round97/brainstorm-r111/invent-blind.zh.md)|[公式复核](round97/brainstorm-r111/red-blind-formula-review.md)核对了中心化和充分条件。|真实矩形的四点相关估计仍未知。[五倍近邻方案](round97/brainstorm-r111/invent-fusion.zh.md)也尚未给出所需的有号节省。|

## 怎样查旧记录

R01–R96 对应同号目录。R97 后，研究汇报轮次继续增加，多条推导保留在 [round97](round97/) 下，文件标题还沿用 R97 子编号。R111 至 R113 各有独立子目录。请按[时间索引](ROUNDS.md)或[证明步骤](ROUTES.zh.md)进入。社区第 1–65 批是研究题稿，批号与主站正式题号不同。

内部纸审、有限计算和 Lean 验收分开记录。这里没有重编整套 Lean，也没有把引用的每份预印本从头复证。旧版的 [R84 联合估计](round84/repository/joint-review.md)、[R85 补稿和复核](round85/repository/corner-review.md)、[傅里叶方法](route-fourier/README.md)和[第 74 轮的问题](round74/lead/expert-question.zh.md)均保留。
