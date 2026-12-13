# 红二的两项核实

第一项的推导成立，294 组精确验算全部通过，但要排除一个不能写成两个素数之和的大偶数，还得证明一项带正负号的误差不会抵掉主项。

第二项的三个数字都算对了，目前只能用于有条件的计算，共同缺少的是对每个充分大偶数都给出指定数量的候选。

| 核实对象 | 已经确认 | 现在能用到哪一步 |
| --- | --- | --- |
| 设计 1 的不等式 | 一名未参与设计的 Astra 从头重推了七步 | 证明误差满足下界，就能排除漏点，即一个在全部范围都没有双素数表示的偶数 |
| 缺口 1 的 2.49724 | 候选总数的下界若成立，半素数整行与候选数之比至多趋近这个数 | 可作条件上界，原定的充分目标是 1.45 |
| 缺口 4 的 5.330% | 候选下界及原有计数支出若成立，五个区域最多可以留下这么多误差 | 可作允许的误差，逐个偶数的实际误差仍待控制 |
| 缺口 5 的 72.999% | 在同样前提下、两笔支出都按原来的绝对数量扣除，可用这个数排除漏点 | 可作反证门槛，仍须证明每个漏点上的实际比值足够小 |

<div style="break-after: page; page-break-after: always;"></div>

## 核实一　设计 1 的推导与距离

$N$ 始终为偶数，$t=\log N$。$\Lambda$ 是在素数幂 $p^j$ 上取 $\log p$ 的冯·曼戈尔特函数，$\mu$ 是莫比乌斯函数。记 $T=\mathfrak S(N)$ 为完整的哥德巴赫奇异级数，即反映 $N$ 的素因子所造成局部密度差异的因子。令 $f(n)=\Lambda(n)\mu(N-n)$，$F_N=\sum_{1\le n<N}f(n)$，$G(N)=\sum_{1\le n<N}\Lambda(n)\Lambda(N-n)$。$G$ 同时计入素数和更高次的素数幂。

取 $\alpha=N^{0.495}$、$K_0=(N-1)/\alpha$、$y_k=N-\alpha k$。$\Delta_i(k,y)$ 是 $1\le n<y$ 上 $f(n)\log^i(N-n)$ 在 $n\equiv N\bmod k$ 的和，减去同一区间全部 $n$ 的和除以 $\varphi(k)$。$\varphi$ 为欧拉函数，$i=0,1$。这一定义保留每个模数自己的严格截点。设计 1 的误差为

$$
D(N)=\sum_{\substack{k<K_0\\(k,N)=1}}\mu(k)
       \bigl(\log k\,\Delta_0(k,y_k)-\Delta_1(k,y_k)\bigr).
$$

| 独立复核项 | 推导和结论 |
| --- | --- |
| 1．大除数换元 | 设 $m=N-n=dk$。若 $m$ 非平方自由，$\mu^2(m)\mu(d)=\mu(m)\mu(k)=0$。若 $m$ 平方自由，则 $d,k$ 互素，同一等式仍成立。$d>\alpha$ 恰给 $n<N-\alpha k$。若 $(k,N)>1$，内和中 $\Lambda(n)$ 的非零项只能是某个公共素因子的幂，每个 $k$ 的总权至多 $\log N$。删去的贡献为 $O(N^{0.505}\log^2N)$。 |
| 2．主恒等式 | 小除数用普通 Bombieri–Vinogradov 定理，$0.495<1/2$ 所留的固定幂余量可吸收所需对数。大除数先精确扣出 $D$，剩余均值交换求和。在 $m\ge N^{0.7475}$，$R=m/\alpha\ge N^{0.2525}$，可用 Goldston–Yıldırım 引理 2.1 的一致除数和估计得到系数 $-T$。严格整数端点在有对数权的核上贡献为零，在无权核上至多 $1/\varphi(R)$。短尾损失 $O(N^{0.7475}\log^3N)$，去除平方自由遮罩损失 $O(\sqrt N\log^3N)$。因此对每个固定 $A>0$，有 $G=T(N-F_N)+D+O_A(N/\log^AN)$。 |
| 3．$F_N$ 的上界 | 用 $\lvert\mu\rvert=\mu^2$ 及 $\mu^2(m)=\sum_{b^2\mid m}\mu(b)$。在 $b=N^{1/8}$ 分开，小模数 $b^2\le N^{1/4}$ 用普通素数分布，大 $b$ 直接求和。得到 $\lvert F_N\rvert\le Na_N+O_A(N/\log^AN)$，其中 $a_N=\prod_{q>2,\ q\nmid N}(1-1/[q(q-1)])$，乘积遍历素数。 |
| 4．误差容忍度 | 素数定理给出 $(t,4t]$ 中至少 $2t/\log t$ 个素数，其中整除 $N$ 的至多 $t/\log t$ 个。其余每个带来至少 $1/(16t^2)$ 的局部亏量，于是 $1-a_N\ge1/(32t\log t)$。当 $3\nmid N$ 时，仅用 $q=3$ 就有 $1-a_N\ge1/6$。分别要求 $D\ge-TN/(64t\log t)$ 或在后一类上要求 $D\ge-TN/12$，均留下固定比例的正余量。 |
| 5．漏点上的上界 | 如果 $N$ 是全局漏点，$G$ 的每个非零项至少有一边是真素数幂 $p^j$、$j\ge2$。每边至多有 $\sqrt N\,t/\log2$ 个，每项至多 $t^2$，故 $G\le2\sqrt N\,t^3/\log2$。第 4 项若成立，大 $N$ 上的下界将超过这个上界。 |
| 6．有限核对 | 对从 4 到 100 的全部 49 个偶数，分别取 $\alpha=1,3/2,2,5/2,3,5$。逐个比较形式单项式 $\log p\log q$ 的有理系数，294 组均精确相等。260 组非互素项非零，138 组改用 $n\le N-\alpha k$ 会改变答案。例 $N=10,\alpha=2$ 会多算 $(k,n)=(1,8),(3,4)$ 两项，共 $2(\log2)^2$。 |
| 7．现有粗界及方向 | 从定义逐项取绝对值得 $O(Nt^3)$，用 Brun–Titchmarsh 可得 $O(Nt^2)$。用主恒等式在全部大偶数上可得 $\lvert D\rvert\ll Nt$。对所关心的漏点，直接有 $D\ge-TN(1+a_N)-O_A(N/t^A)$，粗界在 $TN$ 单位为常数量级。 |

**还差多少。** 对每个假定的充分大漏点，现有单侧粗界距统一容忍量还差一个 $\log N$ 和一个 $\log\log N$，并且必须在下界方向留下固定正余量。这个比较针对统一门槛。在 $3\nmid N$ 的子类，所需改进已经是常数和符号问题。

复核者先独立得到移动截点、均值核和短尾，再与 Moya 预印本第 4、6 节对照。核中用到的原始估计分别来自 Goldston–Yıldırım 和 Huang–Li，推导保留 $D$，没有代入带莫比乌斯权的分布猜想。冻结文件的 SHA-256 为 `898a48afab430b806f3ed4ce065119e0b72e0e0ca6d9c977e5fc3735d907a75d`，先冻结、后交给独立复核者。署名七步记录 · 精确验算脚本 · [Goldston–Yıldırım 引理 2.1](https://arxiv.org/pdf/math/0111212#page=13) · [Huang–Li](https://arxiv.org/abs/2005.03811) · [Moya 预印本](https://zenodo.org/records/21939906)

## 核实二　讨论 #8251 的哪些前提可用

$M$ 计所有中央素数 $N/3<p<2N/3$，要求 $N-p$ 的每个素因子都大于 $N^{1/5}$。记中央素数个数为 $X$，$\Theta=C(N)N/\log^2N$，其中 $C(N)=T/2$。原帖的完整尺度是 $\mathcal S_N=2\Theta$。下面说的“逐点”是对指定的每一个充分大偶数成立。[原帖及式 (347)](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564)

取 $\beta=0.143$。$S_0$ 先筛掉小于 $N^\beta$ 的素因子，$S_1$ 再按最小素因子 $\ell\in[N^\beta,N^{1/5}]$ 扣除，端点配合后 $M=S_0-S_1$。这里的“标记”指给补数指定这枚最小素因子。Rosser 权是给平方自由除数赋正负号、从上面或下面估计筛后数量的系数。以下使用的五类状态均指表中写明的陈述。预印本中的可引用结论另标明证据范围。[Wang–Zhu–Song（WZS）引理 3.12](https://arxiv.org/html/2612.04863v1#S3)

| 前提 | 精确要求或原定理的作用 | 核实状态 |
| --- | --- | --- |
| A1、A2　素数源、局部密度、分层 | $X\sim N/(3\log N)$。令 $g_N(q)=1/(q-1)$ 对奇素数 $q\nmid N$ 成立，其他素数取零。局部筛积 $V_N(N^t)=\prod_{q<N^t}(1-g_N(q))\sim2e^{-\gamma}C(N)/(t\log N)$。Buchstab 分层按最小素因子只扣一次。 | 已证可直接用。[WZS §2](https://arxiv.org/html/2612.04863v1#S2) |
| A3　半级以下 | 模数低于 $N^{1/2}/(\log N)^B$ 时，普通 Bombieri–Vinogradov 允许逐模选择与模互素的余类。至多三枚筛因子且最大指数小于 $0.1419$ 的模数总指数低于 $0.4257$。 | 已证可直接用。[WZS §3.2](https://arxiv.org/html/2612.04863v1#S3) |
| A4　随 $N$ 变化的余类 | Lichtman 命题 5.2 对 $0<\lvert a\rvert<x^{1+\epsilon}$ 一致。在本题尺度 $x\asymp N$ 可取 $a=N$。定理要求三组模数系数分开相乘，第一列双线性系数有粗糙支撑，且在小模余类中充分均匀。四条尺度不等式见下。 | 已证可直接用，条件需在实际权上满足。[Lichtman 命题 5.2](https://arxiv.org/html/2309.08522v1#S5) |
| A5　第四素因子的分组 | 当最大因子已在临界区间可直接用它。当第四因子指数 $\le0.0711$ 可用小因子贪心分配。当它 $>0.0711$ 且最大指数 $<0.1419$ 时，可把第三、第四因子相乘作为中间一组。末一分支由排序和第四位下筛测试推出 $0.1422<t_3+t_4\le0.1903$。 | 有限指数关系已证可直接用。[原帖分组](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [有限附件](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166561) |
| A6　带一枚标记的上筛 $S_1$ | 对 $t=\log_N\ell\in[.143,.2]$ 取残筛阈指数 $t$，总级 $d(t)$ 如下。显式标记平方测试 $2t<d(t)$，残筛参数在 $1.952625$ 与 $2.995805$ 之间。交界薄带可回到总级 $0.49$，仍有上筛参数 $>1$。中央素数是一维素数盒。 | 按 WZS v1 引理 3.12 的单向计数结论，已证可直接用。此处核了参数代入。[引理 3.12 及其假设](https://arxiv.org/html/2612.04863v1#S3) |
| **A7　无标记下筛 $S_0$** | 以 $d_-=0.5709$、$z=N^{.143}$，对每个 $N$，需要 $S_0\ge X V_N(z)f(d_-/\beta)-o(\Theta)$，或两处总损失小到下文的具体数字。$f$ 是标准下筛函数。 | **已证但差一步**。分组和三组分布估计已有依据。新增的第四位普通下权怎样在同一 $N$ 上从头到尾应用并合计误差，原帖援引旧式 (133)、(139)，本次未核成完整的特例证明。[原帖](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [Lichtman §6.1](https://arxiv.org/html/2309.08522v1#S6) |
| A8　有实际素数补项的乘积盒 | 对由素数元组构成、乘积 $m<N$ 的盒，若元组数为 $X_{\rm box}$，WZS 命题 4.1 给出 $N-m$ 为素数的个数 $\le(K+o(1))C(N)X_{\rm box}/\log N+\varepsilon_{\rm box}$，$K=6.78273257$，对固定对数次个盒有 $\sum\lvert\varepsilon_{\rm box}\rvert=o(\Theta)$。 | 在预印本指定的正乘积盒上已证可直接用。原帖另以最大素因子 $\le N^{.43917}$ 为界。其截断三素数配额还共用 A7 的分母。[命题 4.1](https://arxiv.org/html/2612.04863v1#S4) |
| A9、A10　三个门槛的分子与支出 | $U_2$ 计双侧均满足五次根粗筛、首加数恰有两个素因子的有序中央表示。其半级上界 $\limsup U_2/\Theta\le(8/3)\log4$。五区的已计部分及小类支出按下文的 $C_f,C_s$ 计算。 | A9 已证可直接用。A10 在采用 WZS 实际乘积上界及前账各区域时成立。[先前半级计算](../workers/red2-missing-inputs-20261205/thresholds-author.md) · 有限区域证书 |
| A11　每个 $N$ 的实际分母 | 将 $S_0$ 的下界与 $S_1$ 的上界在同一 $N$ 相减，才给出 $M\ge1.48035\Theta$。主仓已核定理给出的是存在一个 $c>0$ 使 $M\ge cN/\log^2N$。 | 在 A6、A7 的误差预算下成立。主仓的存在型常数不能给 $c$ 指定这个数值。[主仓质量定理](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/81c933c15be15a8ff8c0decc4e31a00ea194cf40/lean/Conjectures/Goldbach/RoughFifthMass.lean) |

### A7 还要在哪里接上

对模 $q$ 写 $\Delta_N(q)$ 为中央素数落在 $N\bmod q$ 的数量，减去与 $q$ 互素的中央素数数量除以 $\varphi(q)$。Lichtman 命题 5.2 处理的是双线性源 $uv$，$UV\asymp x$，三组模数的尺度分别为 $Q_1,Q_2,Q_3$。当首列系数在 $P^-(u)>x^{1/(\log\log x)^3}$ 上满足 Siegel–Walfisz 估计（小模剩余类的均匀分布），其余系数有界且模因子与 $N$ 互素，取 $\theta=7/32$，四个条件为

$$
\begin{aligned}
Q_1&<Ux^{-\epsilon}, &
 U^2Q_2Q_3^2&<x^{1-8\epsilon},\\
N^\theta UQ_1Q_2^5Q_3^2&<x^{2-15\epsilon}, &
 (UQ_3/Q_2)^{2\theta}UQ_1Q_2^5Q_3^2&<x^{2-15\epsilon}.
\end{aligned}
$$

对满足条件的三组独立系数，带权误差为 $O_A(x/\log^A x)$。把每个模数写成三个因子，可以检查四个尺度。要把这个定理用于 $S_0$，还需要追踪模数前的**实际系数**。例如直接对普通下权 $\lambda_D^-$，证明 $\sum_{q\mid P_N(z),\,q\le D}\lambda_D^-(q)\Delta_N(q)\ge-o(\Theta)$ 就足够。$P_N(z)$ 是小于 $z$ 且不整除 $2N$ 的素数之积。Lichtman 的命题 6.6 所列权为改造后的 $\widetilde\lambda^\pm$，其陈述里的常数还允许依赖 $a$。即便所用整数模数完全相同，两种有符号和也需要专门的比较。[Lichtman 命题 5.2、6.6](https://arxiv.org/html/2309.08522v1#S5)

较弱的单向比较同样足够。WZS 引理 3.5、3.6 解释了怎样按符号取盒的内近似和外近似、恢复小素因子，再汇总误差。对 #8251，具体待核环节是把无标记下权中新出现的第四位分支装入这些近似，保持普通下筛的符号和顺序，对首列尺度 $U$ 的各个取值都能用命题 5.2，且所有边界和预筛损失在同一个 $N$ 上付清。该帖逐点**声称**实现了这步，公开附件验证了其中的指数不等式。本次未找到直接写出这一特例完整转移的证明。已有纸面方法使这一步有具体可核的内容。[WZS §3.5–3.6](https://arxiv.org/html/2612.04863v1#S3) · [原帖三个附件](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251)

代入一个实际允许的指数盒，可以看出哪里超出了直接引用的范围。取筛素数的七个指数为 $(.116,.115,.110,.073,.048,.034,.033)$，总和 $.529>1/2$。三个偶数位置的立方测试分别为 $.461,.560,.564$，均在下筛级 $.5709$ 以内。将前三个指数代入 Lichtman 式 (6.4) 的所有分支只得 $.558$；第七个位置的完整平方测试需 $.562$。所以在这个盒上，把现成三位置结论原样套入会漏掉普通下权的项。原帖改取第三、第四位置之和 $.183$，确实落在可用的中间区间。这个算例说明新分组的用途，也定位了还须落实带权转移的地方。[式 (6.1)、(6.4)](https://arxiv.org/html/2309.08522v1#S6) · 有理数核算

### 计量单位、数值和误差余量

两路 M4 的初读都把原帖的 $\mathcal S_N$ 当成了 $\Theta$。可从筛主项直接判定这个因子。中央源 $X\sim N/(3\log N)$ 乘局部筛积 $2e^{-\gamma}C(N)/(\beta\log N)$，再乘标准下筛函数 $f(d/\beta)=(2e^\gamma\beta/d)\log(d/\beta-1)$，得到 $(2\Theta/3)(2/d)\log(d/\beta-1)$。原帖按 $\mathcal S_N/3$ 写同一项，故 $\mathcal S_N=2\Theta$。同理，原论文以 $\Theta$ 为单位的 $K$ 换成全尺度后写作 $K/2$。符号变化无须把截断三素数计数翻倍。[原帖式 (347)](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/8251#discussioncomment-20166564) · [WZS 式 (2.3)、(3.37)](https://arxiv.org/html/2612.04863v1#S3)

对 $t\le25/128$ 有 $d(t)-t=.4999-t/2$，其后为 $57/64-.0001-5t/2$。用有理数夹住对数，得到

$$
 B=\frac{2}{d_-}\log(d_-/\beta-1)-
 \int_\beta^{1/5}\frac{2\,dt}{t(d(t)-t)}
 \ \in\ (2.2207217815,\ 2.2207217817).
$$

因此 $(2/3)B=1.4804811877\ldots$。**实际下筛和上筛的损失合计若至多为 $0.00013\Theta+o(\Theta)$，就有 $M\ge1.48035\Theta$**。这个误差预算小于实际的系数差 $0.0001311877\ldots$。充分大偶数的共同起点未作有效化。有理数复算

| 红二用途 | 条件算式 | 还要证明的逐点结论 |
| --- | --- | --- |
| G1 整行 | $((8/3)\log4)/1.48035=2.49723711486\ldots$，向上取 $2.49724$ | 新分母一旦成立才给这个 $\limsup$。它距离原来的 $1.45$ 仍有差距。此项无需命题 4.1 的 $K$。 |
| G4 五区余项 | 设 $E$ 是先前划定的五区，$R_E=X_E-H_E$ 为实际三因子计数减模型值。用原计数支出 $C_f=0.3577860622520\ldots$，得到 $.295-C_f/1.48035=.05330981710\ldots$ | 需要对每个目标证明 $R_E/M\le .05330+o(1)$。 |
| G5 排除漏点 | $J$ 是前账在漏点上比较的合计数上界，详式见题单。小类绝对支出 $C_s=.0419141775627\ldots$，于是 $1-(C_f+C_s)/1.48035=.72999612266\ldots$ | 需要在每个漏点证明 $J/M\le .72999+o(1)$ 才能与下界矛盾。若只沿用小类的相对支出 $0.0305M$，保守门槛降为 $72.780\%$。 |

$C_f$ 按每区的**正系数**乘各自上端点再相加，$C_s$ 只计互不重叠的小类。原帖式 (347) 的另一半只覆盖最大素因子至多 $N^{0.43917}$ 的三素数补项。其已有部分与这些支出重合，三个计算都没有再扣一遍。[原支出、$J$ 的定义与覆盖范围](../workers/red2-discussion-survey-20261205/survey-math.md) · 精确常数

### WZS v1 的归一化问题查清了哪一层

论文定义 $\mathcal F=F/(2e^\gamma)$、$\mathfrak f=f/(2e^\gamma)$。标准 $F,f$ 都趋于 1，故归一化后的共同极限是 $e^{-\gamma}/2=0.28072974\ldots$。第 2 节写成了 1。仅从 $\mathcal F(3)=1/3$ 且单调递减也能看出问题。第 4 节小截点 $h\downarrow0$ 的那一步取两个函数值之差，正确的公共常数抵消。残余为 $O(e^{-c/h})$，乘上 $h^{-1}\log^2(\rho/h)$ 仍趋于零。尾部用的 $\mathcal F-\mathfrak f$ 也消去这个常数。[WZS §2、§4](https://arxiv.org/html/2612.04863v1#S4) · [标准线性筛函数](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)

在有限参数上，式 (3.37) 的因子 4 正好来自 $2e^{-\gamma}\cdot 2e^\gamma$。作者的数值表从 $s\mathcal F=1$、$s\mathfrak f=0$ 起步，超出表的范围用末端单调包络。取原始数值转录的两个有理端点相减，结果为 $6.7827325668527\ldots<6.78273257$。**这处极限笔误无需改动 $K$ 及两笔旧支出的系数。** 本轮核了公式、程序的初值和转录的末次有理减法，未重跑全部网格。作者公开 Lean 库的最终定理仍显式传入三个解析估计组成的 `RefinedAnalyticBounds`。[作者数值存档](https://zenodo.org/records/24676274) · [作者 Lean 定理的参数](https://github.com/WestriverOfJLU/goldbach-1745928/blob/70e18424dccaf9bf10046fb1056d89d5220acc25/Goldbach1745928/RefinedBound.lean)

### 主仓版本

已从主仓提交 `81c933c15be15a8ff8c0decc4e31a00ea194cf40` 的工具链和依赖清单逐项核对群公告。主仓使用 Lean `leanprover/lean4:v4.36.0`，编译器提交 `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`，Mathlib 提交 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。#8251 作者报告的有限检查使用 Lean 4.35.0 和 Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`。本轮做了纸面核实和本地精确算术，两套版本之间没有进行编译复验。研究台的中央候选质量、奇偶恒等式及平方误差工单已通过，完整三素数比例工单仍开放。[主仓 Lean](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/81c933c15be15a8ff8c0decc4e31a00ea194cf40/lean/lean-toolchain) · [主仓 Mathlib](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/81c933c15be15a8ff8c0decc4e31a00ea194cf40/lean/lake-manifest.json) · [编译器提交](https://github.com/leanprover/lean4/commit/611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9) · [完整三素数比例工单](https://www.goldbach.tech/api/task?lemma=L-goldbach-rough-fifth-triples)
