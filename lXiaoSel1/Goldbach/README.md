# 哥德巴赫 · 从早期筛法到固定偶数

[返回总览](../README.md) · [按目录查全部文件](CATALOGUE.md)

**建议先读 [V3 总结](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1900.zh.md)。** 假设存在一串越来越大的无解偶数，分段平方权的计算会强迫某个有号亏损超过 0.160694745。若能在同一串偶数、同一权重上证明它的上极限至多 0.1606，就得到矛盾。后一条上界仍然开放。其他路线采用不同的统计量，不能把常数直接相减。

## 1. 早期日志和路线来源

- [逐步研究台账](early/research_ledger.md) · [1+a 推导与判断记录](early/workers/unconditional-support-15/command-research-log.md) · [走向 1+1 的技术笔记](early/tasks/goldbach-one-plus-one-technical-notes.zh.md)
- [红二详稿](early/tasks/red2-status-detailed.zh.md) · [社区路线与奇偶障碍](early/tasks/red2-discussion-survey.zh.md)
- [早期路线综述](early/tasks/goldbach-routes-summary-20261210-final.zh.md) · [旧文献线索](early/tasks/old-literature-leads-20261210-final.zh.md)
- [固定偶数的前期试验](fixed-even/C-summary.zh.md) · [配对工具](fixed-even/E-goldbach-tools/public/README.zh.md) · [文献与源码检索日志](fixed-even/C-oai-0a7d702b/v3/scout/live-exploration.md)

## 2. 八个方向

|路线及推导|关键问题|复查|依赖数据|
|---|---|---|---|
|[1 · 零点、Mellin 与比值](fixed-even/C-oai-0a7d702b/v3/community-hour/1.zh.md)|有限高度转移后，固定模数的奇特征二阶矩能否严格压低？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-1.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/1.json)|
|[2 · 共同余因子与四标记](fixed-even/C-oai-0a7d702b/v3/community-hour/2.zh.md)|受限行上的 3.391153 与全尺度目标 1 的权重、覆盖范围不同，怎样补齐？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-2.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/2.json)|
|[3 · 双斜率同余与谱估计](fixed-even/C-oai-0a7d702b/v3/community-hour/3.zh.md)|同余换元修正后，混合尖点项还有多少相位抵消？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-3.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/3.json)|
|[4 · Jordan 乘积权](fixed-even/C-oai-0a7d702b/v3/community-hour/4.zh.md)|能否对一个固定阻尼参数控制两次反射素性带来的超额？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-4.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/4.json)|
|[5 · 奇偶反模型](fixed-even/C-oai-0a7d702b/v3/community-hour/5.zh.md)|什么真实素数信息能排除对照模型中的人为删点？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-5.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/5.json)|
|[6 · 仿射抽样与分段二次序列](fixed-even/C-oai-0a7d702b/v3/community-hour/6.zh.md)|抽样方差之外，两个补数共用参数时的条件均值怎样估计？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-6.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/6.json)|
|[7 · 混合行与全补数](fixed-even/C-oai-0a7d702b/v3/community-hour/7.zh.md)|哪些行能合并检验，哪些仍需独立控制？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-7.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/7.json)|
|[8 · 分段平方权](fixed-even/C-oai-0a7d702b/v3/community-hour/8.zh.md)|能否压低反设无解时强迫出现的有号亏损？|[意见](fixed-even/C-oai-0a7d702b/v3/community-hour/review-8.md)|[JSON](fixed-even/C-oai-0a7d702b/v3/community-hour/8.json)|

[按用途查工具](fixed-even/C-oai-0a7d702b/v3/community-hour/tools-1900.zh.md) · [OpenAI 论文和 Lean 源码对照](fixed-even/C-oai-0a7d702b/v3/community-hour/handoff-openai-lean.zh.md) · [一次同余修正](fixed-even/C-oai-0a7d702b/v3/round2/pair-dispersion-corrected.md)及[复查](fixed-even/C-oai-0a7d702b/v3/round2/audit-pair-dispersion-corrected.md)

## 3. 时间顺序与社区记录

2026-12-12 阶段快照按费城时间排列。前几篇保留了后续被修订的判断。

[15:11](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1511.zh.md) → [15:35](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1535.zh.md) → [16:02](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1602.zh.md) → [16:43](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1643.zh.md) → [17:11](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1711.zh.md) → [18:17](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1817.zh.md) → [19:00](fixed-even/C-oai-0a7d702b/v3/PROGRESS-1900.zh.md)

[公开题清单快照](fixed-even/C-oai-0a7d702b/v3/release97/closing/public-163.zh.md) · [其中的研究题](fixed-even/C-oai-0a7d702b/v3/release97/closing/research-22.zh.md) · [97 个候选逐项处理情况](fixed-even/C-oai-0a7d702b/v3/release97/ledgers/final/all-97.zh.md)。这些清单有交集，不能把数量相加。
