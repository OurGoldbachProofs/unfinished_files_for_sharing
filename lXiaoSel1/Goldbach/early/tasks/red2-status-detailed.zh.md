# 红二进展详解 · 三条路线、六个缺口和已经取得的改进

**现在走到哪里**　采用预印本 002 的解析估计，我们能给**每个充分大偶数**留下更多候选；要从中保证至少有一对真素数，还差对同一个偶数的估计。

~~~text
红二（100 分）　若一个偶数处处没有双素数表示，它必使一扇检测窗口超限
├─ 先排除所有充分大的无解偶数，以下三条路线取「或」
│  ├─ 路线 1　2.1.1（96 分，半素数）且 3.3.5（94 分，三个区域的超额）
│  ├─ 路线 2　2.2.1（93 分，半素数）且 3.1.5（87 分，六个区域的三因子）
│  │           前题可用 G1 且 G2 且 G3，后题可用 G4
│  │           或，直接用 G5 排除大无解偶数，跳过这两题的分项上界
│  └─ 路线 3　1.2.3（100 分，两类合数一起估）
└─ 且 G6　把大偶数结论接到从 4 开始的有限范围
~~~

“候选”指一个素数和它的补数。两数相加等于指定的偶数 $N$，都在中央三分之一内，补数的素因子都比 $N$ 的五次方根大。半素数指两个素数的乘积，允许两个相同。“超额”是真数减去按素数密度预计的个数。**每 100 个候选**是比例单位，配对表还数另一批数对，所以可以超过 100。“平均”是把一批偶数的计数先加起来再算比例。G4、G5 两条放宽的线还沿用另一份预印本的分区计数上界。[自上而下路线图](red2-status-detailed.png)

| 缺口 | 要达到什么，每 100 个候选 | 跨偶数平均 | 对单个偶数已有的保证 | 这几天的变化 |
|---|---:|---:|---|---|
| G1　以半素数开头的整行配对 | 至多 145 对 | 138.63 | 采用 002 后，充分大时至多 249.724 对，仍多 104.724 对 | 可证明的上界从约 267.515 降到 249.724 |
| G2　两端都是半素数的配对 | 至少扣 62 对 | 68.46 | 全范围只保非负；较窄范围的定量结果允许例外 | 62 未变 |
| G3　半素数搭配三或四因子 | 至少再扣 17 对 | 20.79 | 全范围只保非负 | 17 未变 |
| G4　五个区域中，真数超过模型多少 | 最多多出 5.330 个 | 真超额约 −2.27；保守算法约 3.34 | 有通用计数上界，仍未压到目标 | **允许的**超额从 3.609 放宽到 5.330 |
| G5　若这个偶数无解，两类坏情况合计多少 | 至多 72.999 个 | 52.72–52.73 | 现有平均和例外个数估计都允许有一个偶数越线 | **允许的**合计从 71.05 放宽到 72.999 |
| G6　有限范围衔接 | 解析证明与已查范围之间无空档 | 不适用 | 已逐个查到 $4\times10^{18}$，含端点 | 已查终点未变，解析起点未知 |

**现在卡在哪里**　最省分项的一条路，是在一个假定全局无解的大偶数上，把 G5 的合计压到 72.999 以内；按目前的候选下界和两笔计数支出，这个偶数若真无解，合计又必须更高，两者就会矛盾。

<!-- 第一页结束 -->
<div style="break-after:page"></div>

## 1　红二究竟问什么，候选怎样数

**原题。** 写 $\mathrm{Miss}(N)$ 表示对每个素数 $p<N$，$N-p$ 都不是素数。冻结题要求对每个偶数 $N\ge4$，若 $\mathrm{Miss}(N)$，就存在 $l,u,q,d,r\in\mathbb N$、$t\in[0,1]$、$\sigma\in\{\lambda,\mu\}$，其中 $0\le l\le u\le N$、$1\le q,d\le\log(N+2)$、$0\le r<q$，使

$$
\left|\sum_{\substack{l<p\le u,\ p<N,\ p\ {\rm prime}\\p\equiv r\bmod q,\ d^2\mid(N-p)}}
 \sigma(m)t^{\Omega(m)}\right|>
 \frac{\pi_{<N}}{\log\log(N+16)},\qquad m=(N-p)/d^2 .
$$

$\pi_{<N}$ 数严格小于 $N$ 的素数。$\Omega$ 按重数数素因子，$\lambda(m)=(-1)^{\Omega(m)}$；$\mu$ 是 Möbius 函数，含平方因子时为零，否则等于 $\lambda$。蓝组已证，充分大的**每一个**偶数的**每一扇**合法窗口都不超过右端。因此在充分大范围，红二等价于排除全局漏点。以下三条路线尝试直接在中央找到表示，这就足以排除全局漏点；仅在中央找不到仍容许区间外有解。[冻结题面原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6f7ece392d9a465103f16ba3c9594a047f00eb97/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-liouville-red2-missed-target.json) · 本地逐字快照 · [蓝组定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331)

**候选与单位。** 设 $I_N=(N/3,2N/3)$。令 $M$ 数 $p\in I_N$ 为素数、$n=N-p>1$ 且 $n$ 的所有素因子严格大于 $N^{1/5}$ 的情形。令 $\Theta=C(N)N/\log^2N$，其中 $C(N)=C_{\rm twin}\prod_{q\mid N,\ q>2}(q-1)/(q-2)$，乘积遍历素数，$C_{\rm twin}=\prod_{q>2}(1-1/(q-1)^2)$。完整奇异级数 $\mathfrak S(N)=2C(N)$。$M$ 是实际个数，$\Theta$ 是给同一个 $N$ 换算下界的标尺。主仓已证 $M\gg N/\log^2N$，即最终至少有某个正常数倍的候选。[仓库质量定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthMass.lean) · [两种归一化](red2-three-sources.zh.md)

**四类补数。** 五个都大于 $N^{1/5}$ 的素因子相乘会超过 $N$，故 $\Omega(n)$ 只能是 $1,2,3,4$。依次记计数为 $P,B_2,B_3,B_4$，包括素数平方和重因子。$M=P+B_2+B_3+B_4$。若 $L$ 是候选上 $\lambda(n)$ 的和，主仓的粗筛桥给出 $2P=M-L-2B_3$。路线研究又把 $B_3$ 的互异因子写成 $n=uvw,\ u<v<w$。设 $T_0$ 数 $uv\le N^{5/12}$，$T_h$ 数 $uv>N^{5/12}$，$D_3$ 数重因子三因子。令 $S=B_4+D_3+T_0$，则逐点有 $M=P+B_2+T_h+S$。粗筛桥有 Lean 声明，本项目的细区域重组有纸面逐项计数依据。[粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [分类和区间原稿](red2-tree.zh.md)

**六区的边界。** 取 $x=\log_Nu,\ s=\log_N(uv)$。在 $T_h$ 内，II 为 $x\le1/4,\ 5/12<s\le1/2$，以 $s=11/24$ 分低、高；III 为 $x\le1/4,\ s>1/2$，以 $s=9/16$ 分低、高；IV 为 $x>1/4$，以 $x=7/24$ 分低、高。分界等号归低。路线 1、3 留下 III低、III高、IV低，真数合称 $T_{\rm 留}$，其他三片合称 $T_{\rm 去}$。写 $Y_{\rm 去}=S+T_{\rm 去}$，则 $M=P+B_2+T_{\rm 留}+Y_{\rm 去}$。路线 2 用 $E$ 表示除 II低以外的五区，真数合称 $X_E$。模型 $H_i$ 在原区对有序素因子求和，保留 $(uv,N)=1$，以 $2C_{\rm twin}\prod_{\ell\mid uvN,\ell>2}(\ell-1)/(\ell-2)\,/\,\log(N-uvw)$ 代替检测 $N-uvw$ 为素数。$H_{\rm 留}$ 给三个保留区各乘 $6/5$；$H_E$ 给 II高乘 $1$，其余四块乘 $6/5$。[区域和权](red2-missing-inputs.zh.md) · [原始支出](../workers/red2-final-batch-20261205/author-math.md)

## 2　三条路线，五道仍在使用的题

评分沿用冻结题卡，完整哥猜为 100 分。表中是**各道题**的原分数。同一路线的两道题须对同一个 $N$ 成立；冻结评估把路线 1、2 同时证明整组条件的难度均列为约 100 分。下列五题均指所有充分大的偶数，单独派工栏回答能否把它当成已经拆低的题交给 Sol。[原始题卡和分数](red2-tree.zh.md) · [第三回合验收](red2-route2-round3.zh.md)

| 题号、父题、难度 | 具体命题 | 为什么要做 | 有没有现成答案 | 依据与适用范围 | 是否值得单独派工 |
|---|---|---|---|---|---|
| 路线 1 · 2.1.1，父 2.1，96 分 | $B_2\le3M/5$ | 把半素数在同一点的占比压至六成，给三因子留空间 | 开放。半素数占比可算区间平均 | 物理乘积上筛和 Buchstab 平均均有记录，尚缺此逐点常数。[原卡](red2-tree.zh.md) | 暂无降难合格的单派任务 |
| 路线 1 · 3.3.5，父 3.3，94 分 | $T_{\rm 留}-H_{\rm 留}\le7M/1250$ | 其余区域已有支出，只需控制保留三片的实际超额 | 开放。有模型上界 | 真实素性检测与离散模型不同；通用乘积上界保留了较大误差。[原预算](../workers/red2-final-batch-20261205/author-math.md) | 可复用模型，真实余项仍归原题 |
| 路线 2 · 2.2.1，父 2.2，93 分 | $B_2\le2M/3$ | 放宽半素数预算，配合六区三因子上界即可 | 开放。已有一段因子区间的上界及精确反射等式 | G1、G2、G3 同点付清则足够；整行平均与逐点界见下节。[第三回合](red2-route2-round3.zh.md) | 保留为主线研究题，尚无合格的低难度替代 |
| 路线 2 · 3.1.5，父 3.1，87 分 | $T_h\le0.295M$ | 付掉所有互异、大乘积三因子 | 开放。已付 II低和五区模型 | G4 单侧余项足够。保守余项可与半素数共用一格真实扣除。[逐区域计算](red2-route2-round3.zh.md) | 保留为主线研究题，尚无合格的低难度替代 |
| 路线 3 · 1.2.3，父 1.2，100 分 | $B_2+T_{\rm 留}\le0.77M$ | 合计允许两类合数一增一减 | 开放。计数分割精确 | 候选总数和模型支出都已定位，真实两类同时计数仍缺上界。[原卡](red2-tree.zh.md) | 作为整条备选路线保留 |

**三条路线怎样拼回原题。** 采用冻结预算 $S\le0.0305M,\ Y_{\rm 去}\le0.2271M,\ H_{\rm 留}\le0.1645M$。这些预算的解析依据含王、朱、宋预印本 v1；小类上界的归一化问题见第 7 节。每行算出的正余量都以本行开放题成立为前提。[原始推导](red2-tree.zh.md) · [预算来源复核](red2-two-checks.zh.md)

| 路线 | 从分类等式得到的同点余量 | 与其他路线的关系 |
|---|---|---|
| 1 | $P/M\ge1-0.600-0.00560-0.1645-0.2271=0.0028$ | 另有更紧的 $\limsup H_{\rm 留}/M\le0.16425412$，使 $0.60+0.00560+0.16425412<0.77$，所以路线 1 也能推出路线 3 的命题 |
| 2 | $P/M\ge1-2/3-0.295-0.0305>0.0078$ | 半素数界比路线 1 宽；六区真数上界不能单独给三片减模型的余项。直接相加仅得 $B_2+T_{\rm 留}\le(2/3+0.295)M$，宽于路线 3 |
| 3 | $P/M\ge1-0.77-0.2271=0.0029$ | 只需联合上界；由联合上界也不能读出路线 2 的两项比例各是多少 |

均由 $M>0$ 得到中央有双素数，从而排除全局漏点。若只证 G5 的漏点版本，同样能排除大漏点，但普通偶数上上述定量余量仍分别依赖各路线的原命题。三条路线都需要 G6 才能把论证覆盖到从 4 起的完整题面。[路线间的比较](red2-missing-inputs.zh.md)

![红二自上而下路线图。三条路线取或，路线内分项取且。G5 可直达大偶数结论，最后另接 G6。](red2-status-detailed.png)

## 3　六个缺口逐项对账

对 $a+b=N$ 的**有序**中央配对，两端均须通过五次根粗筛。令 $Z_{ij}$ 数 $\Omega(a)=i,\Omega(b)=j$，交换两端得 $Z_{ij}=Z_{ji}$，对角 $a=b$ 只计一次。$M=\sum_j Z_{1j},\ P=Z_{11},\ B_2=Z_{12}$。下文记
$$
[A]=\lim_{X\to\infty}\frac{\sum_{X<N\le2X,\,2\mid N} A(N)}
                                {\sum_{X<N\le2X,\,2\mid N} M(N)} .
$$
这是按实际候选数加权的区间平均。有正负号时，一个平均甚至不能单独给出偏差小的偶数所占比例。冻结清单采用五种状态，① 已证可用，② 已有可用定理、尚差明确一步，③ 同对象只有平均或允许例外，④ 须另加明确假设，⑤ 本次没有找到对应结果。状态指最终缺口，各条所用中间依据的证据等级另列于第 9 节。六项逐点命题和原状态 · 平均值及有理数界

### G1　半素数起头的那一整行有多大　②

写 $U_2=\sum_j Z_{2j}$，$Y_{34}=Z_{23}+Z_{24}$。反射给出 $B_2=U_2-Z_{22}-Y_{34}$。若 G2、G3 分别支付 $0.62M,0.17M$，则 $U_2/M$ 最多可用 $2/3+0.62+0.17$；选择 **$1.45$**，便得 $B_2/M\le0.66<2/3$。三项合计的逆向波动预算约 $0.17284417M$。两个扣项若在该点合计达到其真均值，另有较宽的整行预算约 $1.55914M$；这一前提也须在同一个 $N$ 成立。[原预算和逐项约束](red2-route2-round3.zh.md)

**平均与逐点。** $[U_2]=\log4\approx1.38629436$。经典半水平上筛给 $\limsup U_2/\Theta\le(8/3)\log4$。旧分母 $1.3819\Theta$ 换得上界约 $2.67515M$；第六批采用 A7 新分母 $1.48035\Theta$ 后，同一分子给 $\limsup U_2/M\le2.497237\ldots$，安全写作最终至多 $2.49724M$。**还需对每个充分大的偶数证 $U_2(N)\le1.45M(N)$，现有上界宽约 $1.04724M$。** 差额指两个上界间的距离。若只采用经典分子、分母线性筛，旧记录所得更弱，约 $3.41903M$。[受限素数乘积分布定理](https://link.springer.com/article/10.1007/s40993-017-0089-3#Sec7) · [旧换算](red2-missing-inputs.zh.md) · [新换算](red2-three-sources.zh.md)

### G2　能逐点扣掉多少双半素数配对　③

需要 **$Z_{22}(N)\ge0.62M(N)$**。由上式，先固定整行上界 $1.45M$、G3 扣款 $0.17M$，取 G2 扣款 $0.62M$，三个条件拼回即有余量。两项也可以联合证明 $Z_{22}+Y_{34}\ge0.79M$，允许一高一低。令 $A=\log4,\ L=5\omega(5)$，$\omega$ 是计数无小素因子整数的 Buchstab 函数，则 $[Z_{22}]=A^2/L\approx0.68458335$。与门槛相隔每 100 个候选约 6.46 对；全范围在任意指定 $N$ 上记录只给非负下界，距目标仍有 62 对。[平均和分配](red2-route2-round3.zh.md)

**最相近的定理。** 仓库对两端较小因子指数均在 $[1/3,1/2]$ 的矩形证明平均绝对误差趋零，但该矩形在本题分母下的真均值约 $0.17115$。匹配因子的另一定理在每个区间可除去至多 $X^{1-\delta}$ 个例外，余点给 $\kappa N/\log^3N$ 的下界。需要把因子范围扩到五次根、达到上述规模并覆盖指定偶数。第二、三、六批均未改变 $0.62$；提高候选总数没有增加能逐点扣除的绝对个数。[矩形定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/FareySemiprimeFactorRectangle.lean#L21842) · [匹配因子定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/FareyMatchedSemiprimeCofactors.lean#L7676) · [缺口说明](red2-missing-inputs.zh.md)

### G3　半素数搭配三或四因子的配对是否够多　③

需要 **$Y_{34}(N)=Z_{23}(N)+Z_{24}(N)\ge0.17M(N)$**。固定 G1 和 G2 的预算后，把这笔从整行扣除，得到 $1.45-0.62-0.17=0.66$。真实平均 $[Y_{34}]=A-(A^2+A)/L\approx0.20788851$，最差偶数比平均少约每百 3.79 对就会用完这笔余量。现有全范围逐点下界为零，距要求每百 17 对。陈氏型结果数一端为素数、另一端至多二因子的表示，不能给这两格的下界。[配对推导与最近结果](red2-missing-inputs.zh.md)

**可共用的真计数。** 若只数半素数搭配 G4 五区中的三因子，$Z_{2,E}=Z_{E,2}$ 这一格能同时用于两本账。记录给出它逐点至少 $0.1835M$ 的充分方案，仍只有平均支持。第三回合找到了这项可以共用的扣除，第二批固定门槛；第六批没有得到它的同点下界，故 **$0.17$ 未变**。[第三回合配对](red2-route2-round3.zh.md) · [冻结缺口清单](red2-missing-inputs.zh.md)

### G4　五块三因子的真数能比模型多多少　③

令 $R_E=X_E-H_E$。因为 $T_h=X_{\rm II低}+H_E+R_E$，从父题上限 $0.295M$ 减去已付部分就是允许的超额。旧支出 $X_{\rm II低}+H_E\le0.25891M$，所以 $0.295-0.25891=0.03609$。同点的绝对支出记为 $(C_f+o(1))\Theta$，$C_f=0.357786062252\ldots$。在新分母下 $0.295-C_f/1.48035=0.0533098171\ldots$，向下留余量得到 **$R_E(N)\le0.05330M(N)$** 即够。第三回合已使用旧五区余额；第三批帖子给出新数字，第五批核准条件算术，第六批补上 A7 的充分计数接口。两种预算均沿用王、朱、宋的乘积盒输入。[旧五区账](red2-missing-inputs.zh.md) · 常数及条件 · [A7 复核](../workers/red2-three-sources-20261206/independent-05-review.md)

**两个平均有不同对象。** 真超额 $[R_E]\approx-0.0227$。另设 $V_E=\sum_{j=1}^{4} Z_{E,j}$，五区真三因子搭配任何粗数均计入，则
$$
Q=V_E-Z_{E,2}-H_E=R_E+Z_{E,3}+Z_{E,4}\ge R_E .
$$
有 $0.03339241<[Q]<0.03347307$。以 $Q$ 代付时，新上限比平均宽约每百 **1.98–1.99** 个；直接估真超额则从负均值到上限约有每百 **7.60** 个。两者都缺逐点上浮界。现有通用逐点乘积盒系数是预印本的 $6.78273257$；在**旧分母**下五区专用系数 $2.7397$ 就够，两者差约 $4.043$ 个系数单位。它们乘的是几何积分，不能当作每百候选的上浮量。需证上述 $R_E$ 界，或证稍强的同点 $Q\le0.05330M$。新预算比旧预算宽 **1.721 个百分点**。五区精确界 · [旧系数比较](red2-missing-inputs.zh.md) · [新预算](red2-three-sources.zh.md)

### G5　最短的一条路，只拦住那个可能无解的偶数　③

设 $J=B_2+Q$。逐点分类和 $Q\ge R_E$ 给
$$
P\ge M-(X_{\rm II低}+H_E)-S-J .
$$
旧两笔支出分别为 $0.25891M,\ 0.0305M$。所以在全局漏点上，$P=0$ 强迫 $J/M\ge0.71059$；若另有 $J/M\le0.71050$，就已矛盾。采用新分母时，须用**绝对单位**分别计两笔支出，第二笔是 $(C_s+o(1))\Theta$，$C_s=0.041914177563\ldots$。算得
$$
1-(C_f+C_s)/1.48035=0.7299961226637\ldots .
$$
这比 $0.72999$ 严格大。因此需要的定理可写为 **对每个充分大的偶数 $N$，$\mathrm{Miss}(N)\Rightarrow J(N)\le0.72999M(N)$**。取 $N$ 足够大即可吸收两笔支出的趋零误差。只证这个蕴含已经够排除大漏点；若要对有解偶数也给表示数比例，仍须一个对所有偶数成立的上界。[反证原式](red2-missing-inputs.zh.md) · [重算的两笔绝对支出](../workers/red2-discussion-survey-20261205/survey-math.md) · [独立核准的新门槛](../workers/red2-three-sources-20261206/independent-05-review.md)

**平均有多宽，为什么还缺一条定理。** $0.5272148<[J]<0.5272957$。换成每百候选，均值约 $52.72148$ 至 $52.72957$，距安全线约 **20.27 个**。这个差额是平均与门槛的距离，不能限制最坏偶数。另一种已记录的表述是，对每个充分大的倍区间，证明“全局漏点且 $J$ 超线”的数目严格小于 $1$。只要研究仍允许一个例外，就仍有可能遗漏恰好所需的 $N$。主仓已有从总误差排除孤立例外的逻辑，实际需要代入的同点误差尚无。第三批发现数值线索，第五批核算，第六批把充分门槛从 **71.05% 放宽到 72.999%**，多 **1.949 个百分点**。[均值和例外集输入](red2-missing-inputs.zh.md) · [第六批结论](red2-three-sources.zh.md)

### G6　从“充分大”回到“从 4 开始”　②

设 $B$ 是未来解析论证对一切更大偶数都有效的一个**明确偶数**起点，$U=4\times10^{18}$。已发表的计算覆盖 $4\le N\le U$ 的每个偶数。若能证 **$B\le U+2$**，范围自动接上；否则还要证 $U+2,U+4,\ldots,B-2$，共 $\max(0,(B-U)/2-1)$ 个。逐个验证双素数表示足够，直接证明这些数的红二蕴含也足够。$B$ 仍未知，空档不能报成一个已知数，也没有平均值。第二批列为独立缺口，此后包括 A7 在内的结果均未交付这个共同起点。[Oliveira e Silva、Herzog、Pardi 的连续计算](https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf) · [有限段说明](red2-missing-inputs.zh.md)

## 4　A7 究竟推进了哪一步

A7 要在**每个充分大的偶数**上保证初筛留下足够多的中央候选。#8251 的归一化用完整奇异级数，中央窗单位 $W=\mathfrak S(N)N/(3\log^2N)=(2/3)\Theta$。原预算保证 $M\ge1.3819\Theta$。提高这个下界，使同样一笔已付的绝对支出占候选数的比例变小。[讨论原文](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251) · 解析前提逐项核对

1. **原材料。** ZougeKanade 预印本 002 修订 1 的 §2.1 对移动余类 $a=N\asymp x$、三组模数系数和满足式 (3) 长度限制的源变量给带符号估计。双线性源还要有粗数支撑和小模均匀分布。§3.3 将有序因子分箱并保留系数的正负；§4 给分组条件。§5 用于作者自己的筛权。直接沿用 §5 的积分，已核的系数上限小于 $1.479736$，达不到 $1.48035$。[002 固定原稿](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [两种下筛权对照](../workers/red2-three-sources-20261206/independent-05-review.md)
2. **本地接入。** 起筛 $z=N^{0.143}$，取水平 $N^{0.5709}$。小素数端的指示为 $J_0$、上下包络为 $S^+,S^-$，大素数端的指示为 $I$、下包络为 $R^-$。使用 $R^-S^+-(S^+-S^-)\le I J_0$。裸修正项只含小模数；其余保留符号的下筛串按三个模数箱处理。这样避开原普通下权整串误差的更强要求，再合上 A6 的单标记上筛。这里的 $J_0$ 与 G5 的合计 $J$ 是两个量。[纸面接入全文](../workers/red2-three-sources-20261206/002-A7-synthesis.md)
3. **得到的数。** $\liminf M/\Theta\ge(2/3)\,2.22072178156\ldots=1.48048118770\ldots$；安全取 $M>1.48035\Theta$，尚留约 $0.00013119\Theta$。新旧保底系数相对提高约 **7.12%**。衡量的是同一候选定义下能证明的下界。冻结材料 · [非作者签署](../workers/red2-three-sources-20261206/independent-05-review.md)
4. **复核边界。** 推理作者为 core01_math；未参与设计的 red2_05_independent 复核了改权不等式、分组、与 A6 的合并、积分及下游预算。采用 002 §2.1 的解析输入，底层移动位移谱估计仍按未经评审的预印本引用。A7 的**充分计数接口**已由这条纸面推论补上；原先未经改写的 Rosser 权的小误差陈述仍未交付。G4、G5 还使用王、朱、宋 v1 命题 4.1 的正乘积盒支出。[签署范围](../workers/red2-three-sources-20261206/independent-05-review.md) · 版本与回执

## 5　剩余核心的三种写法，分别强到什么程度

| 写法 | 固定哪个偶数，需要什么 | 现在有多强，能接到哪里 |
|---|---|---|
| 1 · 合计 $J$ | 对每个充分大的**假定全局漏点**，$J=B_2+V_E-Z_{E,2}-H_E\le0.72999M$ | 第 3 节的区间平均约 $0.5272M$。在两笔支出和新分母下，所需单侧界一旦成立，立即与漏点矛盾 |
| 2 · 有符号误差 $D(N)$ | 在同样的漏点上，$D(N)\ge-\mathfrak S(N)N/(64\log N\log\log N)$ | 有主恒等式及粗单侧界；要把允许的负误差缩小约 $64(1+a_N)\log N\log\log N$ 倍。它给另一条独立的排漏充分条件 |
| 3 · 把工具仓的大乘子推到 $m=1$ | 保持同一个 $H=N$，允许中央素数 $p\asymp H$，并保留目标所需的筛选、同余和权；接 G5 或 $D$ 时分别要达到前两行的定量门槛 | 现有定理对每个大偶数处理许多 $m$ 的有符号合计，取值范围排除了 $m=1$；单独无权和的界还须证明能给前两行某一项 |

**写法 2 的精确定义。** 设 $t=\log N,\ \alpha=N^{0.495},\ y_k=N-\alpha k,\ f(n)=\Lambda(n)\mu(N-n)$；$\Lambda$ 在素数幂上取该素数的对数，其余取零。设 $\Delta_i(k,y)$ 为 $1\le n<y,\ n\equiv N\bmod k$ 的 $f(n)\log^i(N-n)$ 之和减去 $1\le n<y$ 的同一和除以 $\varphi(k)$，$i=0,1$。误差为
$$
D(N)=\sum_{\substack{k<(N-1)/\alpha\\(k,N)=1}}\mu(k)
       \bigl(\log k\,\Delta_0(k,y_k)-\Delta_1(k,y_k)\bigr).
$$
设 $F_N=\sum_{1\le n<N} f(n),\ G(N)=\sum_{1\le n<N}\Lambda(n)\Lambda(N-n)$。已复核 $G(N)=\mathfrak S(N)(N-F_N)+D(N)+O_A(N/t^A)$，其中 $A>0$ 固定。另有 $|F_N|\le Na_N+O_A(N/t^A)$，$a_N=\prod_{q>2,\ q\nmid N}(1-1/[q(q-1)])$，以及 $1-a_N\ge1/(32t\log t)$。在漏点上，$G$ 只能由至少一端是高次素数幂的项贡献，故 $G\ll\sqrt N\,t^3$。表中单侧界便能使主项超过这个上界。目前漏点上直接有 $D\ge-\mathfrak S(N)N(1+a_N)-O_A(N/t^A)$。在 $3\nmid N$ 子类，$1-a_N\ge1/6$，足够的条件放宽为 $D\ge-\mathfrak S(N)N/12$，仍须控制符号与常数。独立复核另对 49 个小偶数、每个六种截点参数作共 294 组精确系数核对。[全式和逐步复核](red2-two-checks.zh.md) · 签署记录

**写法 3 的精确范围。** 工具仓 1A 对固定 $0<\epsilon<1$，存在 $C,H_0$，对每个偶数 $H\ge H_0$ 及满足 $W^2\le M_2,\ 4M_2W^2\le H$ 的尺度，取 $W=\lfloor H^{1/100}\rfloor,\ z=\exp((\log H)^{3/4})$，对 $g=\lambda,\mu$ 有
$$
\left|\sum_{\substack{W^2<m<H\\P^-(m)>z}}\mu(m)
 \sum_{\substack{M_2<p\le2M_2,\ p\ {\rm prime}\\mp<H}}g(H-mp)\right|
 \le C H/(\log H)^{9/4-\epsilon}.
$$
取 $\epsilon<1/4$ 即小于 $H/\log^2H$ 的主尺度。相邻 1B 将素数换成带 Möbius 权的粗数，给 $CH/(\log H)^{2-\epsilon}$。Dirichlet GRH 输入已有主仓定理。取走外层 $m$ 后，最简原型是 $\sum_{p\in I_N}g(N-p)$；由前式无法单取这一行，原尺度也够不到中央窗。若接 $D$，还须保留逐模移动的严格截点及对数权；若接 $J$，须控制五区、半素数扣除及同点分母。记录没有给出无权原型与 $J,D$ 之间的等价或误差换算。[工具仓定理 1A、1B](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) · [两个实际消费者](red2-three-sources.zh.md)

## 6　六批工作怎样走到这里

据监控日志，美东 12 月 5 日晚，第三回合在 22:05 交付，六缺口清单在 22:35 核对；帖子与绕法调查在 23:25 合并核对。12 月 6 日 00:05 核对两项核实，09:50 核对三份新材料。以下将合并调查按两个研究问题分别列出。[原日志（UTC）][monitor]

| 批次 | 做了多少，得到什么 | 谁核过，能核到哪一步 | 交付与底账 |
|---|---|---|---|
| 第一批 · 三回合拆题 | 首冻 44 条尝试，另有 2 条补查；第二回合对 5 道题各试一个机制；第三回合在 2 道题上试 3 个机制。均未产出达标新派题。保留了精确配对等式、可付的一段因子、五区共用扣项。三条路线最难单题仍为 96、93、100 分 | 首冻由独立 Astra core01_final 整批核。其后归并旧卡、查重；第二、三回合为作者推导和脚本复算，没有另启独立复核 | [题树](red2-tree.zh.md) · 首轮签署 · 查重 · [第二回合](../workers/red2-core-round-20261205-01-r2/round2-results.zh.md) · [第三回合](red2-route2-round3.zh.md) |
| 第二批 · 改问还缺什么 | 固定六项，说明 G1–G4 合做或 G5 单做的作用，G6 另接有限段；16 份 M4 回答定位证据 | 推理作者核算门槛，非作者 Astra red2_gap_audit 在冻结后复核并重查修订 | [缺口清单](red2-missing-inputs.zh.md) · 六项机器记录 · 签署 |
| 第三批 · 帖子与仓库调查 | 快照收录 1141 帖全文、2702 条评论、286 条回复；407 帖命中宽检索，39 帖入选进一步比对。保留 16 条线索，6 条明确可复用。#8251 首次给出新分母的具体线索 | M4 双路查证，指挥与推理 Astra 比对原文并算数。此批无新的独立复核 | [调查报告](red2-discussion-survey.zh.md) · 覆盖、节选与未取回范围 |
| 第四批 · 六类绕过奇偶性的办法 | 同批资料再按六类方法筛；抽取 35 个不同讨论，选中 2 个设计进一步推导。得到 $D(N)$ 的单侧目标和异常零点方案的范围，未交付新拆分 | 六类各查论文、仓库，共 12 次 M4 调用，已计入第三、四批合计的 66 次；同一推理作者自查，未单独独审 | 六类及结论 · [两项设计](../workers/red2-discussion-survey-20261205/parity-designs.md) · 合并用量与审查记录 |
| 第五批 · 两项小成本核实 | 一项从大除数换元复算到反证并作 294 组有限核对；一项把 #8251 的依赖列成 A1–A11，核对 G1、G4、G5 三个数。当时 A7 的解析接入仍缺 | 设计 1 由非作者 Astra red2_check04_independent 从头重推。#8251 由 M4 两路及主控核查；这两项的复核人不同 | [两项核实](red2-two-checks.zh.md) · 设计 1 签署 · 帖子前提 |
| 第六批 · 两份预印本和工具仓 | 对 002、003、筛奇偶工具仓记 15 条主要结论。002 补 A7 的充分计数接口，改变三个数；003 给改权方法界限；工具仓定位带乘子范围及已证 GRH 接口 | M4 三组各两路获得完整答卷。仅 A7 候选在冻结后交非作者 red2_05_independent 独审。Claude 随后核对指令 05 的 S1 至 S8 | [三材料报告](red2-three-sources.zh.md) · [独立签署](../workers/red2-three-sources-20261206/independent-05-review.md) · 交付回执 · [监控核对][monitor] |

首轮查重细分为独立复核指出 9 条沿用旧法或重切，指挥另有 29 条保守不计，余下 6 条是相对本地旧工作新增的检验。$44+5+3=52$ 是不计两条补查的条目数，含补查共 $54$ 条记录；两种口径都不能写成同等数量的独立新机制。查重台账 · 回合登记 · 第三轮台账

## 7　现在能直接用的输入及其版本

| 输入 | 可以直接用在哪里 | 固定来源与可信范围 |
|---|---|---|
| 蓝组反射矩、中央粗筛桥、候选质量 | 一切充分大偶数的合法窗都守界；五次根候选最多四因子，$2P=M-L-2B_3$；存在常数 $c>0$ 给 $M\ge cN/\log^2N$ | 主仓提交 `2d5091b6a9f4b7547a71345667274894582b590a` 的三个 Lean 文件。存在型质量定理没有指定 A7 的系数。[逐窗定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331) · [粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [质量定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthMass.lean) |
| 反射分割与区域记账 | $Z_{ij}=Z_{ji}$，$B_2=U_2-Z_{22}-Y_{34}$，$Q\ge R_E$。可直接重组同一批有序配对 | 冻结的第二、三回合作者稿，精确枚举及有理区间复算。各个开放的逐点比例仍须算术输入。[第二回合](../workers/red2-core-round-20261205-01-r2/round2-results.zh.md) · [第三回合](red2-route2-round3.zh.md) |
| 已经可以省掉的两份工作 · 4.0.1 | $F_j$ 数六次根宽筛的平方自由 $j$ 因子，$S_j$ 数收紧到五次根时删去的同类项。由于 $F_5=S_5$，原来两项相加恰为 $F_4-S_4\le B_4\le M/20<M/12$ | 原父题只用这个和，原评 80、70 分的两项因此都可从该处删去，只剩已评 5 分的代入。四因子上界有主仓 Lean 定理；这笔抵消已记账。[相消原式](red2-tree.zh.md) · [四因子定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6f7ece392d9a465103f16ba3c9594a047f00eb97/lean/Conjectures/Cuts/Task8d07a28158b09287eb165feb.lean#L1671) |
| 半水平整行上筛、双半素数矩形 | 可用 $\limsup U_2/\Theta\le(8/3)\log4$；矩形结论可用于指定窄区平均及允许例外版本 | Liu–Park–Song 已发表定理 3.2，加第三回合的同对象特化。两条窄区 Lean 声明同属上述主仓版本。[定理 3.2](https://link.springer.com/article/10.1007/s40993-017-0089-3#Sec7) · [纸面特化](red2-route2-round3.zh.md) · [矩形](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/FareySemiprimeFactorRectangle.lean#L21842) · [匹配因子](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/FareyMatchedSemiprimeCofactors.lean#L7676) |
| 正乘积上界与两笔已付支出 | 在指定盒中采用 $K=6.78273257$；配固定区域得到 $C_f,C_s$。旧 $S\le0.0305M$ 也沿用这类输入 | 王、朱、宋 arXiv:2612.04863v1 引理 3.12、命题 4.1，未经评审。第五批核清 §2 归一化文字与初值的局部不一致，复算有限常数；全文解析估计仍按预印本层级引用。[预印本](https://arxiv.org/html/2612.04863v1) · 更正与常数核查 |
| 候选显式保底 | 采用 002 §2.1 输入，可取 $M>1.48035\Theta$，适用于每个充分大偶数 | ZougeKanade 两稿同固定提交 `429abcd1c9cf042cc5e9678dd61b9703db544689`，版本 v1.2.0；A7 本地推论已独审，002 和 003 原文均属预印本。[002](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [003](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex) · 固定版本 · [签署](../workers/red2-three-sources-20261206/independent-05-review.md) |
| Dirichlet GRH 与工具仓带乘子定理 | 已证半平面无零接口与工具仓 1A、1B 字面相符，可以供给其 GRH 参数。能控制的算术量见第 5 节 | 主仓及固定工具仓声明、上游独立公理回放。两仓接口已做静态类型比对，沿用既有编译记录。[主仓](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/ResearchSupport/GRHSource/Main.lean#L8) · [工具仓](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) · [公理回放](https://math.mit.edu/~drew/shortgrh/compact-axioms.log) |
| 有限覆盖、设计 1 归约 | 计算覆盖 $4\times10^{18}$ 以内每个偶数。另一条归约可用第 5 节的 $D$ 单侧输入推出大数排漏 | 前者为已发表于 Mathematics of Computation 的逐个计算；后者为本项目已独审的纸面推论，$D$ 的目标下界仍开。[期刊原文](https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf) · 设计签署 |

**GRH 的确切接口。** 此处按已证定理使用 Dirichlet $L$ 函数的 GRH。对所有模 $q\ne0$、所有 Dirichlet 特征 $\chi$ 和复数 $s$，若 $\Re s>1/2$ 且 $(\chi\ne1\ \lor\ s\ne1)$，则 $L(s,\chi)\ne0$。主仓 `6a90bb75894d4b85c16e6881f47f748fc76a55ed` 的 `lean/ResearchSupport/GRHSource/Main.lean` 声明 `LFunction_ne_zero_of_half_lt_re := New.grh`；带内零点在临界线上的出口为 `LFunction_eq_zero_re := New.zeros_on_line New.grh`。`CheckerSuite.GRHConsumer` 导入 `ResearchSupport.GRH`。上游 `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` 的独立回放列出 `propext`、`Classical.choice`、`Quot.sound`。工具仓 `45d84ca2e8d1cbf91c205cdf0f42d087002edae4` 的 `ChowlaMajorArcRM.DirichletGRH` 展开后定义一致，`ZArith.DirichletGRH` 是别名，可供给 `ZArith.prime_rough_reflected_chowla_of_grh`。两边是 Lean 4.36.0、Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。这次汇总复用前批的声明比对和上游回执，未重编跨仓项目。[主仓声明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/ResearchSupport/GRHSource/Main.lean#L8) · [消费者类型](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/CheckerSuite/GRHConsumer.statement) · [工具仓类型](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) · [上游审计](https://math.mit.edu/~drew/shortgrh/compact-axioms.log) · [固定版本核查](red2-three-sources.zh.md)

## 8　哪些尝试可以停止原样重复

| 旧尝试与范围 | 排除或限制它的证据 | 留下了什么 |
|---|---|---|
| 第一回合沿用通用乘积上筛、重新切区、旧二次权或模型平均 | 查重发现多条已有；通用系数太大，平均不供给同一点。首冻审查未接纳新派题 | 有限恒等式和已算模型可继续引用；旧机制换编号没有降低难度。首冻签署 · 查重台账 |
| 第二回合的五个机制 | 双阻尼能消去三因子，转入合法窗仍有杂项；子区间和余类未单独放大三片；双端分层只扣双半素数仍欠；多阻尼非负包络的系数增长；窗口平方能量看不到所需的固定比例 | 精确反射可复用。每项的证据分别限于该窗、该模型或该包络。[五项完整推导](../workers/red2-core-round-20261205-01-r2/round2-results.zh.md) |
| 第三回合把半水平筛因子当作同点比值、近平方根段切分、五区共扣 | 约 $1.42$ 是主项归一化的因子，换到 $U_2/M$ 须付分母；较小因子至少 $N^{9/20}$ 的一段可付，剩余段仍难；共扣后平均在预算内，却无逐点上界 | 保留已付区间和可共用的真扣项。两道原题分数仍为 93、87。[逐项计算](red2-route2-round3.zh.md) |
| 把粗筛门槛提到 $N^{0.27}$，沿用旧 G2、G3 | 四因子消失，但新分母下两项真均值约 $0.47607,0.03992$，低于旧逐点要求 $0.62,0.17$。沿原算法重算，新 G5 充分线约 64.76%，比五次根版本更严 | 只排除了照搬旧预算；新候选本身仍可另行研究。[002 和重算](red2-three-sources.zh.md) · 数值台账 |
| 用异常实零点制造素数偏向 | 已证 Dirichlet GRH 排除了 $1/2<\beta<1$ 内的这类实零点，依赖其存在的有利分支无法触发 | 无异常零点分支仍需固定偶数上的带符号相关。[六类绕法](red2-discussion-survey.zh.md) · [GRH 接口及更正](red2-three-sources.zh.md) |
| 从 Liouville、Chowla 的跨点或短区间平均直接取指定偶数 | 上界可允许例外；对有符号量，平均相消也可能掩盖很大的正偏差。例外数界若仍增长，便不能排除一个漏点 | 可用于总量或平均层，需另证漏点与越线集合没有交集。[调查中的第四、第六类](red2-discussion-survey.zh.md) |
| 增加一个自由变量，或直接搬三素数、平移平均、稀疏序列 | 额外变量参与平均，或目标仅落在指定子序列；冻结命题指定同一个任意 $N$ | 若要回到红二，仍须有效消去自由度并涵盖该 $N$。[调查的第五类](red2-discussion-survey.zh.md) |
| 将工具仓的 $0.51895$ 当成 G1 的输入 | 它是暂时移去一项有符号和后，另一套陈氏权主项转正的数值水平。权、分母与剩余误差都与 $U_2/M$ 不同 | 有限和不等式有用；谱或分组几何定理也只能在已列出的余类与权上使用。[工具仓核对](red2-three-sources.zh.md) |
| 只靠整除信息辨别素数补项，或将工具仓 Type I 清理当成全部相关 | 003 在限定改权层数、水平、几乎所有偶数等量词下给出障碍；两层阈值为 $1/2$，端点不可行。在真漏点上取恒等权也满足“删去素数伙伴”。工具仓单变量估计留下双线性带符号项 | 003 的预印本限定不排除所有筛法；带真实权、能锁定漏点的相关仍是可研究对象。[003](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex) · [工具仓适用性](red2-three-sources.zh.md) |

## 9　关键结论的证据等级

下表按**声明本身**分级。同一个门槛可以有独立通过的算术推导，也可以在应用时调用一条尚未经评审的解析估计。两者都标在对应行。

| 等级 | 本报告用到的结论 | 覆盖范围 |
|---|---|---|
| 主仓已通过 Lean 核验 | 蓝组逐窗界、五次根粗筛桥、候选存在正常数下界、窄矩形与匹配因子结果、例外排除的逻辑引理、主仓 Dirichlet GRH 及消费者 | 依照各声明的量词、权重。红二题面是待证命题。外部工具仓 1A、1B 是**外仓**形式化声明、作者编译审计加主仓已证输入，不能登记为红二或主仓的新核验。[蓝组](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331) · [质量定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthMass.lean) · [GRH](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/6a90bb75894d4b85c16e6881f47f748fc76a55ed/lean/ResearchSupport/GRHSource/Main.lean#L8) · [工具仓声明](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/ZArith/EndToEndGRH.lean#L36) |
| 已发表论文 | 有限连续验证，受限素数乘积分布，设计 1 调用的经典素数分布与除数和估计 | 各自给有限区间、分布范围或主项核；没有直接断言 G5。[有限验证](https://www.ams.org/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf) · [定理 3.2](https://link.springer.com/article/10.1007/s40993-017-0089-3#Sec7) · [设计依据](red2-two-checks.zh.md) |
| 未经评审的预印本 | 王、朱、宋 v1 的正乘积盒与筛估计，002 的移动余类解析估计及粗糙指数结果，003 的分层改权定理；调查中允许例外集的前沿估计 | 按指定版本作为纸面输入；各结果只覆盖原定理列明的域。[王、朱、宋](https://arxiv.org/html/2612.04863v1) · [002](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/002-chen-windows/Manuscript.tex) · [003](https://github.com/ZougeKanade/math/blob/429abcd1c9cf042cc5e9678dd61b9703db544689/preprints/003-fixed-layers/Manuscript.tex) · [例外集调查](red2-discussion-survey.zh.md) |
| 本项目纸面推导且已独立复核 | 首冻批的验收与已列旧结果；六缺口及旧门槛；设计 1 的归约与容忍度；给定 002 输入后的 A7 充分计数及三个下游数字 | 复核分别以对应冻结件为准。294 组核对只支持有限恒等式；A7 独审没有重证底层谱定理。首冻 · 六缺口 · 设计 1 · [A7](../workers/red2-three-sources-20261206/independent-05-review.md) |
| 本项目纸面推导但未另作独立复核 | 第二、三回合新增机制的原始作者结论、五区共享扣项等细节、0.27 新预算、帖子调查里的第二个设计 | 有原稿和脚本。有些数后来作为六缺口或 A7 的特定输入被审查，只把签署明确覆盖的部分计入上一行。[第二回合](../workers/red2-core-round-20261205-01-r2/round2-results.zh.md) · [第三回合](red2-route2-round3.zh.md) · 重算 · [设计记录](../workers/red2-discussion-survey-20261205/parity-designs.md) |
| 讨论中的说法 | #8251 的原始下权断言，以及有关更强误差或方法可迁移的帖子 | 原帖提供线索和附件。已审的替代 A7 计数按上面单独登记；无逐字证明的较强原断言保持原级。[原帖](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251) · 逐项核对 |

## 10　下一步可选什么

| 选项 | 要检验或证明的具体陈述 | 做成能划掉什么 | 若走不通，能学到什么 | 大致投入 |
|---|---|---|---|---|
| 1 · 优先攻 G5 | 对每个充分大的全局漏点，证 $J(N)\le0.72999M(N)$，沿用已列分母和正支出 | 可跳过 G1–G4 的分别估计，排除大漏点。完整红二仍接 G6 | 定位真实同点上浮来自半素数、五区超额还是两者的相关；仅重复算平均不会改变结论 | 主要成本是新的定点算术估计；现有计数、预算可直接复用 |
| 2 · 走设计 1 | 在漏点上证 $D(N)\ge-\mathfrak S(N)N/(64\log N\log\log N)$，或先看 $3\nmid N$ 子类的已有较宽门槛 | 全范围成功可独立排除大漏点；只做子类仅覆盖该子类 | 可区分模数求和、移动截点与符号控制各自的损失 | 高。主恒等式已独审，可从误差本身入手 |
| 3 · 分项走路线 2 | 对所有充分大偶数，同时证明 G1、G2、G3 和 G4；两笔扣除也可按现有联合版本支付 | 既排漏，也给中央表示数的定量下界和两题各自的比例 | 可留下一个单项定理；单项成功不一定影响最坏偶数 | 高，涉及数个同点计数；已有模型与平均可节省重复工作 |
| 4 · 给有限段做衔接 | 在有统一解析起点 $B$ 时，证明 $B\le4\times10^{18}+2$ 或逐个补完中段 | 使已有大数证明覆盖从 4 起的冻结题 | 若 $B$ 太大，可精确算出空档及验证规模 | 取决于有效起点；现在单靠新增有限样本无法估计剩余长度 |

**建议选 1。** 它只考察反证真正需要的偶数，允许两类误差抵消，而且已经有可核算的严格门槛。选项 2 有独立的恒等式，适合手里已有 Möbius 扭曲分布估计的人。现有证据尚不能据此给任一路线降低难度评分。[冻结优先顺序](red2-missing-inputs.zh.md) · [第六批判断](red2-three-sources.zh.md)

## 记录之间的差异与简版更正

| 原记录或简版的写法 | 本版采用的精确读法及理由 |
|---|---|
| “红二就是充分大偶数有解”，或“一共要补六样” | 原文是从 4 起的漏点蕴含。充分大时还要结合已证蓝组界方可等价。路线 2 的四个分项或 G5 合计均可排大漏点，另接 G6；G5 不反推分项。冻结题面 · [六项依赖](red2-missing-inputs.zh.md) |
| “四种情况的分类等式已有 Lean 证明” | 主仓核过五次根集合及奇偶恒等式；项目按六区细分、分出 $T_h,S,Y_{\rm 去}$ 和真实超额的详细记账另有纸面出处。[粗筛桥](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/2d5091b6a9f4b7547a71345667274894582b590a/lean/Conjectures/Goldbach/RoughFifthBridge.lean) · [六区分割](red2-tree.zh.md) |
| “保底 138 份到 148 份”，或“对每个偶数没有进展” | 旧、新保底是 $1.3819\Theta$ 与 $1.48035\Theta$，单位随 $N$ 变动，保证适用于每个充分大的偶数。真实进展包括分母下界和 G1 逐点上界；证明 $P>0$ 仍缺逐点误差。[A7 签署](../workers/red2-three-sources-20261206/independent-05-review.md) |
| 缺口清单写 3.609%、71.05%，两项核实写 A7 尚欠。简版又把新门槛写作 73.0% | 前两份文件反映当时证据。后来的 002 接入补了 A7 的充分版本；新支出下 G4 为 5.330%，G5 为 **72.999%**。临界系数约 $0.72999612$，$0.73000$ 已越线。若只更新其中一笔支出，记录仅允许 72.780%。[旧清单](red2-missing-inputs.zh.md) · 条件差异 · [新审查](../workers/red2-three-sources-20261206/independent-05-review.md) |
| “G4 平均没有多，G2、G3 没有保证” | G4 真超额平均为负，保守超额平均为正，两者的逐点上浮都未知。G2 有窄域平均及允许例外定理；G2、G3 对全域所有点至少有非负性。原始平均 · [缺口清单](red2-missing-inputs.zh.md) |
| “三种等价写法，证出任一都够” | $J$、$D$ 各自有从所列假设到排漏的独立推导。去乘子的裸和须另行接到真实权和门槛，现有材料没有证明三者等价。[两项核实](red2-two-checks.zh.md) · [两个消费者](red2-three-sources.zh.md) |
| “52 种拆法”“翻了全部帖子”“这是第一次有数字动了” | 52 是不含补查的尝试条目，不能视为不同新机制。1141 帖正文及评论回复均曾检索，39 篇进入缺口方向的重点比对。第三回合已有五区预算与平均，第六批新进展特指 A7 接入和三项数字获新依据。查重 · 覆盖 · [第三回合](red2-route2-round3.zh.md) |
| “异常零点路线删除”“只靠整除信息都不行”“已独立复核三样” | 删除靠异常零点存在获益的分支。003 只约束固定层改权、指定分布水平及相应量词。独立签署要按批次和具体命题读取，首冻批也有单独回执。调查中的稿件仍按各自证据等级。[GRH、003 及历史更正](red2-three-sources.zh.md) · 首冻验收 |

本版以指令 06 和简版为对照，只汇总原记录。数字、来源哈希、图中文字与校验结果均可在交付记录中逐项查看。[简版][short] · [汇总要求][inst] · 本版核对记录
