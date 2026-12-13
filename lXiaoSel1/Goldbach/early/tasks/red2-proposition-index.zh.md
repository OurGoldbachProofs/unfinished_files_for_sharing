# 哥德巴赫 Red2 全部拆题与评分

红二有三种走法。可以从 A、B、C 三个有符号估计推出矛盾，可以只数剩下的两类合数，也可以按红二原题直接寻找超限窗口。前两种共用中央五次根粗筛。六张经典引理卡与最底层的双线性估计供前两种走法复用。从充分大偶数接回完整冻结命题，另有一段有限覆盖要交付。

**评分读法。** 无条件强哥德巴赫取 100 分。分数是 Astra 对当前剩余工作量与数学难度的主观估计，不表示成功率。★ 是这次汇总对原先未单列评分的项目所作的估计。已证定理的分数衡量把它用到当前题面的难度。一个区间若只有共同的总额，表中保留共同分数，因为单片的难度取决于究竟分给它多少余量。[初次拆题](red2-missed-target-split.zh.md) · [六张经典卡与旧版评分](red2-abc-classical-lemmas.zh.md) · [逐点计数路线和证明细节](red2-merged-recursive-task-sheet.zh.md)

## 1　根命题与共同记号

**Red2，100 分，主站待证。** 设 $N\ge4$ 为偶数。若 $N$ 没有任何素数加素数的表示，则原题要求在全部真实素数 $p<N$ 上找到一个合法窗口和一类权，使加权和的绝对值严格超过
\[
S_N=\pi_{<N}/\log\log(N+16).
\]
窗口取 $l<p\le u$、$p\equiv r\bmod q$、$d^2\mid N-p$，其中 $0\le l\le u\le N$，正整数 $d,q\le\log(N+2)$，$0\le r<q$。令 $m=(N-p)/d^2$，两种许可权为 $(-t)^{\Omega(m)}$ 和 $\mu(m)t^{\Omega(m)}$，$0\le t\le1$。蓝组已证所有充分大偶数的这些窗口都不超限，因此，在充分大范围证明红二即可排除所有漏点。[冻结原题](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · [蓝组定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e6b4efa34a9ef792fc51b7735a47019b8856c593/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331)

对同一充分大偶数 $N$，写 $n=N-p$。$C_j$ 是 $N/3<p<2N/3$、$p$ 为素数、$n>1$、最小素因子 $P^-(n)>N^{1/j}$ 的集合。令 $M=\#C_5$，$B_i$ 为 $C_5$ 中 $\Omega(n)=i$ 的数目，$\Omega$ 按重数计，$P=B_1$ 是中央双素数表示数。$D_{\rm all}$ 数 $C_5$ 中所有非平方自由补数；$D_3$ 只数其中恰有三个素因子且有重复的补数。对互异三因子 $n=uvw$，始终按 $u<v<w$ 排序。$T_0$ 数 $(uv)^{12}\le N^5$ 者，$T_h$ 数 $(uv)^{12}>N^5$ 者。

为排除漏点，解析估计只须对假设没有任何双素数表示的 $N$ 成立。若要在**每一个**充分大偶数上声称 $P\ge M/60$，就要在每一个这样的 $N$ 验证相应输入。下文写 $o(M)$ 均指对允许的目标一致。

## 2　当前直接计数路线

由粗筛限，$P+B_2+B_4+D_3+T_0+T_h=M$。已证量与剩余目标如下。

| 命题 | 难度 / 100 | 答案及作用 |
|---|---:|---|
| $B_4\le M/20$ | 5（接入） | 仓库已证，含重复因子。也是旧 A②+B② 的现成答案。 |
| $T_0\le M/20$ | 5★（接入） | 仓库已证。阈值等号归这一侧。 |
| 对任意 $\epsilon>0$，充分大时 $D_{\rm all}\le\epsilon M$ | 5★（接入） | 仓库已证，可取 $D_3\le M/300$。 |
| $M\ge c\,ND(N)/\log^2N$，某固定 $c>0$ | 5★（接入） | 仓库已证。$D(N)=\prod_{\ell\mid N,\ \ell>2}(\ell-1)/(\ell-2)$，乘积遍历素数。 |
| 在每个充分大假设漏点证明 $B_2+T_h\le22M/25$ | **100** | 待证。若成立，漏点上也有 $P\ge(300-264-15-15-1)M/300=M/60>0$。 |
| 由上述量及精确分割推出 $P\ge M/60$ | 5★（数值组合） | 有理不等式的条件推论已过 Lean，解析前提保持显式。 |

[四因子定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/55e72374e57f7f17b7fd947f481b090706a33344/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) · [小乘积定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/493b5e81324800c57fce3a98d21293e1f85d5555/lean/Conjectures/Cuts/Task9a36d10665c8c73aa181120c.lean#L2366) · [非平方自由定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/3522d472eb32db7bb29f019729cd91656ade0e77/lean/Conjectures/Cuts/Task8abdb25a2b9c6aa06ea8ab0c.lean#L37) · [带局部因子的质量下界](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b301a6be695a57617e46215bc647d2fffd60cf42/lean/Conjectures/Cuts/Task5c514d8d7d64531c61763ac6.lean#L407) · 条件数值推导

### 三组可互换的逐点条件

任选一行，同一行两项须合用。每个数字是该项的独立评分。

| 二因子命题 | 大乘积三因子命题 | 对这个 $N$ 的推论 |
|---|---|---|
| $B_2\le19M/30$，90 分 | $T_h\le37M/150$，90 分 | $P\ge M/60$ |
| $B_2\le11M/20$，95 分 | $T_h\le33M/100$，85 分 | $P\ge M/60$ |
| $B_2\le19M/30$，90 分 | $T_h\le(1/4-\delta)M$，某固定 $\delta>0$，90 分 | 取 $D_3\le\delta M/2$，得 $P\ge(1/60+\delta/2)M$ |

若真有漏点，则 $P=0$，三个已证上界迫使 $B_2+T_h\ge269M/300$；要证的 $22M/25=264M/300$ 会与它冲突。上述五个独立阈值均待证。第二行的二因子界、第三行的大乘积界都有同题主站工单。第三行允许任意固定正 $\delta$。[二因子原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-8a774267dac296d72df153ce) · [大乘积原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-a44fe3d7814ead8dcf4dfb67)

### 上一版按全部三因子计数的四种方案

这四行只扣 $B_4\le M/20$，于是不分 $T_0,T_h,D_3$ 也可以验收。每行整体都能排除大漏点，按父题的 100 分理解；个别条件按表中标注评分。

| 同一个 $N$ 上的条件 | 在该 $N$ 得到的下界 |
|---|---|
| $B_2\le11M/20$（95）且 $B_3\le3M/10$（90） | $P\ge M/10$ |
| $B_2\le19M/30$（90）且 $B_3\le3M/10$（90） | $P\ge M/60$ |
| $B_2\le11M/20$（95）且 $B_3\le23M/60$（85★，放宽版） | $P\ge M/60$ |
| $B_2+B_3\le14M/15$（100，漏点版） | $P\ge M/60$ |

另有一条已核对的条件组合（5★ 分）。记 $L=\sum_{p\in C_5}\lambda(N-p)$，仓库恒等式为 $2P=M-L-2B_3$。在 $M>0$ 且 $L\le M/2$ 时，$B_3<M/4$ 足以给出 $P>0$。在 $L\le M/2$ 这个输入下，$M/4$ 是三因子数的临界值，允许两处同时取等就只能保证 $P\ge0$。这条恒等式的两个解析输入仍待证。[桥恒等式](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/bc079c289aeb68e72d51cefb41f71dac3a6fd677/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · 旧版四组算术检查

## 3　原来三道 A、B、C 及其八个子题

| 一级命题 | 评分 | 要证明什么 |
|---|---:|---|
| A　中央六次根 Möbius 和 | **95** | $A_N=\sum_{p\in C_6}\mu(N-p)\le M/6$。完整前缀题若成立，可取中央区间两端，分别使用 $M/12$ 的误差。 |
| B　由六次根收紧到五次根的损失 | **85** | $B_N=-\sum_{p\in C_6\setminus C_5}\mu(N-p)\le M/6$。本题允许不同最小素因子层互相抵消。 |
| C　三个素因子的总比例 | **90** | $B_3\le3M/10$，包括 $r^2s$（$r,s$ 为不同素数）及 $r^3$ 型的补数。 |

三项目前均待证。A、B 也可合并为 $A_N+B_N\le M/3$（约 **95★ 分**，还须与 C 合用）。利用 $D_{\rm all}\le M/30$ 得 $L\le A_N+B_N+D_{\rm all}\le11M/30$，再用 C 得 $P\ge M/60$。[A 的相关工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-mobius-sixth-prefix) · [B 的相关工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-mobius-least-factor-strip) · [C 的原工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-triples) · 条件拼接 Lean

$F_j$ 数 $C_6$ 中平方自由且恰有 $j$ 个素因子的补数，$S_j$ 数窄带 $C_6\setminus C_5$ 中的同类补数。$F_2^{\rm bal}$ 为 $F_2$ 中可写成 $rs$、$r<s$ 且 $r\ge N^{499/1000}$ 的部分。对 C 的四区，$X_i$ 是真实的互异三因子计数，$H_i$ 是原工单离散模型的总量。它对满足该区条件、$(uv,N)=1$、$N/3<uvw<2N/3$ 的素数 $N^{1/5}<u<v<w$ 加总 $2C_{\rm twin}D(uvN)/\log(N-uvw)$。$C_{\rm twin}=\prod_{\ell>2}(1-1/(\ell-1)^2)$，乘积遍历素数。$X_i$ 另要求 $N-uvw$ 为素数。下表 C 的 $\epsilon$ 为任意固定正数，阈值可依赖 $\epsilon$。

| 子题 | 精确交付 | 分数与状态 |
|---|---|---|
| A① | $F_2-F_2^{\rm bal}-F_3-F_1\le M/12$ | **95**，待证。漏点上 $F_1=P=0$。 |
| A② | $F_4-F_5\le M/24$ | **80**，单独命题待证。 |
| B① | $S_3-S_2\le M/8$ | **85**，待证。 |
| B② | $S_5-S_4\le M/24$ | **70**，单独命题待证。 |
| C① | $u^4\le N,\ uv\le N^{5/12}$ 上 $X_1-H_1\le\epsilon M$ | **80**，精细余项待证。这里只有 $X_1=T_0\le M/20$ 已有答案。 |
| C② | $u^4\le N,\ N^{5/12}<uv\le N^{1/2}$ 上 $X_2-H_2\le\epsilon M$ | **85**，待证。 |
| C③ | $u^4\le N,\ uv>N^{1/2}$ 上 $X_3-\tfrac65H_3\le\epsilon M$ | **90**，待证。 |
| C④ | $u^4>N$ 上 $X_4-\tfrac65H_4\le\epsilon M$ | **90**，待证。此时 $uv>\sqrt N$ 自动成立。 |

有两处可合并。第一，$F_5=S_5$，故 A②、B② 左端之和为 $F_4-S_4\le B_4\le M/20$，已经超过所需的 $M/12$ 强度，接入 **5 分**。第二，令 $G_j=F_j-S_j,\ Z=S_3-S_2$。A① 左端为 $G_2-F_2^{\rm bal}-G_3-P-Z$，B① 左端为 $Z$。若只验收两者之和，$Z$ 严格相消，需要 $G_2-F_2^{\rm bal}-G_3-P\le 5M/24$。恒等式 **15 分**，剥离半素数端点 **35 分**，中央半素数主体约 **90 分**。保留原符号的逐点比较约 **95 分**。[八项原始题面与合并关系](red2-abc-classical-lemmas.zh.md)

## 4　六张有文献的经典引理卡

| 卡 | 命题或验收输出 | 难度 / 100 | 已有答案到哪里 |
|---|---|---:|---|
| 1 | $A_N=-F_1+F_2-F_3+F_4-F_5$，$B_N=-S_2+S_3-S_4+S_5$，$F_5=S_5$ | **15** | 唯一分解与 Möbius 公式已有，当前支撑的有限分割可据此证明。 |
| 2 | 按 $s=P^-(N-p)$ 唯一写 $N-p=sb$。$B_N$ 等于 $\sum_{s,b}\mu(b)$，其中 $s$ 为素数，$N^{1/6}<s\le N^{1/5}$，$b>1$，$P^-(b)>s$，且 $N-sb$ 是中央区间的素数 | **25** | 带权 Buchstab 恒等式已有经典依据，符号和严格端点需对齐。 |
| 3 | 对任意 $\epsilon>0$ 证 $M\ge(\tfrac83\log(3/2)-\epsilon)\Theta$，其中 $\Theta=C_{\rm twin}D(N)N/\log^2N$。下游使用 $M\ge16\Theta/15$ | **70** | 经典线性下筛有输入。PR #8236 已提出同一目标，精确常数仍待完成。 |
| 4 | 在固定 $r\ge N^{499/1000}$ 的支撑上证 $F_2^{\rm bal}<\Theta/24$，再用卡 3 得 $F_2^{\rm bal}\le M/24$ | **30** | 已有陈氏切换定理，固定参数与互素条件可匹配。 |
| 5 | 定义 $\Delta_q(N)$ 为所有既约余类、所有端点 $2\le y\le N$ 的素数计数误差最大值。对任意 $A>0$，$\sum_{q\le N^{1/3}}\Delta_q(N)\ll_A N/\log^A N$，再转到有界变差权 | **60** | 最大端点 Bombieri–Vinogradov 与 Abel 引理有源码；本题四区的应用需实例化。 |
| 6 | 把四个模型换成对数坐标积分 $I_i$，验收 $\sum_i\kappa_i I_i<1581/5000$，$\kappa=(1,1,6/5,6/5)$，并控制离散到积分的统一误差 | **50** | 有理数上和脚本实跑为 $392971975489/1250000000000$。统一离散余项和 Lean 录入仍需完成。与卡 3 合用时，主项的预算是 $(0.2964375+o(1))M$，C 的真实计数另需四区余项。 |

[六卡与所引经典原文](red2-abc-classical-lemmas.zh.md) · [Bordignon–Johnston–Starichkova，定理 6](https://arxiv.org/html/2207.09452v6#Thmtheorem6) · 四区有理证书 · [显式质量与四区模型提案](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/8236/files)

## 5　85 分以上题再拆到哪里

**半素数。** 写 $N-p=rs$，取较小素因子 $r\le s$。有三条边界命题可先处理。平方 $r=s$ 至多 $M/900$（5★ 分，已证非平方自由界）；对某一固定 $1/3<\alpha<3/8$，$N^{1/3}<r<N^\alpha$ 至多 $M/900$（约 35 分，薄带定理加质量下界）；对某一固定 $3/8<\beta<1/2$，$r<s,\ r\ge N^\beta$ 至多 $M/900$（约 35 分，陈氏切换加质量下界）。即使平方与薄带重叠，并集仍至多 $M/300$。这里的 $\beta$ 可按误差选择。经典卡 4 另有固定 $499/1000$ 的验收。[三处接入的证明与来源](red2-merged-recursive-task-sheet.zh.md)

半素数的三个余段都保留 $r<s$。令 $x=\log r/\log N$。写“再切于”时中间等号归左。

| 上层题 | 下一级的实际范围 | 最终交什么与评分 |
|---|---|---|
| $B_2$ 的低段 | $1/5<x\le1/3$，再切于 $x=1/4$ | 六片共用二因子上界。弱方案整组 **90**，紧方案整组 **95**。 |
| $B_2$ 的中段 | $\alpha\le x<3/8$，再切于 $x=(\alpha+3/8)/2$ | 同上。仓库已有覆盖原中段的未解 $13M/100$ 工单。 |
| $B_2$ 的高段 | $3/8\le x<\beta$，再切于 $x=(3/8+\beta)/2$ | 同上。仓库已有覆盖原高段的未解 $26M/100$ 工单。 |
| B① 的两片 | $N^{1/6}<s\le N^{11/60}$ 与 $N^{11/60}<s\le N^{1/5}$ | 两片各统计平方自由的“三因子数减二因子数”，单边上界之和 $\le M/8$。最小因子重编号 **25**，两片的有号余项约 **85**。 |
| C② 的两片 | 在 C② 内，再切于 $uv=N^{11/24}$ | 排序与端点接入 **25**。模型系数 1。两片有号余项合计 $\le\epsilon M$，约 **85**。 |
| C③ 的两片 | 在 C③ 内，再切于 $uv=N^{9/16}$ | 整数端点与模型主项 **50**。模型系数 $6/5$。两片有号余项合计 $\le\epsilon M$，约 **90**。 |
| C④ 的两片 | 在 C④ 内，再切于 $u=N^{7/24}$ | 计数嵌入 **25**，平滑主项 **50**。模型系数 $6/5$。两片有号余项合计 $\le\epsilon M$，约 **90**。 |

若给半素数六片分别交付 $\#\text{第 }i\text{ 片}\le b_iM$，固定的 $b_i$ 之和达到下列上界便够。目标 $11M/20$ 对应 $\sum b_i\le164/300$，目标 $19M/30$ 对应 $\sum b_i\le189/300$；其余 $1/300$ 已留给三块边界。两档总额都待证。原题单只规定总额，六个 $b_i$ 的具体取值要由分片估计支持。

若走直接计数路线，三因子六片仍复用 C②③④ 的区间。把各片的真实个数加总便是 $T_h$，最终只要求合计达到 $37M/150$、$33M/100$ 或 $(1/4-\delta)M$ 中选定的一种。六片的独立配额同样未冻结。若走旧 C 路线，则每一大区须分别完成上一表的模型余项。[半素数中段原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-5ce05f31975318305a6ac258) · [半素数高段原题](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-7c5686ed315ecc9eea9db24c)

## 6　各分区共用的最底层命题

取前缀 $t=r$ 或 $t=uv$，末因子 $w$ 为素数，令 $m=N-tw$。下列子题处理 $m$ 是否为素数，并保留被检验区域的原符号。

| 子题 | 命题或验收条件 | 难度 / 100 |
|---|---|---:|
| 移动端点与高次素数幂 | 保留 $w$ 随 $N,t$ 变化的区间，把 $1_{\mathbb P}(m)$ 换成 $\Lambda(m)/\log m$。每区误差 $O(\sqrt N\log N)=o(M)$ | **25**，已有纸面推导 |
| Vaughan 分解与小模数 | 取 $U=V=\lfloor N^{1/16}\rfloor$，前两项模数 $d\le N^{1/8}$。用最大端点 BV 与 Abel 将它们换成合适的素数密度积分，总误差 $o(M)$ | **60**，基础定理有源码，本题应用为纸面 |
| 小模数主项 | 给每区算出上述带符号积分主项，连同移动端点误差与目标上界比较，保留能支付余项的常数 | **65**，尚需统一实例化与常数 |
| 双线性非均衡段 | 在剩余 Vaughan 项中令 $m=ah,\ k=\min(a,h)$，保留 $k=a$ 与 $k=h$ 两种系数位置。对 $k\le N^{1/3}$，给出该区、该 $N$ 上带原系数的单边界 | **85**，待证 |
| 双线性均衡段 | 对 $k>N^{1/3}$ 给出互补单边界。两段上界连同小模数主项及误差，必须合起来满足选定预算 | **90–95**，待证 |
| 二阶矩的对角、近距与大公因子 | 在短、长因子长度 $K,L$ 的二进区域中剔除 $z=z'$、$0<\lvert z-z'\rvert\le L/\log^{16}N$ 或 $\gcd(z,z')>\log^{16}N$。计入原系数后，这部分在 Cauchy 估计中的总成本是 $O(N^{3/4}\log^3N+N/\log^5N)=o(M)$ | **40**，有纸面计数 |
| 剩余远距项，$g=1$ | 写 $z=gb,\ z'=g(b+s)$，$\gcd(b,s)=1$，$\lvert s\rvert>L/(g\log^{16}N)$。给出原支撑的相关估计，计回所扣主项 | 非均衡 **85**，均衡 **90–95**，均待证 |
| 剩余远距项，$2\le g\le\log^{16}N$ | 在同样的远距条件下估计复数或实数权的相关项，保留公因子、Möbius 符号和同一个 $N$，使与 $g=1$ 的部分合起来达到上一层预算 | 非均衡 **85**，均衡 **90–95**，均待证 |

后两行目前是带共同验收预算的研究接口。单纯给未中心化的二阶和取绝对值可能保留正主项。交付时必须说明减去了什么、如何加回，以及由此给原始双线性和省出了多少。[具体求和式与误差推导](red2-merged-recursive-task-sheet.zh.md) · [Vaughan 的点值分解](https://github.com/goldbach-proofs-resources/goldbach-grh-circle-toolkit/blob/1958535655a8395b99eabe52f659283f05d7565f/lean/GoldbachCircleToolkit/PrescribedResiduePacketsAC.lean#L422) · [Ford–Maynard](https://arxiv.org/abs/2407.14368)

## 7　窗口见证与有限段

| 命题 | 难度 / 100 | 已知情况 |
|---|---:|---|
| 小因子定位 | **60★** | 设 $Y=\exp((\log\log N)^4)$，$E_N$ 数所有素数 $p<N$ 中 $N-p$ 没有不超过 $Y$ 的素因子的项（含 $N-p=1$）。证 $E_N\ll N/(\log N(\log\log N)^2)=o(S_N)$。现有本地容斥与 Mertens 纸面推导。 |
| 同一漏点产生窗口见证 | **100★** | 令 $U_N(w)$ 为合法窗口 $w$ 只保留含小素因子补数后的同权和。证存在固定 $\delta>0$，使每个充分大漏点都存在 $w$ 满足 $\lvert U_N(w)\rvert\ge(1+\delta)S_N$。待证。有 $\lvert W_N(w)-U_N(w)\rvert\le E_N$ 时，这足以给出原题的严格越界。从一个实际超限窗口反推只能得到 $\lvert U_N(w)\rvert>S_N-E_N$，正裕量是额外的充分条件。 |
| 从 $N=4$ 衔接到渐近阈值 $K$ | **20★**（已有匹配的可用证书时核对覆盖）；一般情形随 $K$ 和证书形式 | 逐偶数给出 $4\le N<K$ 的素数对，是完成冻结 Red2 的一种充分证书。已有发表的计算覆盖到 $4\cdot10^{18}$。要实际接上，须有本证明的有效 $K$，并证两段覆盖相接。已发表的计算范围与本题可直接导入的证书还须分别核实。只求充分大偶数时可以停在渐近结论。 |

[窗口推导与合法权](red2-missed-target-split.zh.md) · [Oliveira e Silva、Herzog、Pardi 的有限验证](https://sweet.ua.pt/tos/bib/4.12.html)

签收时可核对三类证据。平台的“已证”按本次取得的主站目录快照及原 Lean 声明填写。条件组合的Lean 输出和经典卡 6 的整数计算各自只覆盖其明确的结论。M4 负责目录的双向查漏和交叉核对，评分由 Astra 给出。本次清单核对记录
