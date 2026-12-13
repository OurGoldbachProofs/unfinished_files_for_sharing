# 哥德巴赫 V3 · 八条路线和未付清的估计

**2026 年 12 月 12 日，费城时间 19:00 的研究快照。** 文中题数按各自当时的记录。其后回读见[163 题清单](release97/closing/public-163.zh.md)。

**还没有证明每个充分大的偶数都能写成两个素数之和。** 这几小时最有用的进展有三件。第一，抓到了旧同余式中漏掉的条件，社区已经把修正所需的两条有限命题标为已证。第二，在不替换真实素数权的前提下，把随机抽样的波动上界从 $O_a(1/W)$ 收紧到 $O_a(S/(W\log^2 N))$。第三，反设有一串无解的大偶数，能逼出一个超过 $0.160694745$ 的有号亏损。若能在同一串偶数、同一权重上证明亏损的上极限至多 $0.1606$，就会矛盾。**缺的恰恰是后一个上界。**

可以把这三件事看成修好了计数公式、降低了抽样噪声、算清了反例一定会留下多大的信号。现有结果还不能排除真实素数在个别偶数上恰好留下这种信号。以上小数是各自统计量的界，不能相加或换算成猜想完成率。

**按用途找工具**　[工具索引副本](community-hour/tools-1900.zh.md) · 完整索引也收入本文第 7 节。

**随稿附录**　[从 OpenAI 的 Lean 源码与论文找到什么](community-hour/handoff-openai-lean.zh.md)。附录按固定提交列出两项已经接入的工具、五类适用边界和本机尚未重放的部分。

**补充记录**　[后续 97 项的处理](release97/ledgers/final/all-97.zh.md)与研究结论分开看。


## 1　八条线如何连到同一个问题

设 $N$ 为偶数。若指定中央区间内连一对素数都没有，称为该区间的「漏点」。一个全局反例必是每种中央窗的漏点。任一条路线只要在自己的窗口排除趋于无穷的漏点列，就足以解决本项目的充分大版本。它不会顺带给出有效起点和此前所有有限偶数的验证。

|路线|在研究什么|本轮最有用的结果|最后还缺什么|
|---|---|---|---|
|[1](community-hour/1.zh.md) 零点与比值|在一个指定的 $N$ 上看对称素数对|特定中央测试只需计入高度 $(256\log N)^2$ 以内的条带零点|奇特征二阶矩必须比对角量小一个确定值|
|[2](community-hour/2.zh.md) 共同余因子|比较 $N-pr,N-qr$ 同为素数的次数，$p\ne q$|受限粗行矩形一阶上界系数可取 $3.391153$，该版本去掉了两份预印本依赖|要把全尺度加权系数压到 $1$，或控制规定的超额行集|
|[3](community-hour/3.zh.md) 双斜率与谱|对一侧能分解、带额外同余约束的和求抵消|修正平移，改进非零行列式计数，扩展两段参数范围|困难点余下未平方指数 $8483/120000$，仍需真正的带相位节省|
|[4](community-hour/4.zh.md) Jordan 乘积权|给第 2 线的每行换权，固定一个阻尼参数|只需在一个固定参数证明一个绝对上界|两次反射素性带来的加性超额是否至多 $8\cdot10^{-17}$|
|[5](community-hour/5.zh.md) 奇偶反模型|检查现有输入能否识别人为删除的素数|指明哪类平均估计会被改权骗过，并给出检测盒|对完整素数的三因子盒证明亏损至多 $0.02$，仍要控制盒外|
|[6](community-hour/6.zh.md) 仿射抽样|把真素数行变成共享参数的分段二次序列|四阶矩改进抽样方差，放宽每块所需的事件占比|找到量足够大的同一批参数，真加权双补数的条件均值真能下降|
|[7](community-hour/7.zh.md) 混合行与全补数|把不同检验的贡献合在一起，避免重复扣款|得到容许相关标签的协方差扣除，以及两个精确的窗口预算|混合检验严格越过 $32/9$，或任一档的总有号和满足单侧界|
|[8](community-hour/8.zh.md) 分段平方权|用一处反射素数，衡量合数不同层的亏损|分段改变筛半径，给出六层有号检验与一个抽样版本|第 8.3.1 项，上界 $0.1606$。七层备选还缺两项|

**如何组合。** 2 与 4 共用余因子行，3 给其中可分解的部分提供色散估计，6 给出抽样误差。7 可以把若干行的检验合在一起。8 改测合数层的单个反射素数，借用的是 6 的单槽抽样技术。5 是检验这些方案有没有丢掉必要信息的对照。1 直接从固定模数的零点进入，不要求先完成其他七条。没有把仿射路线改成唯一主攻方向。

**社区进展。** 本轮勾选首批发布的 15 题已全部回读，其中 3 道中等、11 道困难、1 道研究级。14 道属有纸面路线的工具，8.4.1 是单列的研究目标。站内 2 项为 proved，13 项为 open。后者含 12 道工具和 1 道研究题。站内题面通过、社区有证明、本机已核证明和母题闭合分别记账。

## 2　接手前要对齐的量

对 2、4、5、7 的半窗版本和 8，取 $N=2x$，$I=(x/2,x]$，$L=\log x$，$\Pi=x/(2L)$。记

\[
S(N)=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
         \prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2},\qquad
a_n=\frac{\mathbf 1_{\mathbb P}(N-n)\log(N-n)}{S(N)} .
\]

乘积中的 $\ell$ 为素数。$a_n$ 是**反射端** $N-n$ 的真实权。部分路线使用排除 $\ell<\exp(L^{1/10})$ 后归一化的模型 $b_n$。$a_n-b_n$ 与 $1-a_n$ 是不同的比较量。第 1、6 和 7.1 节另用 $\log N$ 和本节以外的窗口。即使字母相同也不直接交换常数。

在 2 和 4 中，固定正整数 $r$，取 $X_r=x/r$，$u=\log_x X_r$，$\mathcal P_r=(X_r/2,X_r]\cap\mathbb P$。只保留 $m_r=|\mathcal P_r|>0$ 的行。令

\[
 F_r=\sum_{p\in\mathcal P_r}a_{pr},\qquad
 (V,T,Q)(W)=\sum_r W(r)\left(m_r,F_r,\frac1{m_r}
 \sum_{\substack{p,q\in\mathcal P_r\\p\ne q}}a_{pr}a_{qr}\right).
\]

内和有序，必须扣掉 $p=q$。$F_r$ 大只能说明这行的总量大。要控制所有行的平方，必须知道质量会不会异常集中。把内部配对改写成 $F_r^2$ 会把短行的对角项带回来。

## 3　逐线交接

### 3.1　固定偶数的奇特征矩、Mellin 和比值

取标准光滑过渡函数 $s$，$w(t)=s(8t-5)-s(8t-6)$，$W(u)=w(3u/2)$，$X=2N/3$。$W$ 关于 $1/2$ 对称，支撑包含于 $[5/12,7/12]$。令 $F$ 为 $w$ 的 Mellin 变换，$\chi_*$ 为模 $N$ 奇特征 $\chi$ 的本原诱导特征。记

\[
 Z_\chi(T)=N^{-1/2}\!\!\sum_{\substack{L(\rho,\chi_*)=0\\0<\Re\rho<1,\ |\Im\rho|\le T}}\!\!X^\rho F(\rho),
 \quad D_N=N^{-1}\sum_{(m,N)=1}\Lambda(m)^2W(m/N)^2,
 \quad \|Z\|_-^2=\frac2{\varphi(N)}\sum_{\chi(-1)=-1}|Z_\chi|^2.
\]

条带零点按解析重数计，中央零和其他纵坐标为零的条带零点都不能删。给定已列明的显式公式和按导子计的零点数估计，利用 $\|w^{(j)}\|_\infty\le 8\cdot4096^j(j!)^2$ 得到 Mellin 衰减。在 $T=(256\log N)^2$ 时有

\[
D_N-\|Z(T)\|_-^2=
 \frac1N\sum_{\substack{p+p'=N\\ p,p'\in\mathbb P}}
 \log p\,\log p'\, W(p/N)W(p'/N)+O(N^{-1/2}\log^2 N).
\]

这一条纸面转移无须把所有零点先放到临界线上。奇特征正交把同余关系化为对角和反射两部分，最后扣除真素数幂。若左端对每个充分大偶数均至少为 $N^{-0.49}$，就给出 $\gg N^{0.51}/\log^2 N$ 个有序表示。尚无这个下界。项目已有 Dirichlet GRH 输入用于另一些版本，零点位置本身不能给出所需的相位关系。

**社区与下一步。** 1.2.2.1 给正步长样本恢复二阶项的误差，1.3.3.1 控制短等差级数上的带权除数平方。前者不能制造比值积分的符号，后者不能把一个漏点扩成许多漏点。下一步需要指出一个真实交叉项，并在同一 $N$、同一窗下独立估计。互补窗相减后仅剩原反射素数和的情形已排除。还要保留复用项 RP-05，不能因图里写了「复用」就把它视作已证。

[精确公式与来源](scout/internal-proof-spectral.md) · [独审](scout/review-internal-proof-spectral.md) · [第 1 族 35 节点复核](community-hour/review-1.md) · [六个备选及失败条件](resume2232/mellin-screen.zh.md)

### 3.2　共同余因子与四标记

固定 $\nu=.1663$，按 $b_j=\nu/2^{j+1}$ 将 $0<u\le\nu$ 分成 $b_j<u\le2b_j$。各档用 $b_j^{3/2}$ 乘以半径 $R_j=x^{b_j/2}$ 的归一化 Ramanujan 筛平方，具体定义见[第 2 族开头](community-hour/2.zh.md)。记总量为 $Q_N,V_N$。有

\[
 \frac{V_N}{\Pi}\longrightarrow V(\nu)=\frac{2\log 2\sqrt{\nu}}{\sqrt2-1}\simeq1.36482594,
 \qquad
 \liminf_{\rm miss}\frac{Q_N}{\Pi}\ge V(\nu)+\delta_\nu,\quad\delta_\nu>0 .
\]

后一式沿任意趋于无穷的漏点列成立。核心只要全偶数 $\limsup Q_N/V_N\le 1$。先得到的 **3.391153** 是受限矩形上一阶总量的系数。要将它转为上述二次配对的上极限估计，需要对超标行直接选集，固定档再细分短区间，用二根上筛吸收额外的对数，分开非粗行，最后用可求和尾界放开档数。经过这些步骤，才有第 2 族 2.1 所写的 $1\le\liminf Q_N/V_N\le\limsup Q_N/V_N\le K_c$。没有得到逐行常数 1，也没有把全尺度极限定在 1。此前[尾部稿](round2/scale-tail.md)给出 $3.442001717037$ 这一档。四标记把第三步的外包上界 $3.405763856\ldots$ 减去第四步能保留的 $0.014611772\ldots$，经有理包围取安全值。在相同全尺度统计量上，移交后只能得到一个较松的上界，不能由此估计真实值离 1 有多远。

**适用范围。** [替代论证](scout/four-mark-alternative.md)在首数组为素数区间、模数权分离且第二三模数槽符合粗糙条件时可直接走 ABL 定理 2.3，不需要 K5 和 WZS 两份预印本的定理。该结论有加性余项，适用于所选行集的合计，不能转成任何一个短行的相对误差。旧题 39 的 $W_R(r)=1$ 需 $P^-(r)>\lfloor R\rfloor$，只有 $P^-(r)\ge y$ 不够。旧题 42 的柯西界给下界，不能反向使用。

**社区与下一步。** 2.4.1 给三个容器的分装和首次溢出判定，2.5.3 给倍数子序列的二次重数。后者是第 3 线也用得到的计数方法。下一步是 2.3.5，在已选定参数顺序下对同一 $N$ 的前 $J$ 档正部超额做加权总控制。只改筛主项的末位常数不能达到系数一。

[配对归约](round2/scale-pairs.md) · [四标记数值独审](scout/audit-four-mark-row.md) · [替代证明独审](scout/audit-four-mark-alternative.md) · [第 2 族独审及两条补充依赖](community-hour/review-2.md)

### 3.3　双斜率、两次色散与混合尖点

**先修了一个确实错误的换元。** 原来在第一轮就约掉分母 $b$，不能保证所得代表满足 $bn$ 的整除条件。修正版同时保留行因子 $j$ 和分母 $b$，再用单位类平移把第二轮改写成完整和。此时还有 $e_{Jb}(k\bar s)$。社区 [3.3.1](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-two-slope-shifted-residue-lift) 与 [3.3.2](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-shifted-unit-fiber-character-transport) 已标为 proved。正是这两个有限步骤。旧题 76 的完整双中心频率变换不能替代带额外模数的平移。

**真正降低成本的是非零行列式的计数。** 对不同素数 $i,i'\asymp T$，$0<|h|,|h'|\le H$，$2H<\min(i,i')$，令 $\Delta=hi'-h'i$，$0<|gf\Delta|\le 2V$。设 $d_h=\gcd(|h|,|h'|)$，$M_h=\max(|h|,|h'|)$。可能的行列式有 $O(V/(|gf|d_h))$ 个，每个有 $O(Td_h/M_h)$ 对整点。按最大坐标求和，两个调和和只付次幂，得到

\[
 \sum_{r_0,s}\|a_{r_0,s}\|_2^2\ll x^{o(1)}T^2HV .
\]

这是独立的有限计数。先用素数互异做单射，再放弃素性来数格点。对于 $i=i'$、零行列式、零频率须分别付账。接入谱公式时还要保留混合尖点估计 (M)、系数分离、固定带及端点条件。特别是 $D=ru$ 平方自由，$(r,u)=1,r>1,(A,D)=1$，两列不随求和模数 $c$ 改变。$r=1$ 会把同尖点的对角项带回来。

|无额外行权的分组|可取的严格上端|已核示例|非对角平方项指数|
|---|---:|---:|---:|
|窄窗口|$u<12479/150000$|$.082$|$-179/75000$|
|宽窗口|$u<47/600$|$.078$|$-1/1500$|

这里 $u=\log_x B$，与余因子行里的 $u$ 不同。沿用各盒其余坐标和固定正下端。等号不给严格节省。平方项的余量退回原和还要经过开方与两次柯西，不能原数照搬。

**缺口。** 在 $(p,d,t,u)=(1/3,.50005,.168,.150)$，最大未平方指数从 $68287/768000$ 降到 $8483/120000>0$。令 $V_*=BFHT,K_*=BT$。按[独审第 5 节](community-hour/audit-lattice.md)，只需在 $\log_x(V_*K_*/(VK))\le8543/46875+o(1)$ 的危险块上再省 $x^{.071}$ 这一档的因子即可完成这个单点估计。满长块得不到上述短行列式收益。即使完成单点，仍要把一侧因子化的检验接回双真素数。

**另一个可复用的局部结论。** [17:11 的三因子区间稿](PROGRESS-1711.zh.md)在 K5 命题 7.1、指定 ABL 输入及相应谱估计下，对每个 $N=2x$，按三枚互异素数的指数 $a\le b\le c$ 取

\[
 .14868\le a\le .156,\quad .500001<a+b+c\le.520,\quad a+b\le.33330,\quad c\le.21550 .
\]

以 $q$ 表示其乘积，允许 $e\le x^{.027}$、$(qe,N)=1$。对给定有界权 $|\lambda_e|\le1$ 和固定 $C>0$，有

\[
 \sum_{q,e}\lambda_e\left(\sum_{\substack{x\le v<3x/2\\ v\in\mathbb P,\ v\equiv N\bmod qe}}\log v
 -\frac{x}{2\varphi(qe)}\right)\ll_C x(\log x)^{-C}.
\]

这里 $0.547$ 是这个受限族的模数上限。不能把绝对值移到每个模数内，也不能据此声称任意模数的分布水平为 $0.547$。这项的用途在 7.3，和 3.5 的宽分组目标分开验收。

[同余修正版](round2/pair-dispersion-corrected.md) · [同余独审](round2/audit-pair-dispersion-corrected.md) · [混合尖点与出处](round2/mixed-cusp.md) · [第 3 族独审](community-hour/review-3.md) · [格点补充的第二人复核](community-hour/audit-lattice.md) · [三因子应用复核](round2/audit-full-layer.md)

### 3.4　固定 Jordan 参数与正乘积权

仍用第 2 节的行。取 $\alpha_s(v)=1-e^{-sv}$，$J_s(r)=\prod_{\ell\mid r}(1-\ell^{-s/L})$，$A_s(r)=\alpha_s(u)J_s(r)$。乘积对不同素因子各取一次。记 $Q_s=Q(A_s)$，

\[
 M_s(\nu)=s\int_0^\nu(1-e^{-st})\frac{dt}{t},\quad
 Y_s=Q_s/\Pi-M_s(\nu),\qquad
 Z_s=(Q_s-2T_s+V_s)/\Pi .
\]

**固定 $\nu=.1663,\ s_0=8\,000\,000$。** 纸面复核的漏点下界先在同一平方自由支撑 $1\le\omega(r)\le57$ 上付出对偶代价，得到 $.00067^2/(625s_0)=8.978\cdot10^{-17}$。扩大到全行时先扩大非负的内方差。去中心再付至多 $2\cdot10^{-20}$，仍有 $8.976\cdot10^{-17}>8\cdot10^{-17}$。所以 4.3.6 只要求逐偶数 $\limsup Y_{s_0}\le8\cdot10^{-17}$。**这是加性误差。** 目前只有漏点会迫使超额的方向。

四个备选分别是 4.2.4 的 $\limsup Z_1\le0$、4.4.4 的整数采样指数衰减、4.5.8 的 3 至 51 个标签正权相关下界和 4.6.4 的 3 至 13 个因子亏损上界 $.046$。各用自己的权。要求少一个参数不能代替对真实素数的控制。

**社区与下一步。** 4.2.1 只发了三参数有限比较，平台档位中等，完整的极限和尾部传递仍属困难。4.5.3 处理相交数对的组合费用。接手时先区分极限次序及固定支撑，再看何处能控制 $Q_s$ 的超额。只有相对比趋于一时，不能在很大的主项旁边辨别这么小的绝对差。

[固定参数推导](round2/jordan-explicit.md) · [独审](round2/audit-jordan-explicit.md) · [第 4 族 44 节点和五个选择](community-hour/review-4.md)

### 3.5　奇偶反模型与真实素数的区别

固定正整数 $Q$ 后，在普通素数上构造一套乘子 $c(p)\in\{0\}\cup[1,2]$ 和趋于无穷的 $12\mid N_j$。按[原稿](community-hour/5.zh.md)的前提，$N_j\notin\operatorname{supp}c+\mathbb P$，$S(N_j)\ll1$，且 $D_{20}(N_j;c)>.75$。在固定 $q\mid Q$ 的所有前缀剩余类上，改变量是 $O_Q(X/\log^5 X)$。沿所选目标，带约数权的整除区间**改变量**可对 $d\le x^{1-\epsilon}$ 求和到 $O(x/L^A)$，每个 $\epsilon,A$ 先固定。

两处限定不能略掉。其一，反例删掉了一些真素数，又给另一些加权。它没有排除所有普通素数表示。其二，原素数的 U3 和加强蓝组消去仍要先有，才能说改权继承这些估计。这里没有证明普通素数有接近 1 的分布水平。

**检验真行。** 5.8 取 $b=.44,s=400$，$n=pqr\in I$，三枚普通素数的指数依次在 $(.05,.10),(.15,.23),(.665,.81)$。要证明完整单位权下

\[
 \limsup_{N\to\infty,\ 2\mid N}\frac1\Pi
 \sum_{n\in\mathcal R_N}(1-a_n)J_{400}(n)\le .02 .
\]

整数模型质量大于 $.29$，此式会迫使真反射质量大于 $.27$，能看出强反模型在该盒上挖掉的全部质量。即使这一项成功，要合成同稿的小于 $.2$ 目标还缺盒外小于 $.18$ 的界。此前的[窄检验](PROGRESS-1643.zh.md)在 K5 输入下能分出固定分配的两个模型，允许改配则不够。

**社区与下一步。** 5.1.2 给相反单调权的区间选取误差，5.3.2 给重叠稀疏三元组改权的稳定性。它们可以筛掉无效的证明策略。下一步的试验要明确指出使用了完整素数的哪条结构。

[改权行的独审](community-hour/review-5.md) · [相对误差反模型](round2/jordan-parity-pressure.md) · [窄检验独审](round2/audit-rough-separation.md)

### 3.6　仿射抽样、分段二次序列与四阶矩

固定充分小的 $0<a<.01$，取 $L=\log N$，$H=N/2$，素标签 $q\nmid N$，$N^a<q\le N^{1/2-a}$。在每个倍长区块 $Q\le q<2Q$ 取素数 $N/Q<p<2N/Q$。保留[原来的分母、区间和完整平方权](community-hour/6.zh.md)，各块独立。令

\[
 \mathscr D=L^4W/S^2,\quad 1\le W\le L^4,\quad s=\lceil p\mathscr D/Q\rceil,\qquad
 k_q=[Aq+b]_p,\quad j_q=[Cq+d]_p .
\]

$A,C$ 各在 $[0,s)$ 的整数上均匀，$b,d$ 各在全域均匀，四者独立，块内共用。取模的商固定后，$N-qk_q$ 和 $N-qj_q$ 都是分段二次多项式，允许退化成一次。删去 $k_q=j_q$。权重在有号子集和求完后整体平方。真实表 $P$ 用反射素数的对数权，模型表 $M$ 用小素数排除，$G$ 则用 Mangoldt 项减模型。

**纸审确认的节省。** 在上述同一抽样律下，把频率比的短整数关系和真实行的八个剩余类排除条件一起使用，得到下表。常数可依赖 $a$。每个方差都绕其自身的算术均值计算。

|两列|单块方差上界的阶|独立各块汇总后的阶|
|---|---|---|
|$PP$|$S/(WL^3)$|$S/(WL^2)$|
|$PM,MP$|$S/(WL^3)$|$S/(WL^2)$|
|$MM$|$S/(WL^{3.9})$|$S/(WL^{2.9})$|
|$GG$|$S/(WL^3)$|$S/(WL^2)$，此前为 $1/W$|

令 $W=L^4$。沿中央漏点，有号低值事件 $Z_{\rm long}(G,G)\le1/9-2\epsilon$ 的概率至多 $O_{a,\epsilon}(S/L^6)$。若每个漏点能让同一事件的概率至少 $L^{-6+\tau}$，固定 $0<\tau<6$，便矛盾。对正表逐块选择，原来要求概率至少 $L^{-3+\tau}$，新方差允许放宽到 $L^{-5+\tau}$，$0<\tau<5$。这是**单块门槛**，不能解释成所有块联合事件的概率下界。

**还需分别补三处。** ① 对非单项权，按固定网格 $h=L^{-5}$ 用非负阈值和 $V_h$ 包住原权，所有层必须用同一批参数。② 对真实双补数，必须同时保留两处素性和排重，分别给边际分布不够。③ 对坏短段，先做方差再修剪，已有总成本 $O_a(L^{-3})$。若走 6.2.2，仍须找到 $\Pr(E)\ge N^{-A_0}$ 且 $\mathbb E(V_h\mid E)\le16/9-2\epsilon$ 的事件，$A_0,\epsilon$ 固定。选一对好参数不够。

**社区与下一步。** 6.1.1 是有限双表方差，6.1.2 是独立块亏损与选样。应先看候选参数是否真的改变联合命中核。只按斜率挑选、仍让两个截距独立均匀时，双槽命中概率恒为 $p^{-2}$，均值不会下降。

[原短表](deep/short-list.md) · [正权版](deep/positive-graph.md) · [第 6 族独审](community-hour/review-6.md) · [四阶谱推导](scout/fourth-spectrum-slopes.md) · [独审及实测范围](scout/audit-fourth-spectrum-slopes.md)

### 3.7　混合行、全补数与有号总预算

**方案一。** 在第 7 族的中央窗与迭代极限下，$r,y$ 是同一标签上的两种非负行强度，字母 $r$ 在此处不表示整数余因子。漏点迫使 $\mathbb Er=4/3+o_*(1)$，$\mathbb E(r+y-4)^2=o_*(1)$。故

\[
 J(Y)=\mathbb E(r-1)^2+o_*(1)=11/3-\mathbb E(ry)+o_*(1)
 \ \ge\ 1/9-o_*(1).
\]

对同一批检验令 $z_j=f_j-\mathbb E f_j$，$b_j=\mathbb E[(r-\mathbb Er)z_j]$，$d_j=\sum_h|\mathbb E(z_jz_h)|$。7.1.3 给 $\mathbb E(ry)+\sum_j b_j^2/d_j\le32/9+o_*(1)$，零分母项记零。它允许标签重叠。若能由真实素数的附加结构给出同一量的下极限至少 $32/9+\gamma$，固定 $\gamma>0$，就排除漏点。已有分片只给混合项 $.00104+\delta$ 一档的正贡献。不能把相同标签的贡献重复加入，也不能用达到等号代替严格超额。

**方案二。** 回到半窗，令 $P=\sum_{p\in I,\ p\ {\rm prime}}a_p$。$T$ 是[原来同一个带标记的有号和](round2/compact-bridge.md)，$T'$ 把最小因子冻结在有限个带内。采用 K5 预印本命题 7.1、指定 ABL 输入和筛估计，预算全部除以 $\Pi$。

|固定 $\nu$|已得 $P+T$ 下界|已付 $\lvert T-T'\rvert$ 上界|还缺 $T'$ 上界|若补齐，余量|
|---:|---:|---:|---:|---:|
|.14970|.000687|.000001|.000679|.000007|
|.14964|.000082|.0000005|.0000795|.000002|

每一行自成一组，任一行成立即可。若只对漏点列证明上界，只能据此排除漏点，不声称对其他偶数得到表内的表示数下界。这里 $T'$ 与[整层稿](round2/full-layer.md)的另一种权不同，不能搬用它的常数。

**社区与下一步。** 7.1.3 给协方差扣除的有限引理，旧 71、72、77–80 负责组合与变换。7.3.2 的 $s$ 是三枚**指定**模素因子里的最小者，$e$ 可以含更小的因子。要按 $10^{-5}$ 的上取整细格先交付带指定卷积数组的双线性估计，再合并到 $10^{-4}$ 费用格。单用粗格最多控制到 $.00006$，所需误差是 $.00002$。第 3 线已有的受限进展式不能直接当作 7.3.2 所需的任意指定盒内双线性输入。即使补上，也只能降低 7.2 的部分费用。

[第 7 族独审](community-hour/review-7.md) · [混合量与张量](round2/tensor.md) · [紧支撑归约复核](round2/audit-compact-bridge.md) · [四行条件及输入范围](round2/vanishing-four.md)

### 3.8　标记素因子之后再选平方权

这里「八层」只表示最多八个素因子。实际检验的是平方自由且 $3\le\Omega(n)\le8$ 的六层整数。取 $t(d)=\log_x d$，$\alpha=1/6$，$e=.4999$，将 $[\alpha,b)$ 等分成 $J$ 段 $[\ell_i,r_i)$，并取

\[
 U_0=(e-\alpha)/2,\quad U_i=(e-r_i)/2,\quad
 H_i(n)=\sum_{d\mid n}\mu(d)(1-t(d)/U_i)_+^{m_i}.
\]
\[
 G(n)=(d_\alpha(n)-1)H_0(n)^2+
 \sum_{i=1}^J\sum_{\substack{p\mid n,\ p\text{ 素}\\\ell_i\le t(p)<r_i}} H_i(n)^2,\quad
 T_K=\frac1\Pi\sum_{\substack{n\in I,\ n\text{ 平方自由}\\3\le\Omega(n)\le K}}(1-a_n)G(n).
\]

$d_\alpha$ 只数指数小于 $\alpha$ 的不同素因子。标记越大，留下的筛半径越小，平滑误差计入后仍需 $e+2\delta<1/2$。单素数项系数是 $-1$，双因子仅在两者都达到 $b$ 时为 $-1$，三因子以上 $G\ge0$。**$1-a_n$ 仍能变号。**

若平衡半素数的真质量至多为模型的 $c$ 倍加 $o(\Pi)$，取遗漏层成本 $D_K$，那么沿趋于无穷的漏点列

\[
 \liminf T_K\ \ge\ 1-(c-1)\log((1-b)/b)-D_K .
\]

这一式说明社区的两题为何都值得做。8.1.1 负责平方权的符号和标记后的模数支撑，8.4.1 尝试直接降低半素数的费用。两题属于不同的验收级别。

|检验|已算到的必要后果|仍需足以产生矛盾的上界|
|---|---|---|
|$K=8,\ b=.45,\ J=68$，全三次核，$c=4$|有理证书的下界常数大于 $.160694745$|8.3.1 需 $\limsup T_8\le .1606$|
|$K=7,\ b=.45,\ J=68$，旧选择|同一算法算到约 $-.419633394$|这组参数没有给出正下界，不能删去第八层|
|$K=7,\ b=.42,\ J=68$，全三次核|**若** 8.4.1 使 $c=2.4$，则扣款后仍大于 $.01598$|还需 8.4.3 的 $\limsup T_7\le.01598$|
|$K=9,\ b=.45,\ J=170$，112 段四次及 58 段三次|另一套证书大于 $.095130290$|8.6 另需同一权的 $\limsup T_9\le .095$|

[开放题 8.4.1](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-reflected-balanced-semiprime-window-cap) 要求每个 $\epsilon>0$、所有充分大整数 $x$，对 $x/2<pq\le x$、$p<q$ 均为素数、$p^{50}\ge x^{21}$、$2x-pq$ 也为素数的项有

\[
 \sum_{p,q}\log(2x-pq)\le
 \big((12/5)\log(29/21)+\epsilon\big)S(2x)\Pi .
\]

已有近等因子的结果要求比值小到 $(2x)^{.02}$，这里容许到 $x^{.16}$。单个小整数失败或对大多数偶数成立都不决定这个命题。8.4.1 单独完成也不足以推出哥猜。

**另一个单侧充分的抽样判据。** 在 8.5 固定实验取 $W=L^4$，$0<\eta<1/16$。$B_{\rm int}$ 是完整整数层 $G$ 的总量除以 $\Pi$，$Y$ 仅抽样最小素因子 $q\ge x^\eta$ 的反射质量。丢掉的 $Ga_n$ 非负，所以有单侧精确关系 $T_8\le B_{\rm int}-\mathbb EY$，不需要再付截断误差。若有漏点，固定 $\epsilon>0$ 后

\[
 \Pr(Y\ge B_{\rm int}-.1606+\epsilon)\ll_{\eta,\epsilon} L^{-4}.
\]

只要对每个充分大偶数证明同一事件的概率至少 $L^{-3}$，就矛盾。这里用单槽、要找高值事件，第 6 线用双槽、要找低值事件，不能对调。该充分条件尚无证明，也没有证明它比 8.3.1 更容易。

**接手建议。** 先沿 8.3.1 明确一个可控的真实有号和。社区若给出 8.4.1，则按七层自己的权重核对 8.4.3。任何只证明分层整数质量或只给方差的结论都不能当作后者。

[标记平方权原稿](round2/jordan-staged.md) · 有理包围实录 · [数值证书独审](round2/audit-jordan-staged.md) · [八层全链独审](community-hour/review-8.md) · [抽样单侧改进](scout/review-internal-proof-finite.md)

## 4　哪些尝试已经失败

下表选用已归档的最小结构例子或小整数见证。没有做全范围最小性搜索。每个反例只否定所指的推断。

|检验|见证与结果|下次不要再省掉的条件|
|---|---|---|
|1 老单窗|[原 V1 的混叠项](scout/v1-alias-obstruction.md)在较细区间算术网格上的有号上包围小于 $-.03338$|旧权和倍数选择器不能继续沿用。它不否定新中央窗。1.2.3 的插值点数随 $N$ 增长，固定 $B,C_B$ 后取 $n=\lceil C_B\log N\rceil$|
|2 一阶总量|两等长行，权全为 0 和全为 2。$T=V$，对角占比 $2/m$，$Q/V=2(1-1/m)$|均值准确和对角小不能推出异项系数一。该数组未保留真实反射素数|
|3 旧同余|[具体例](resume2232/community-map.zh.md)取 $N=46,a=3,b=5,q=3,i=13,s=7,n_1=17,n_2=11,f=2$。旧 $X=563$ 使 $qiX+A=22049$ 除以 85 余 34。$m=41$ 有真解|不可直接消去分母。该例检验有限同余，不检验渐近盒|
|4 相对误差|[改权对照](community-hour/5.zh.md)中 $Q_s/V_s$ 的迭代极限为 1，加性差仍可在 $[291.888,291.890]$|先固定 $s$，按指定主项核算绝对偏差|
|5 任意乘子|误差 $(1,-1,1)$ 的连续区间预算为 1，乘 $(1,0,1)$ 后变为 2|5.1.2 需要相反的单调方向。不能对任意乘子使用|
|6 相关斜率|$p=3$，标签 0、1，表为相等指示。强制两斜率相同，方差 $8/9$，独立版本只给 $4/9$|两个均匀边际不能替代联合律|
|6 等权替代|$N=200002,\ a=1/200,\ q=3$，槽 $5\cdot3457,16703,7\cdot2381$ 的反射均为素数，首项组合权恰为零，后两项严格正|必须保留有号子集和的整体平方|
|6 相位判别|取奇素数 $p$，$A=1,C=2,b=(p+1)/2,d=1$，行列式为 $-p$。频率 $(-2,1)$ 相位变成常数|要看有限域中可逆性。即使可逆，$Q=o(N^{1/3})$ 时也可能有几乎不变的短二次相位|
|7 平均强迫超额|常数行 $r=4/3,y=8/3$ 恰好等于 $32/9$。对张量同时改变两个坐标的符号还可保持展平奇异值，却改变有号收缩|需真实的方向信息或额外相关估计。旧 7.5 也已撤回，遗漏的相对量只有 $O(S/L)$|
|8 直接剪层|取旧 $b=.45$ 的七层证书下界为负|只说明该份成本证书不够，不能宣布七层命题为假|

[有限和复核](scout/review-internal-proof-finite.md) · 图上 15 个排除节点及各自范围 · [三因子实际小例](community-hour/5.zh.md)。在后一组中，$N=24000000$ 的盒中实际命中 0 项，而相邻 $24000012$ 命中 7009 项。该处记录的是无权计数，有限数据不证明或推翻渐近上界。

## 5　文献和源码从哪里接入

本节只摘录截止前的材料，未重新检索。[OpenAI 固定树](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory) 为 **0a7d702ba75db81ba09de7600adeefcd637588c1**。全目录扫描、原稿阅读、源码核对和 Lean 复编分别计。初始扫描 42,810 个数论文件，两个根模块的 5,624 个文件做了[静态闭包检查](../static-check.md)。末轮有限和笔记对照 26 份源码，谱笔记对照 89 份及 formalization.yaml，两份清单可能重叠。[12 篇逐稿判断](oai12-goldbach.zh.md) · [内部工具表](deep/README.zh.md) · [文献检索存档](scout/live-exploration.md)。

|固定源码锚点|本机实际用到的部分|不能直接搬用的部分|
|---|---|---|
|[LogProfiles 173–214](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Mellin/LogProfiles.lean#L173-L214) 及 [318–370](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Mellin/LogProfiles.lean#L318-L370)|单位群特征正交，有限域 Gauss 展开给 $p\sum_z|\sum_{n_i=z}a_i|^2$|无碰撞只剩 $p\sum_i|a_i|^2$。不能写成受限频率的节省|
|[FiniteFourier 43–107](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ShortEgyptian/FiniteFourier.lean#L43-L107) 与 [ResidueFourierParseval 69–74](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/JointDickman/Probability/ResidueFourierParseval.lean#L69-L74)|单位相位、分离变量，全域扩张。单位群均值到全槽的归一化有 $p/(p-1)$ 因子|不能把带符号行当概率测度。截短块的有效素标签数需另算|
|[MatrixPhases 285–313](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Cusp/MatrixPhases.lean#L285-L313) 与 [SquarePhaseFactorization 403–418](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/GaussSum/SquarePhaseFactorization.lean#L403-L418)|奇特征域、非平凡加性特征、非零二次项时，完整和有平方根量级|短区间补全要付对数。纯线性频率 1 在短区间上仍可能完全不省|
|[RoughFourier 101–133](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/RoughFourier.lean#L101-L133) 与 [MinorArcShiftedFiber 47–91](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Fourier/MinorArcShiftedFiber.lean#L47-L91)|四次矩转加法碰撞，平移能量用柯西控制|整数频率和模频率要另付回绕。真实反射条件仍要进入筛|
|[FiniteRoughSieve 36–60](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/FiniteRoughSieve.lean#L36-L60)、[SieveIntersections 48–90](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/SieveIntersections.lean#L48-L90)、[SieveModel 171–188](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/SieveModel.lean#L171-L188)|互素模数的三维剩余类、CRT 与有限截断。把探测谓词换成八个禁平面|消去额外的对数损失还依赖本地秩二计数和半径 $p^{.05}$ 的 Selberg 平方|
|[OffDiagonalEnergy 18–83](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/JointDickman/Counting/OffDiagonalEnergy.lean#L18-L83)|拆出对角与非对角项，定位 2、6 两线缺的输入|正能量下界、既定支撑和对角可忽略性都是实质前提|
|[SmoothLogCellProfile 13–38](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Construction/SmoothLogCellProfile.lean#L13-L38)、[SmoothPrimeMeanTest 12–46](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Construction/SmoothPrimeMeanTest.lean#L12-L46)、[显式公式 23–31](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/PublishedSmoothExplicitFormula.lean#L23-L31) 与 [零点计数 12–42](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/CharacterFullZeroCount.lean#L12-L42)|第 1 线的具体权、带重数的全条带计数和正确符号|[Mellin 估计 61–87](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/SmoothMellinBounds.lean#L61-L87) 加本机全阶导数界才给短截高。没有正缺口|
|[GRH 声明 179 起](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179)、[Chebotarev 24–30](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Chebotarev.lean#L24-L30)、[Gaussian 73–154](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Gaussian/Proof.lean#L73-L154)|项目沿用的 Dirichlet GRH 及固定数域、固定带的输入，支持某些分组或光滑转移|不能直接给随模数增长的数域一致性，或指定每个 $N$ 的纵坐标配对|
|[Kloosterman 26–57](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Jacobsthal/Primes/KloostermanPrimeBound.lean#L26-L57) 与 [高次幂估计 109–136](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Jacobsthal/Primes/PrimePowerBound.lean#L109-L136)|单素模非零频率的四次幂至多 $3p^3$ 及素数幂约化|单模绝对值界不足以合成第 3 线混合尖点的谱平均|
|[ABC 46–95](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L46-L95) 与 [Vojta 45–93](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Main.lean#L45-L93)|用根基与高度先检查是否会强迫例外|第 8 线平方自由合数 $n$、$p=N-n$ 为素数时 $\operatorname{rad}(pnN)=pn\operatorname{rad}(N)>N^2/8$。根基下界自动满足，不区分这些行|

上述源码的进一步适用条件、失败例及未审部分分别在[有限频率原笔记](scout/internal-proof-finite.md)和[谱与数域原笔记](scout/internal-proof-spectral.md)。固定树使用 Lean 4.34.1 和 Mathlib d13f23b7，与研究台不同。项目采用的定理与这份固定树自身的[全局审阅标记](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/formalization.yaml#L2308-L2309)要分开。未作整树复编、公理审计或跨版本导入。

### 5.1　原论文与实际用途

- [Travor Zihao Liu，Hexagon 2612.01049v1 第 11 页命题 2.3](https://hexagonmath.org/pdf/2612.01049v1#page=11)给固定窗转移。[李嘉旻、刘建亚修订稿](https://hexagonmath.org/2612.01076v1)的谱条件、[Gou–Wang–Xu 比值路线](https://arxiv.org/abs/2611.18825)与之分开。第 1 族的[两点比较](ratios/small-box.md)及[有限移位](ratios/finite-shifts.md)仍缺有号积分下界。
- [Assing、Blomer、Li，Uniform Titchmarsh divisor problems，定理 2.3，第 4–5 页](https://arxiv.org/pdf/2005.13915v1#page=4)，[发表记录](https://doi.org/10.1016/j.aim.2021.108076)。第 2 族替代证明按互素条件、支持及权的独立性逐项代入。[Ford–Maynard 式 (8.5)](https://arxiv.org/pdf/2407.14368v1#page=65)给有号最小因子窗的构造思路，实际固定偶数版见[本地紧窗](round2/ford-compact.md)。
- [Wang–Zhu–Song v1 §3.2、§§3.4–3.7、命题 4.1](https://arxiv.org/pdf/2612.04863v1#page=17)是四标记方案的来源之一。[Karalis–Cleveland 预印本第 18 页命题 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18)仍用于 7.2 和指定进展式。第 2 族已找到不依赖该输入的版本，不得据此对所有路线一并删去。[K5 专项复核](round2/audit-k5-section7.md)。
- [Li v2 第 11 节](https://arxiv.org/pdf/2611.29075v2#page=25)、[Lin 第 4 节](https://zenodo.org/records/24635812/files/SpectralFiveElevenths_UnconditionalTruncatedGoldbach.pdf#page=14)提供两次色散和提取大指标的办法。[Kıral–Young §§2.2–2.3](https://arxiv.org/pdf/1710.00914v1#page=4)、[Pascadi v3 §§3.2–3.4](https://arxiv.org/pdf/2404.04239v3#page=13)提供尖点与谱输入。保留[本机混合尖点核对](round2/audit-mixed-cusp.md)的假设，不把固定余数或同尖点的估计直接代替它。

## 6　社区题与本机证据怎么读

### 6.1　旧题

旧八十项回读在 18:15:48 已全部标为 proved，其中 11 项含显式前提。第 76 项在 17:26 的早期快照中仍为 open，现以较晚状态为准。第 5 项旧版遭反驳，对照时采用修正版。没有在本机复编这 80 份社区证明。

[逐题接入表](resume2232/community-map.zh.md)的原始用途分级为 13 个局部可直接用、9 个经过变换可用。这是针对当时指定的消费者，其中也包含诊断和备选用途。优先对照 35 的 Jordan 乘积、56 的按因子分摊、42 的方差下界，再看 38、39、41、66、73 的筛权和移交条件。第 76 项更新不使带额外模数的二次相位自动消失。旧 77–80 仍不能给出混合谱总估计。

### 6.2　这次发布的范围

- 本机对题面使用 Lean 4.36.0、Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842。双斜率检查样例中的退出码 0 只说明题面合法。本机没有交付哥猜 Lean 证明。

### 6.3　阅读顺序


若以后明确恢复数学研究，接手时先读各族独审，再用其下的子节进入相应消费者。题面证明完成后先对齐真实参数、量词、权重、归一化和依赖。最容易误判的三处是把 3.3 的等式当成后续相位已抵消，把 6 的集中性当成均值正确，把 8 的漏点强制下界当成了全偶数上界。

[前期时间线 15:11](PROGRESS-1511.zh.md) · [15:35](PROGRESS-1535.zh.md) · [16:02](PROGRESS-1602.zh.md) · [16:43](PROGRESS-1643.zh.md) · [17:11](PROGRESS-1711.zh.md) · [18:17](PROGRESS-1817.zh.md)。历史回读和旧截止时间只供溯源。

## 7　本轮数学工具索引

「本轮」指本工作区得到、改造或写成接口的结果。未作全球优先权判断。第 7.1 节保留完整分析用途，第 7.2 节列全部 14 个有限工具的精确题意，按用途查找。第 7.3 节区分以前已经能复用的输入。公开状态固定在 19:03:01，后续 97 项另记。

### 7.1　需要纸面条件的工具

**7.1.1　四阶能量与短斜率，路线 6 → 4、8。** 本轮改造。第 3.6 节原抽样律、零填充和完整 $P,M,G$ 表下，令 $B_q=A_q+H/(qL^2)$，$B=\sum B_q$，$F,F'$ 为同口径的两张表，$p$ 随倍长块取。用

\[
 Z(F,F')=\sum_q \frac{p^2}{BB_q}1_{k_q\ne j_q}F_{qk_q}F'_{qj_q}
\]

代替穷举各行的异槽乘积。其期望为 $\sum_q ((\sum_k F_{qk})(\sum_j F'_{qj})-\sum_k F_{qk}F'_{qk})/(BB_q)$。通过限制频率比的短整数关系和八个禁平面，得到第 3.6 节四种方差界。对角需在同一表内扣除。符号展开四项不独立。Jordan 行换成固定 $s$、固定带 $0<d_0<u\le\nu$ 且容许同余标签碰撞后，只能按对应稿的 $O_{s,d_0}(1/W)$ 方差使用。第 8 线单槽也只用 $O_{K,\eta}(1/W)$。[原推导 §§1–5](scout/fourth-spectrum-slopes.md)和[独审 §§2–7](scout/audit-fourth-spectrum-slopes.md)通过，未做整条 Lean。不能用单次全频率 Parseval 代替。

**7.1.2　非零行列式按步长计点，路线 3。** 本轮独审中提出并由另一人复核。第 3.3 节的条件外要求 $g,f\ne0$，$v=gf\Delta$，素数 $i,i'$ 区别且同阶，$s$ 为同阶自由指标。纤维中先固定互异素数的顺序，$v$ 的有号三因子分解至多付 $4\tau_3(|v|)$，再转整点计数，得到平方范数和 $\ll x^{o(1)}T^2HV$。替代大块人口与最短差两个极值同时收费。$i=i'$ 时须改用 $x^{o(1)}T^2H^2\min(RFH,V)$。有限引理本身不需谱输入，区间扩展仍需 (M) 及同一 $b$ 下共用的系数列。[原提案](community-hour/review-3.md) · [独立复核 §2–5](community-hour/audit-lattice.md)。后者带 57,600 个计数输入的试算，未做 Lean。

**7.1.3　四标记的解析接法，路线 2。** 本轮替代推导，以 ABL 定理 2.3 为既有输入。$X=PM\asymp x$，固定 $c_*,\epsilon_*>0$，$X^{\epsilon_*}\le P\le X^{1/3+o(1)}$，$J\subset(P,2P]$ 是区间，$E\subset(M,2M]$ 是任意选取的整数集，$P^-(r)\ge y$，全矩形 $c_*x\le N-pr\le2x$。对任意固定 $A>0$ 有

\[
 \sum_{r\in E}\sum_{p\in J\cap\mathbb P}a_{pr}
 \le 3.391153\,|E|\,\#(J\cap\mathbb P)+O_A(xL^{-A}).
\]

谱代入取 $q_A=c_0=d_0=1$，$\theta=7/64$，平方界为 $2\theta=7/32$。相位 $e_{s_Ac_A}(a n_A\overline{r_A d_A})$ 需要 $(r_A d_A,s_Ac_A)=1$，在所用推导还核了 $(r_As_A,a)=1$、$(s_A,r_A q_A)=1$ 以及相应的分离、粗糙和支撑条件。分组工具只负责实现模数预算。**不能用 $3.391153$ 作为每行的上限，更不能直接和全尺度二次配对的 $1$ 相减来宣称已缩短某个证明距离。** 第 3.2 节所述等口径上极限比较需要额外的超额集与尾部移交。[原改造 §6](scout/four-mark-alternative.md) · [独审 §§1–6](scout/audit-four-mark-alternative.md)。原论文公式按作者公开版核对，期刊排版未逐行复核。没有整条 Lean。

**7.1.4　Jordan 固定参数与分段平方，路线 4、8。** 两个独立工具。前者以第 3.4 节同支撑的非负乘积和对偶首矩为输入，取代对一族不断增大的 $s$ 求一致误差的要求。固定 $s_0$ 后漏点迫使 $\liminf Y_{s_0}>8\cdot10^{-17}$，上界仍缺。后者以第 3.8 节同权的平衡半素数费用和截层尾项为输入，用标记对应的 $U_i$ 取代所有标签共用半径。先固定平滑和小素数截断取 $x$ 极限，再移走小素数截断，最后移走平滑。八层漏点必要下界大于 $.160694745$。两者独审分别为[固定参数](community-hour/review-4.md)和[分段平方](community-hour/review-8.md)。只能在各自的量上使用，有限工具 4.2.1、8.1.1 不覆盖极限。

**7.1.5　固定偶数有限高零点转移，路线 1。** 本轮把 Ostmann 具体窗和显式公式移植到奇特征矩，并追加全阶导数估计。输入为每个本原奇特征的带重数全零点公式、零点计数和本原化校正。用第 3.1 节的有限高度平方矩替代无限零点和，误差 $O(N^{-1/2}\log^2 N)$。只使用源码八阶衰减时截高 $N^{1/7}$ 也够。转移用到 $N^{-1/2}$ 的归一和 $2/\varphi(N)$ 的奇投影，不能删去零纵坐标或直接比较两种窗的谱矩。[本机推导 §1](scout/internal-proof-spectral.md) · [纸面独审 §1](scout/review-internal-proof-spectral.md)。未证明正缺口，未做本机 Lean 移植。

**7.1.6　真素数子集压力测试，路线 5 → 2、4、6、8。** 本轮归并并核对的反例工具。输入是一份只看固定剩余类、加权整除改变量和若干稳定矩的拟议证明。先固定 $Q$，再使用同一乘子和同一串 $N_j$，不能给不同检验各选一串。若每一步允许第 3.5 节的改权，结论却声称所有大目标均有支撑表示，就已定位缺失条件。该判定取代对相同统计量继续细分。它不涵盖要求全素数单位权的步骤，也没有给出实际哥猜反例。U3 和加强消去按明列前提传递。[构造 §5.1–5.8](community-hour/5.zh.md) · [独审](community-hour/review-5.md)。没有整条 Lean。

### 7.2　社区可接的有限工具

以下输入与输出据公开回读的中文题面列出。难度以实际送审题面为准，精确括号、量词和类型见链接中的 statement 字段。每项均经本机题面编译，均经过纸面复核或注明的同义转移。平台的 proved 条目没有在本机复放整份证明。

#### 7.2.1　在短斜率里先投影再取均方（6.1.1）

**输入与输出。** 在模素数 p 的域中，给每个标签 q 一张任意的二元实值表。两条仿射图的斜率分别在非空集合 U、V 中均匀抽取，截距在全域均匀抽取，四个量独立，所有标签共用。证明在各图值处查表后求和，均值等于各表全域均值之和。把每张表按第一坐标取均值，证明总方差不超过表内剩余均方和乘 p/|U|，再加这些均值沿第二坐标的方差和乘 p/|V|。

**用途与边界。** 本轮有限化。第 6 线改用条件均值把表分成两部分，各自在一个方向上做完全化，只付一次相应的斜率长度代价。不同标签在域中必须可区分，两对抽样变量独立。模 3 相关斜率见第 4 节。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-affine-two-table-conditional-variance) · 本地回读 · 纸审 · [原推导 6.1.1](community-hour/6.zh.md)

#### 7.2.2　从单块尾界得到全局缺额上界（6.1.2）

**输入与输出。** 各块独立按各自的有限概率表抽取非负值，记均值和方差为 aᵢ、vᵢ。证明任一块在概率为 p 的事件上，中心化值乘事件指示的期望平方不超过 p(1−p)vᵢ。给定正阈值 tᵢ 和总缺额 D，证明总值低于均值之和至少 D 的概率，不超过对满足 ∑tᵢ 加上集合内 ∑max(0,aᵢ−tᵢ) 至少为 D 的所有块集，累加集合内 vᵢ/(vᵢ+tᵢ²) 的乘积。

**用途与边界。** 本轮有限化。第 6 线把全局不足变成一批同时不足的块，替代对总和只用一次切比雪夫。非负性限制单块最多能亏多少。独立性只用于各块同时越阈的乘积，不能用于同块各标签。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-independent-block-deficit-and-selection) · 本地回读 · 纸审 · [原推导 6.1.2](community-hour/6.zh.md)

#### 7.2.3　先把四个同余条件合成一条（3.3.1）

**输入与输出。** 双斜率与附加行因子的同余合并。设正整数给出 q=aDj，c=bns，整数满足 A=N(b−a)，n−y=qf，sl 模 b 为一，令 z=y−nsl。要求 i 与 s、b 与 qis、j 与 Dis、n 与 y、n 与 qi、y 与 qs、f 与 b 分别互素。证明能取 ziU 模 c 等于 Af、cDiV 模 j 等于 N。任取此解，A+qiU+aDicV 除以 bn 得整数，其模 qis 的类恰好满足nx≡yx≡N 模 aj、bnx≡A 模 aDi、byx≡A 模 aDs。

**用途与边界。** 本轮修正。第 3 线第一轮 Poisson 的剩余类，取代错误的直接约分。允许 b² 整除 n，不能删掉平移或行因子 j。旧式有 N=46 见证。

[公开题面，proved](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-two-slope-shifted-residue-lift) · 本地回读 · 纸审 · [原推导 3.3.1](community-hour/3.zh.md)

#### 7.2.4　把带平移的单位类转回完整字符和（3.3.2）

**输入与输出。** 平移单位类的带权傅里叶变换。取正整数 J、b、n、s，令 c=bns，要求 J 与 c 互素且 b 与 s 互素。给定 s 模 b 的任意逆元 l，把 y−nsl 的模 c 最小非负剩余代入任意复权。在模 Jc 中选 y 与 n 模 J 同余且平移后与 c 互素的类，求频率 k 的正号指数和。证明结果等于模 Jb 的 s 逆元相位乘以模 c 的单位类指数和，后者权值取在 Jv 模 c 处。

**用途与边界。** 本轮修正。第 3 线第二轮换元，把任意复权原样带回单位类。正相位保留模 Jb 的因子。若把它当成常数合并所有 b，之前的较宽范围会失效。

[公开题面，proved](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-shifted-unit-fiber-character-transport) · 本地回读 · 纸审 · [原推导 3.3.2](community-hour/3.zh.md)

#### 7.2.5　把四标记所需模数装进三个槽（2.4.1）

**输入与输出。** 设 0<δ≤0.001，δ≤p≤0.334，1/2<T≤153/256，D=T−4δ，V=2T−1，U=(57/32−2T)/3。非增非负表每项的前和加两倍本项不超过 D。若可先抽出总重 j∈[V,U] 的一组，使余表同样满足界 D−j，或至少三项且前三项分别不超过 V、(D−V)/2、U−V，证明可分三组，总重 i,j,k 满足 i+j+k≤D，i+δ≤p，2p+j+2k+6δ≤1，p+i+5j+2k+7δ≤57/32，2p+i+4j+3k+10δ≤2。

**用途与边界。** 本轮改造。第 2 线替代按因子个数逐类试装，连续分组换成可检查的不等式。第三容量不足时须撤回预选，组合条件本身不给解析分布。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-four-mark-packing-with-middle-overflow) · 本地回读 · 纸审 · [原推导 2.4.1](community-hour/2.zh.md)

#### 7.2.6　基数不互素时控制行列式的二次重数（2.5.3）

**输入与输出。** 正整数 F,H,S 满足 H≤S，令 M=4FS²，1≤d≤M。若 1 至 M 各整数的正因子数都不超过 D，令 C(z,w) 计数满足 S<s,t≤2S、0<|f|≤F、0<|h|,|j|≤H、st=z 且 f(ht−js)=dw 的整数五元组。证明在 1≤z,w≤M 上，d 倍的 C(z,w) 平方和至多为 384D⁵F(HS)² 乘以从 1 到 2S 的倒数和。允许 s,t 有共同因子。

**用途与边界。** 本轮有限化。第 2 线在范数收缩前控制倍数子序列，保留相同乘积的多种分解。这里只计指定正 z,w 和非零带符号的 f,h,j。不能用于零行列式或假定不同因子互素。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-dilated-determinant-fibre-energy) · 本地回读 · 纸审 · [原推导 2.5.3](community-hour/2.zh.md)

#### 7.2.7　有重叠标签时扣除已解释的方差（7.1.3）

**输入与输出。** 在有限概率空间上取实函数 r、y 和任意有限组实函数 fⱼ，记均值为 E，m=E r，zⱼ=fⱼ−E fⱼ，bⱼ=E((r−m)zⱼ)，dⱼ 为 E(zⱼzₕ) 的绝对值对 h 的和。若 R、ε 非负，E(r²)≤R² 且 E((r+y−C)²)≤ε²，证明 E(ry)+∑bⱼ²/dⱼ≤m(C−m)+Rε。分母为零的项按零计。允许不同函数的支撑重叠。

**用途与边界。** 本轮有限化。第 7 线用协方差行绝对和支付多项检验之间的重叠，替代把各次收益直接相加。零分母记零。全部标签复制一次并不使收益加倍，缺的是独立算术下界。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-mixed-rows-overlapping-covariance-debit) · 本地回读 · 纸审 · [原推导 7.1.3](community-hour/7.zh.md)

#### 7.2.8　把正乘积从一个阻尼参数转到另两个（4.2.1）

**输入与输出。** 给每个有限行指定非负系数和一组带标签的非负实数，行内各数之和至多为一。在参数 z 下，把行内每个数 v 换成 1−exp(−zv) 并取乘积，再按行系数求和，记为 M(z)。空乘积取一。证明对任意 0<t≤s 和自然数 k，有 0≤M(t)≤M(s)，且 M(s)≤(s/t)^k M(t)+exp(s/2)M(2s)/2^(k+1)。

**用途与边界。** 本轮有限化。第 4 线先按行长度切分，再移交长行尾部。只对非负行用，不能直接扩大有号差。实际应用先固定参数后做尺度极限。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-jordan-weights-across-three-parameters) · 本地回读 · 纸审 · [原推导 4.2.1](community-hour/4.zh.md)

#### 7.2.9　用四分位坐标控制相交数对费用（4.5.3）

**输入与输出。** 设 0<b≤y≤1/2。给定 n 个带标签的实数，均在闭区间 [b,y] 内，总和至多为一。记 E 为和落在 ((1−b)/2,y] 中的无序二元标签集个数，H 为数值至多 1/4 的标签数。证明 3E≤3n+2H，且当 n≥5 时 E≤n−1。进一步证明第一个界取等当且仅当 n=0，或 n=4、H=3、E=6 同时成立。允许不同标签取相同数值。

**用途与边界。** 本轮有限化。第 4 线给正卷积逐点收费，代替对所有二元标签做粗计数。四标签极值要单独处理，两个标签的数值相同仍按标签区分。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-subhalf-pairs-and-quarter-coordinate-cost) · 本地回读 · 纸审 · [原推导 4.5.3](community-hour/4.zh.md)

#### 7.2.10　标记后改变平方半径仍保持符号（8.1.1）

**输入与输出。** 设正数 vᵢ 共 k 个，总和在 (2b,1]，0<a<b，b>1/3，0<t≤a，a+2t≤e。各项有半径 0<uᵢ≤a，vᵢ<b 时 vᵢ+2uᵢ≤e。记 V(A) 为子集和，H(s) 为各子集的 (1−V(A)/s) 正部立方按子集大小交错相加。将 H(t)² 乘以（小于 a 的项数减一），再加上 a≤vᵢ<b 的各 H(uᵢ)²。证明总值在单项时为负一，二项时仅在两项均至少 b 时为负一、其余为零，三项以上非负。每个后加平方中两非零项的并集和加 vᵢ 至多 e。

**用途与边界。** 本轮分段改造。第 8 线在每个因子段选择半径，同时控制交叉项所用模数的指数。有限式按标签。到整数时按平方自由数应用。标签重复、素数幂与平滑过渡另计。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-adaptive-divisor-square-marker-sign) · 本地回读 · 纸审 · [原推导 8.1.1](community-hour/8.zh.md) · 原题同义转移

#### 7.2.11　从平均分值选同一批目标（5.1.2）

**输入与输出。** 在有限有序点集上，分值 z 不超过 U，权 w 和代价 e 非负，h 小于 U，Z 为正。每行误差的任意区间和绝对值至多 R，乘上界为 A、B 的非负不减与不增因子，并限于一个区间。从各点的 w(z−h) 扣除这些行贡献得 g。记 H 为权的平方和，T 为分值大于 h、权至多 Z 且代价小于一的点集。证明总误差满足 ∑g−∑ABR ≤ (U−h)(H/Z+√(H∑e)+√(H|T|))。

**用途与边界。** 本轮有限化。第 5 线同时支付禁区、过重端点和区间误差，避免先后选出的子列互不相交。乘子单调方向不能丢，见第 4 节三项反例。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-opposite-monotone-window-score-selection) · 本地回读 · 纸审 · [原推导 5.1.2](community-hour/5.zh.md)

#### 7.2.12　改权作用在多行时按标签度数收费（5.3.2）

**输入与输出。** 有限表格的每一行有若干带非负质量的有序三元组，标签允许重复。所有行共用一套取值在零到二之间的标签乘子，例外集外的乘子与一相差至多 δ，零至一的 δ 均可。记 R 为原行和，T 为按三处乘子之积改权后的行和。每个标签的度数 D 等于各行含该标签的质量乘原行和后求和，同一三元组内只计一次。令 C=((1+δ)³−1)²，证明行差平方和不超过 C 倍原行平方和加上 (49−C) 倍例外集度数和。

**用途与边界。** 本轮有限化。第 5 线控制共用同一素数乘子对三元组二次量的影响。同一三元组中的重复标签只计一次度数。界控制变化量，不能从中推出原始素数的消去。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-sparse-triple-weight-row-stability) · 本地回读 · 纸审 · [原推导 5.3.2](community-hour/5.zh.md)

#### 7.2.13　用正步长样本提取二次项（1.2.2.1）

**输入与输出。** 设实偶多项式没有常数项，次数至多为二倍的正整数 n。以正步长 h 取从 h 到 nh 的 n 个样本，每个样本的绝对误差至多为 δ。证明在第 j 个样本上乘以首项为正的交替符号和二倍阶乘比 (n!)²/((n−j)!(n+j)!)，再除以 (jh)²，所得加权和与二次项系数之差至多为 4δ/h²。权的绝对值之和至多为 4/h²。

**用途与边界。** 本轮改造平方节点插值，代替直接求导。第 1 线的样本数是 ⌈C_B log N⌉。输入是没有常数项的偶多项式。移位积分仍需 Taylor 尾控和有号下界。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-opposite-shift-quadratic-sample-error) · 本地回读 · 纸审 · [原推导 1.2.2.1](community-hour/1.zh.md)

#### 7.2.14　给等差级数上的除数平方扣除主项（1.3.3.1）

**输入与输出。** 取起点 M 为非负整数、公差 D 为正整数的 H 项等差级数。给定不超过 R 且均与 D 互素的有限正整数集 S，允许任意实权。对每项求其在 S 中的除数权和。证明这些和的平方总和与下列主项之差的绝对值不超过全部权的绝对值之和的平方。对一至 R 的每个 g，将 S 中各个 g 的倍数的权除以该倍数后相加，平方后乘以 g 的欧拉函数，最后求和并乘以 H。

**用途与边界。** 本轮有限化。第 1 线先合并最小公倍数，再按公约数改写为欧拉函数加权的平方。除数必须与公差互素。此项给舍入控制，不能把一次漏点上推到很多漏点。

[公开题面，open](https://www.goldbach.tech/api/v1/tasks/L-goldbach-fixed-even-progression-divisor-square-totient-error) · 本地回读 · 纸审 · [原推导 1.3.3.1](community-hour/1.zh.md)

### 7.3　前批已可复用的部分

以下是既有工作，未计入本轮新增的有限题。[输入、原题与去向](resume2232/community-map.zh.md)和回读均保留。第 76 项以 18:15 的后者为准。

- **乘积与卷积。** 35 将完全乘法权的 Möbius 除数和变成不同素因子的乘积，使用时须给零点的值和单位元。56 依赖相应提取条件，供按因子分摊。两者都不能替代反射素数相关估计。
- **行与筛权。** 38 给全周期，39 移到区间，41 支付模数重数，42 用行方差给异项配对下限。下限不能作为上限使用。66 可优化给定的向下封闭族，73 把同一前提下各阈值估计传给带权和。两者都不产生原本没有的逐目标素数估计。
- **频率与同余。** 76 给整数剩余类上的完整双中心变换，77–80 处理指定移动相位的有限步骤。原归一化和项数见逐题表。第 3.3 节的移位单位类与混合尖点条件仍需逐条接上。

**与研究目标分开。** 8.4.1只是一条待证的公开目标。其假设和定量用途已在第 3.8 节列明，没有把这个半素数上界作为已取得的工具。
