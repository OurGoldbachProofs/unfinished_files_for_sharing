# OpenAI/math 的工具到底帮到了哪一步？第十轮第一份源码交接

**结论：有一项已用到真实差 2 的求和中，孪生素数猜想仍未解决。** 最有用的不是泛泛的“相关性会抵消”，而是 007 里带定量节省的两条仿射直线定理。它能处理我们把差 2 写成乘积后的一部分行。没有证据把这个结论直接推到全部行。

版本：[openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)。本地只读 Lean 源，推导在纸面。没有新开孪生猜想的形式化，没有独立重放 Lean 内核，也没有把作者的比较器配置当验证结果。

## 1. 具体算了一条什么样的行？

把相邻两个奇数写作 \(m=Bd\)、\(m+2=Qe\)。例如 \(B=3,Q=5\)，就有
\[
 5e-3d=2,\quad d=10k+1,\quad e=6k+1.
\]
要控制的不是找出这些 d、e 本身是否为孪生素数，而是估计 \(\mu(10k+1)\mu(6k+1)\) 的正负抵消。它们是原始素数计数经除数展开后的真实一项。这里 \(\mu\) 在有重复素因子时为零，\(\lambda\) 则只看素因子总数的奇偶。

* **直接用的声明**：[OAI.OrdinaryTwoPointCorrelations.liouville_log_saving，FinalMain.lean 第 10–16 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L16)。它直接调用 [OAI.TwoPointCorrelations.liouvilleLogSaving](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Main.lean#L10-L11)。量词是先给绝对 \(c>0\)，再对每对固定、正斜率、交叉乘积不等的仿射式给依赖这对式子的常数 C，最后对所有 \(Y\ge3\) 给 \(CY/(\log Y)^c\) 的界。
* **怎么接上**：代入 \((10,6,1,1)\) 时行列式是 4，内部转成模 60、起点 6、差 4 的等差级数。两个值同时除以 2 后正好回到差 2。为避免把 \(\mu\) 当作 \(\lambda\)，先筛去小于等于 K 的素数平方。每个剩余类仍有非零行列式；大素数平方的总误差是 \(O(Y/K+\sqrt Y)\)。先固定 K 再令 K 变大。
* **为什么原先不能直接套**：原除数权有两重 \(\log X\) 损失。我们把整个恒等式的权改为 \(\log(m/d)\log((m+2)/e)=\log B\log Q\)，重新核了短除数主项和中间区间。这样固定行没有随 X 增长的额外损失。任意固定有限矩形的行和绝对值之和是 \(o(X)\)，进一步可以选一条没有指定速度的增长阈值。[完整推导及实际调用链](007-fixed-fibers.md)，另席独审通过。
* **多走一步属于我们的纸面改证**：沿 007 内部的进程、删去、中心化及谱估计逐项追参数，得到 \(T=(\log X)^{c/56}\) 时 \(B,Q\le T\) 的总误差是 \(O(X(\log T)^2/(\log X)^{c/56})=o(X)\)。[增长模数证明](../correlation/lean007-progression.md)经另一席纸面审查。这不是原 Lean 最终定理逐字给出的结果，且 \(c=1/(1200WA), A\ge1000,W\ge10\)，增长极慢，不能据此做完成百分比。
* **还差哪里**：\(B,Q>1\)、\(BQ<5X^{0.98}\) 中，至少一个参数大于 T 的众多行仍未付清。要在无穷多个尺度证明余项不低于 \(-(S-\epsilon)X\)，其中 \(S=2\prod_{p>2}(1-(p-1)^{-2})\)。一条条固定行有节省不等于整个移动族可以求和。[另一条长除数展开](../literature/determinant-two-liouville.md)把困难精确指向随模数移动的选择条件和四点相关，也没有声称这个界已得到。

## 2. 到底读到了什么程度？

| 对象 | 本轮交付 | 不代表 |
|---|---|---|
| 全仓路径和源码 | 全部 211,642 条 .lean 路径，211,602 个不同 blob，2,152,178,537 字节、37,857,506 源行。其中 OAI 210,925、ComparatorChallenges 715、入口 2；NumberTheory 42,810 | 不代表人工读完 3,785 万行 |
| 词法索引 | 4,549,675 次声明/命令命中，含定义、实例、例子等；587,399 条 import 记录 | 不是 454 万个新定理，不是内核对象数 |
| 007 真正引用 | [带源码行号和可点击地址的合并表](007-uses.tsv)：两个专项表 71 和 68 条，按调用者与被调用者去重后 105 条，涉及 79 个文件。按这张表从 liouville_log_saving 可顺链走到其中 100 条，其余 5 条是相邻 Elliott/MRT 的旁证 | 不是只查文件名，也不是全部传递依赖 |
| 007 导入范围 | 完整 import 闭包摘要从 FinalMain 可达 1,539 个本仓文件。局部 TwoPoint 专扫 1,466 文件不是同一统计。仅从 OAI.lean 入口遍历会漏掉该 FinalMain | 编译器解析、内核重放和外部依赖验收都另算 |
| 风险 | 631 个去注释后的 sorry 词法命中均来自题面比较目录。OAI 中未见直接 sorry、sorryAx、axiom 词法命中。全库 1,578 处 opaque 等须逐条辨析；007 上述闭包的重点风险列为零 | 不能由 grep 宣称无任何公理依赖或整仓验证通过 |

**为什么这与“找出全部新数学工具”仍有距离？** 机器索引全覆盖只解决了“有哪些源码入口”。数学上的新旧归属、是否真在某个最终证明中使用、对差 2 有无足够强的量词，要沿证明逐项读。当前最深的人工线是 007。谱、筛、电路、短区间等子路径分开列，其他分支的试用和受限条件继续登记；不得把 mathlib 的既有结论或传统工具的新形式化称作首次数学发现。

## 3. 本地 Codex 从哪查？

1. 先读 [固定行推导](007-fixed-fibers.md)和[增长版](../correlation/lean007-progression.md)。对照 [71 条实际使用](../correlation/lean007-paths.tsv)与[68 条谱及相关分支](../red/lean007-spectral-paths.tsv)，合并脚本只去重和加链接，不生成新的调用证据。
2. 机器底表依次为分母、计数和摘要哈希、图统计、Git 树、逐文件、声明、导入、风险、词法解析例外。大表按需流式解压，不要直接当作通读稿。
3. 题面与源码目录、外部依赖版本、候选名称、opaque 与 constant是查下一层的入口。公开页面与本地证据均以 SHA 固定，不混入主分支后续变动。

## 4. 不混算的资料

[Lichtman 有限域两条证明与整数边界](../../round09/literature/lichtman-trace-and-obstruction.md)、[整数长除数原稿](../../round09/lead/power-fibers.md)和 [BFI 短段估计](../../round09/literature/integer-short-cap.md)是独立论文或纸面工具。它们不是 OpenAI Lean 声明数的一部分。本稿记录第一次验收，不把后续未经复核的候选升级为结论。
