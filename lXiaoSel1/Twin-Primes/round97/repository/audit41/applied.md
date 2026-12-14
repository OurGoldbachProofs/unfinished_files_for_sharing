# 41 题用在哪：同一 T₁ 大标行的真代入和几条严格边界

**定位。** 这次先按批 29 的 79 个正式编号核对，不把未发的本地命题添作通过题。41 个 proved 的锁定文件、声明、证明入口和原文调用见 [41.tsv](41.tsv)；[中文简表](41.zh.md)。本页为对已知数学内容的纸面应用，**未重新运行 Lean 或新编形式证明**。下述真素估计还使用原项目的一维筛与经典 BV，不是把分布结论归给有限引理。下文一律对 liminf/limsup 作包围，不宣称恰等、极限存在或给出有效起算 X。

## 1. M6 真代：正确剥单标，含重素

来源：[QuotientLabelOverlapTruncations.lean:201–229](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/QuotientLabelOverlapTruncations.lean#L201-L229)，同一版本的 144、167、184–186、217、229 行将补集指标化为交替和、识别存活标签、再逐 A 求和。注意条件是**两组积相乘**整除，不是取最小公倍数。取一粒 p 第一次被选中；若又在排除组使用 p，应检查 p²。若 n=p，误写 lcm 会令 1−1=0，抹掉应当存活的唯一素标。原项目的配套数学是 [第三批低标稿](../../../community/batch03/M6-exact-low-factors.md)。

沿 [R97e](../../lead/pure.md) 第二行、[R97r-E](../pressure.md) 连续大样本，固定 \(h=-2\)（或固定 \(+2\) 另算）。\([f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\)，\(H=\mathfrak S_2X/(\log X)^2\)。令
\[
 c=.01,\quad x=\log_X P^-(n),\quad v_r=\log_X r,\quad
 I=(.182,.206],\quad J=(.01,.011],\quad
 A=\log(11/10),\quad j=\#\{r\mid n:r\text{ 素},v_r\in J\}.
\]
大标使用全体 p，不是最小素。写
\[
 W_I(n)=\sum_{p\mid n,\,v_p\in I}4\log_n p(1-\log_n p),\quad
 L_i=[1_{x>c}W_I\binom ji],\quad N_k=[1_{x>c,j=k}W_I].
\]
求和字母 p,r 均为素数。\(N_0,N_1\) 正是旧稿 \(N_0(1_I),N_1(1_I)\)。因 \(x>c\)，各权、j 和固定阶组合数均一致有界，\(r>X^c\) 的平方整除实际总费用 \(O((X^{1-c}+\sqrt X)/H)=o(1)\)。**原始有限 M6 保留素平方禁项；下式删去它只在上述归一化误差内允许。**

取 M6 的输入整数为 \(n/p\)，两集合 \(P=S=\{r:v_r\in J\}\)，取 \(k=1\)。大标与小标分离，故商里 j 不变。对小标平方自由的行，先选 k 粒再选 u 粒只能不交，恰有
\(\binom{k+u}k\binom j{k+u}\) 项；一般行按上段删去剩余误差。设
\[
 C_{k,s}=\sum_{u=0}^{s}(-1)^u\binom{k+u}k L_{k+u}.
\]
M6 的奇数阶是下界、偶数阶是上界，故
\[
 C_{1,13}+o(1)\le N_1\le C_{1,12}+o(1),\qquad
 C_{0,13}\le N_0\le C_{0,14}.                                      \tag{1}
\]
第二组用普通 Bonferroni，**不是**调用要求 \(k>0\) 的 M6。第一组的低阶版是 \(L_1-2L_2\le N_1\le L_1-2L_2+3L_3\)（按命中数展开也可得严格有限式）。

### 真标记分布来自哪里

置 \(s_i=29-\lceil 1.1i\rceil\)，\(0\le i\le14\)。令
\(W=(4/c)\int_I(1-v)\,dv=7.7376\)。逐 i 有
\[
 \limsup_X\left|L_i-W e^{-\gamma}A^i/i!\right|
       \le W\,\frac{2}{s_i!}\frac{A^i}{i!}.                        \tag{2}
\]
证明：固定一个 p 和升序 i 枚不同 r，令 \(n=p r_1\cdots r_i m\)。筛 m 的奇素 \(\ell\le X^c\)，2 由 \(n+h\) 为素自动保证。每个奇平方自由筛模 e 的余类是固定的 \(h\bmod p r_1\cdots r_i e\)，互素；模型按 \(1/(\ell-1)\) 而非 \(1/\ell\)。一维筛水平取 \(X^{cs_i}\)（可先略减再取极限），
\[
 .206+.011i+.01s_i\le .496<1/2,\qquad s_i\ge13 .
\]
由 p、r、e 三个素因子区间不交，模数反拆**唯一**；每个 i 的上下筛系数有界。因此在 \(X+h,2X+h\) 应用经典素数 BV 可对全部模数取绝对值总和，任意固定对数节约；不用对 p 或 r 作点态进程估计。\(4\log_n p(1-\log_n p)\) 在估价时换成 \(4v_p(1-v_p)+O(1/\log X)\)，一致总误差是 o(1)：先按无权上筛，p 与每个 r 的调和和都 O(1)。

沿 [R97e §2 的同一归一](../../lead/pure.md)，奇筛乘积是 \((1+o(1))\mathfrak S_2 e^{-\gamma}/(c\log X)\)，线性上下筛对中心 \(e^{-\gamma}\) 的单边宽均至多 \(2\rho(s_i-1)/s_i\le 2/s_i!\)，末步用 \(\rho(j)\le1/j!\)。由 \(\sum_{v_r\in J}1/(r-1)=A+o(1)\) 及重复项 \(o(1)\)，升序 r 的和趋于 \(A^i/i!\)；p 的调和和乘 D 给出 \(cW\)。这证明 (2)。同样允许按大标 p 挑选子集作总误差估计，但 (2) 的中心常数 W 针对完整 I，**未推出任一单个 p 行的精确渐近**。

## 2. 直接读 T₁ 中已经包含的负项

把 (2) 按各系数符号代入 (1)。[tests41.py](tests41.py) 以有理数夹算，得到
\[
\begin{array}{l|r|r}
 &\text{下界}&\text{上界}\\\hline
 L_0&4.3443489000471306&4.3443489000471307\\
 N_0&3.9494080909519369&3.9494080909519370\\
 N_1\quad(\text{仅 M6 阶 1,2})&.3745964774&.3764771474\\
 N_1\quad(\text{用到 }L_{14})&.3764187952692845&.3764187952692846
\end{array}
\]
在 I 有 \(b_1=-2,\ \nu_p=j,\ A_p=A+o(1)\) 一致。若 \(j\ge1,\ p\in I\) 则 \(p r\le X^{.217}<n\)，故自动 \(\Omega(n)\ge3\)，没有半素扣款。令 \(M_1^I\) 表示 R97e 的 M₁ 只收 I 内的 p，则
\[
\begin{split}
 [1_{x>c,j=1}M_1^I]&=2(1/A-1)N_1+o(1)
       \in (7.1459785913653049,\,7.1459785913653050),\\
 [1_{x>c,j\ge1}M_1^I]&=2(L_1/A-L_0+N_0)+o(1)
       \in (7.8988161819038739,\,7.8988161819038740),\\
 [1_{x>c,j\ge2}M_1^I]&\in (.7528375905385690,\, .7528375905385691).
\end{split}
\]
区间均为下极限/上极限的严格外包。进入 \(T_1=u_1F-M_1\) 时这三行**取负号**，第二行等于另两行之和。并非说这类 n 的整个 T₁ 为负，行上还有 I 外诸标和 F。若 \(j=0\)，\(p\in I\) 时可能只有两素，不能抄同一结论。

**为什么旧账不动。** R97r-E §2 旧证从商的整体粗筛直接控 \(N_0,N_1\)，并没有调用 M6 的有限交替和；§3 (4) 的 \(N_0(B)-A(B)\) 已含第二行的负项，(5) 的 \(N_1(B)\) 已含第一行。这里给出独立的真标交叉认证，**不**从 59.82002 再减 7.8988；不改变 .43154772 的门，也不认定该门已过。

## 3. BI 和 IA：最优的含义要分开

* **BI** 的 [757–797 行](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/WhenBlockBonferroniMinimizesEveryMajorantCost.lean#L757-L797) 依靠 728、732 的删项成本和 787–797 的对偶价格。取一个块 J，模型参数 \(p_r=1/(r-1)\)。取偶数预算 \(2\le d\le\#J\)。任一 \(\#J-d+1\) 子集上参数和至多 \(A+o(1)<1\)，所以在所有次数 ≤d、逐子集盖过无标指示的多项式中，偶 Bonferroni 是**独立模型**下唯一最低期望者。式 (1) 的无标上界正是其 d=14 情形；它的真实上界只靠逐点覆盖和 (2)，**不是**假设真素标签彼此独立。若改变费用、放宽逐点、提高阶数或用不同联合信息，BI 没说仍最优。
* **IA** 的 [3–32、700–701 行](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/IntegerDeviationPriceFromAVarianceCap.lean#L3-L32) 适用于真实非负整数律，无需独立。这里按 \(L_0\) 归一化 \(1_{x>c}W_I\) 和真素权，得 j 的概率律。由 (2) 有 \(0<\mu=L_1/L_0<1/4\)，\(2L_2/L_0<4\mu^2\)，故 \(\lfloor1+4\mu\rfloor=1\)。IA 给
\[
 \Pr(j>0)\ge\mu-2\mu^2>.0771421190556593,\qquad
 \tfrac12\mathbb E|j-\mu|\le\mu(1-\mu+2\mu^2).
\]
这里 j 计数本来有界，故可积性自动成立。**在本题 IA 并不胜出**：直接保留二阶实际价格，\( \Pr(j>0)\ge(L_1-L_2)/L_0>.0907681646171584\)；(1) 的高阶无标夹逼更给出 \(>.0909090909090909\)。IA 锐的是只知二阶上界 \(4\mu^2\) 时的回答，不是已知真实二阶时的回答。均为下极限且以大标权归一，不是所有 n 的裸命中率。

## 4. 两个通向批 33 的入口，以及第六批 MX 的数值校准

**NS 负支装箱**（[3–15 行](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/EvenPrefixUniversalThreeSlotCriterion.lean#L3-L15)，[原补证](../../../community/batch04/negative-cutoff.md)）：拟在 [B33](../../../community/batch33/center.md) 的 T 行切换到负支筛，若有降序正表 \(v_i<a\le.2\) 且每个偶前缀和加两倍末标≤.6，三槽不等式是
\[
 w_0\le r,\quad 2r+w_1+2w_2\le1,\quad 2r+5w_1+2w_2\le2.
\]
当 \(a=.2\) 时不可普遍覆盖的轴恰是 \((.10,.15)\cup(.25,.30)\)。若以 \(m=n+2\) 的最小素指数 r 为轴，在 [B34 近四分之一四素层](../../../community/batch34/quarter.md) 有 \(1/6\le c<r<1/4\)，轴位通过；例如 \(r=7/32\)。但 \(r=.12\) 为六素可能的最小指数，如 \((.12,.14,.16,.17,.19,.22)\)，轴位不通过普遍准则。这说的是**有坏筛表**，不是上述六素自身就是那张表。若 \(a\le2/15\) 则两个开区间皆空。这里没有核出正支奇前缀可套 NS，也没有给新的乘积模分布或重新扣 B34 的价。

**HA 的一段实用范围**（[299–342 行](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/OddAffineAsymmetricSquareTail.lean#L299-L342)）：在 B33 的 \(A_2\) 取 \(n=pq,\ n+2=rs\)，p,r 为较小奇素；\(p=r\) 不可能。令 \(B=p,Q=r\)，对角 \(a=q,b=s\) 正满足 \(Qb=Ba+2\)。**先不要求 q,s 素**，在奇解上取任意模≤1 的权。固定 \(p,r\) 是一条等差链，长度 \(N\ll1+X/(pr)\)，两坐标分别 \(\ll X/p,X/r\)。用 \(s_R(a)=\sum_{d\le R,\ d^2\mid a}\mu(d)\) 与 \(s_{R^2}(b)\) 替换
\(\mu(a)\mu(b)\) 为 \(\lambda(a)\lambda(b)s_R(a)s_{R^2}(b)\)，单链误差至多 \(2N/R+\sqrt{a_{\max}}+R\sqrt{b_{\max}}\)。故 \(p\le X^u,r\le X^v\) 的全链总误差
\[
 \ll (X\log^2X+X^{u+v})/R + X^{1/2+u/2+v}+R X^{1/2+u+v/2}.
\]
取 \(u=v=2/7,\ R=\lfloor X^{1/28}\rfloor\) 得 \(O(X^{27/28}\log^2X)=o(H)\)。原 \(A_2\) 若**已经要求 q,s 为素**则两边的平方截断都是 1，本来就没有误差。HA 真正可作的是打开素性后在小双轴去平方尾，不是估算余下的 λ 相关，更不能由此推出 \(A_2\) 的正下界。

**MX 有限核对**：[1918–1939 行](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/SharedMultiplierSharpResidueCorrelation.lean#L1918-L1939)。模 5 的七个允许对是 \((1,1),(1,2),(2,1),(2,2),(4,1),(4,3),(4,4)\)。令 \(f=1_{h=4}\)，\(g=\mathbb E[f\mid b]\) 在 b=1,2,3,4 上依次为 \(1/3,0,1,1\)；\(\operatorname{Var} f=12/49\)，\(\operatorname{Var}g=⅓(22/49)\)，协方差等于后者，平方相关恰 \(11/18\)。分离函数与均匀允许对都是必要的样本说明，不能将 \(11/18\) 乘在任给真余项上。

## 5. 复核范围

1. audit.py `audit.py` 只读批 29 的冻结表、调用表、证据 gzip 和本目录的 官网 compact 快照 `observed-compact.json`；逐一重新算 SHA256 和 Git blob、核声明名和操作行，按完整 ID 和 statement SHA 对照 79 项。原快照 38 项标 open，本次 compact 仅证未列 proved；不能据此重建 refuted/closed 等子状态。PA 码跨批复用，实际用完整编号。DY 的样本恢复 α∈(0,2)、ν∈(0,1]，不覆盖有号 T；原 79 无 TY 编号。未做 Lean 内核复验、未发题。
2. [tests41.py](tests41.py) 在本目录以 **py -3 -B tests41.py** 重放。对数用正项 atanh 及几何尾，γ 取 \(H_{128}-7\log 2-1/(2·128)\) 后加 Euler–Maclaurin 修正至 \(128^{-8}\) 和 \(128^{-10}\) 两个交错截断；指数用交错截断 25、26，向外转有理小数。另枚举 5 个小素的 0、1、2 次幂与 6 个截断共 1458 次，以及 MX 模 5 的等号例。它核数字和有限代数，不核无限的分布定理。
3. [41.tsv](41.tsv) 的一行对应一个正式已通过题；本页 I 带数字只来自同一套 (2)，并非 M6、BI、IA 三份收益相加。MX、LC2、MT、BV2、DY、PFQ 六条由旧 open 转为新 proved 的接口边界，逐条见表。
