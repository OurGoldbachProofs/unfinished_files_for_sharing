# 第七批｜出处与使用范围

- [BI](finite-interfaces.md) 用布尔格插值和独立伯努利分布在各节点的期望。奇阶剩余和的非负性在正文单独证明。仅对块内次数限制给最优性，不对任意全局模数约束作推断；没有学术优先权主张。
- [逐行分布](row-law.md)直接引用项目 [R25a](../../round25/correlation/original-rows.md) 的重区估计、轻区上界、乘法大筛与代理计算。其一素数分支见 [Hughes v1](https://arxiv.org/html/2612.15815v1) 的 Theorems 12、36；二、三素数分支还依赖项目 [R24a](../../round24/correlation/shift-two-coefficient.md) 和 [R24c](../../round24/correlation/one-window-tail.md) 对该文 §8 证明和短筛的转用。R24a 面向长变量的输入参照 [OpenAI 论文原始版本 §2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Prime-Predecessors-with-an-Even-Number-of-Prime-Factors-September-17-2026/build/sections/02-long-prime.tex#L8-L21)。没有把本批结论归为文献直接定理，亦未重新验证全部上游证明。
- [DG 的模型计算](arithmetic-targets.md)使用 R25a 的常规大筛和 Siegel–Walfisz 输入。低导子部分展开 Vaughan 恒等式，说明一侧保留真实素数标签时如何处理乘子中的最大素数。高导子部分在 h 上同余类的两个平移不同，要先固定与 d 相同的那部分导子，不是直接丢掉 h+2 上的特征。未确立真正的伸长范围有号替换。LC 中的常数由 Buchstab 标准微分方程和素数乘积给出校准，不是为了假定两个事件独立。
- 不向外部服务传送本地未公开材料；这里列的是项目沿用的特定版本和证据入口。未把上游 Lean 声明、站点题名或网页作者身份当作证明。
