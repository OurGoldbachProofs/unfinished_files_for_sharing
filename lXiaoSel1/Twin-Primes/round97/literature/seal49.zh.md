# 文献席 R97 截止交接（停在 L48 已审、L49 候选）

所列为 SHA-256 前缀，均是本地纸证或数值重放，不是 Lean 内核证书。

1. [L48](pair-square.md) **CA0530E0**；[重放](pair-square97.py) **FEA3CEDE**。lead、corr 非作者独核及重放过。此前 [LD68](../long-divisors/tagged.md) EED686B7、[LD70](../long-divisors/partners.md) 0E49DA0B，输入 R97m (5) 与前稿 K 真筛上包。真正可报：每方向分别，原 m=1 保留，limsup(M+1.36067B+.175[V₃])≤4.75196507610；第二式还带 −.175[V₄]，不可丢项重报。第一式距 2.17586184757 远，未给正孪生下界。
2. [L49](clash.md) **7A857CA9**；[重放](clash97.py) **779CE908**。封存待独核，不能并表。作者自查已撤回 dt dz/z 均分，改用 1/(i+1)；首行不动 L48 原权，三标另行改变 Ω≥6 的偶项，若有六素新退项须检查支撑。接手时按稿末检查点复核，再决定是否采用。未启动新增分支。
3. 已检版本（不是实时跟踪）：[L44](du-collar.md) AA9A1360 用 [Du e1ea58c8ea399930b83ffe621da50eb170a8d50d](https://github.com/429349613/fq-char2-superpoly-chowla/tree/e1ea58c8ea399930b83ffe621da50eb170a8d50d) 的 claim ledger 及 main.tex L648–704、1091–1112，整数迁移不复审特征二。[L45](projection.md) B609D473 查 Hexagon [2612.01597v1](https://hexagonmath.org/pdf/2612.01597v1)、[2612.01708v1](https://hexagonmath.org/pdf/2612.01708v1)、[2612.00985v1](https://hexagonmath.org/pdf/2612.00985v1)；已付补空间，不付原整除投影。[L46](layer-phase.md) C1F31CAC、[L47](adaptive-phase.md) 5E35B300 依 [Hughes 2612.15815v1 Thms 12/36](https://arxiv.org/html/2612.15815v1) 的原量词与 L31 模型，奇层两号绝对量各大，不是未标净增。L44–47 的整数转接均已 lead、corr 非作者核过，未重新证明各上游。L48、49 不依这几篇新预印本。
4. 旁席已核到 lead z.7 §§1–2、corr LD70 §§1、3、repo AP §§1–2、sieve B64 §§2–3；B65 未核。重放 L48/L49 分别用 py -3 -B pair-square97.py、py -3 -B clash97.py，保留原层级相对路径。
