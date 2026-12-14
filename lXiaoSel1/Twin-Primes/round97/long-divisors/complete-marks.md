# LD54 · 超半级包与完整小素身份：在指定命中数的稀层内仍按该层质量收费

这是 [LD53](packet-wall.md) 的推论及扩展。第一个要点是**同一个** \(P-2R,P+D\) 不依赖过半参数，故可按非负误差包的实际模数逐阶付不同费率，而非先付最坏档。第二个要点是放大记录后，不能用整表概率的小尾代替每个稀层的小尾。下文的误差相对指定层的基准质量；即使该质量趋于 0，仍可直接用。沿用 LD53 的解析输入、归一 \(\langle W,f\rangle=(L/X)\sum_{X<n\le2X,\ n\ {\rm odd}}W(n)f(n+h)\) 及 \(h=2,-2\) 各自的命题，绝不把两个输出差额拆成独立的素数等式。

## 1. 命题

取任意充分小的固定 \(c>0\)。允许任意有限行集（随 X 变），每行
\[
 W_t(n)=\sum_{d\mid n}w_{t,d}\ge0\quad(n\ {\rm odd},\ X<n\le2X),\qquad
 d\ {\rm odd},\ d\le X^{1/2+c},\qquad
 \sum_t|w_{t,d}|\ll \tau(d)^{B_0}.
\]
t 只是行名。每行任选 \(\mathcal P_t\subset\{3\le p\le X^c:p\ {\rm prime}\}\)，其中的素数不除**该行**任何非零系数的 d。令
\[
 S_t(n)=\{p\in\mathcal P_t:p\mid n\},\quad
 M_t=\sum_d w_{t,d}/\phi(d),\qquad
 g_p=1/(p-1),\quad r_p=g_p/(1-g_p)=1/(p-2).
\]
\(\pi_t\) 为相同有限素表各位以 \(g_p\) 独立命中的概率律。设 \(\lambda_t=\sum_{p\in\mathcal P_t}r_p\)。各行可用两种设置之一：

* 不限计数，\(\mathcal I_t\) 取全部记录；
* 或在 \(\lambda_t\ge\lambda_A\) 下任选一整数 \(0\le j_t\le A\lambda_t\)，令 \(\mathcal I_t=\{S:|S|=j_t\}\)。A 任意固定正数，\(\lambda_A\) 只需充分大；\(j_t=0\) 不要求此下限。

对
\((f,F)=(P-2R,C),(P+D,U)\)，以 LD53 的原定义为准。写
\(q_t=\pi_t(\mathcal I_t)\)。对每个固定 B 都有
\[
 \boxed{\quad
 \sum_t\sum_{S\in\mathcal I_t}
 \big|\langle W_t 1_{S_t(n)=S},f\rangle-FM_t\pi_t(S)\big|
 \ \ll_A\ c\sum_t |M_t| q_t+ O_{A,B,B_0,c}(L^{-B}).
 \quad}                                                          \tag{1}
\]
余项常数亦允许依赖系数界常数。可在看到真实表后选 \(j_t\)、事件或权。本式的第一常数不依赖 c 或行，不对每个 t 断言无误差例外。\(q_t\) 可能小至对数的负幂；由下节递推 \(q_t\gg_A e^{-O_A(\lambda_t)}\gg_A L^{-O_A(1)}\)。\(|M_t|\) 亦可用 LD53 (2) 的非负质量替换：对 (3) 取逐 t 符号后合成，绝对误差和省幂。此后所有真实误差统一利用逐 d 系数约束一次合并。

**上游的参数。** 此处用 LD53 对 \(0<\Delta\le\delta/100\) 的版本，而不是只用 \(\delta^2\)。当 \(\delta\le.001\) 足够小时，理由逐项是：P §2.1 的自由轴损 \(9\Delta<\delta\)，Fouvry 短轴 \(\nu\in[4\Delta-o(1),.165+o(1)]\) 仍有 \(\Delta/3\) 余，P §2.2 与 Q §2 的 \(s+t'>.5+2\delta\) 仍盖过 \(.5+\Delta+\delta/100\)，上端 \(s+t'\le.61,\ 4s+t'\le1.27\) 与 \(137/224,41/32\) 的固定差均足付 \(10\delta/100+\Delta\)，另一支的 \(.57<4/7\) 同样有余。LD53 (5) 仍有 \(.5+\Delta<.515\)。此外用 \(\psi\) 在此区间的原始绝对分布；对任一同类非负包 V，
\[
             \langle V,|f|\rangle\ll\langle V,\psi\rangle
                       \ll |M(V)|+O_B(L^{-B}).                     \tag{2}
\]
这里 \(\psi=1_{P^-(m)>X^{.165}}\)，m 为输出。LD53 及 (2) 中所用的 \(\delta\) 将只取依赖 c 的**固定有限表**，不随 X。

## 2. 两个独立的初等工具

暂略行号。令 \(e_j\) 是 \(r_p\) 的 j 次基本对称和。因为 j 个不同奇素的 r 和至多 \(O(1+\log(j+1))\)，在上述 \(\lambda\ge\lambda_A,\ 1\le l\le j\le A\lambda\) 下
\[
   e_{l-1}\lambda/2\le l e_l,\qquad
   e_{j-v}/e_j\le C_A^v\quad(0\le v\le j),\qquad C_A=\max(1,2A).
\]
这只是从 \(l-1\) 个已选标再插一个未选标。由
\(\pi(|S|=j)=e_j\prod(1-g_p)\) 得前述下界；j=0 只用空乘积。对 \(z>0\) 令 \(S_{\le z}\) 限制到 \(p\le X^z\)，令 \(\pi_z\) 为该边缘，\(Q(S)=\sum_{p\in S}\log_Xp\)。两条有用推论如下：
\[
\begin{split}
 {\bf E}_\pi[1_{\mathcal I}\,Q(S)]&\ll_A c\,q,\\
 {\bf E}_{\pi_z}[1_{|S_{\le z}|=j-v}\,e^{s Q(S_{\le z})/z}]
 &\le q\exp\{O_A(1+\log(c/z)+v+e^s)\}\quad
                 (0< z\le c,\ s\ge0,\ 0\le v\le j).              \tag{3}
\end{split}
\]
首式按每 p 单独插入，\(\sum r_p\log_Xp\ll c\)。第二式先提空乘积，遗漏的高素因子比至多 \(\exp(O(1+\log(c/z)))\)（Mertens，\(X^z<3\) 也成立）。把低位的 \(e^{s\log_Xp/z}\) 写成 1 加非负增量，展开后任指定 i 位增量，余未加权对称和至多 \(e_{j-v-i}\le C_A^{v+i}e_j\)。增量总积最多
\(\exp(C_A\sum_{p\le X^z} r_p(e^{s\log_Xp/z}-1))\le\exp(O_A(e^s))\)，由凸性与 \(\sum r_p\log_X p\ll z\)。不限层时删去第二式左边计数限制、右边取 \(q=1,v=0\)，直接独立相乘。

对任一子素表 \(\mathcal P'\) 中 \(p\le X^z\) 的**全不中**事件 D，用如下固定多项式包围。在带 \(2^{-i-1}z<\log_Xp\le2^{-i}z,\ i\ge0\)，对命中数 \(N_i\) 取
\[
 U_i=\sum_{h=0}^{2(m+i)}(-1)^h\binom{N_i}h,\quad
 E_i=\binom{N_i}{2(m+i)+1},\quad
 A_m=\prod_i U_i,\qquad B_m=\sum_i E_i\prod_{j\ne i}U_j,\qquad m\ge1.
\]
空带可略。偶上、奇下及逐带替换给 \(0\le A_m-1_D\le B_m\)。展开为方自由除数和时每个系数绝对值至多 1（在 \(B_m\) 中只可能有一个超额带），模数不超过 \(X^{(4m+6)z}\)。每带命中期望有绝对上界，空概率有绝对下界（Mertens 或素数调和和上界）。由第一个漏阶乘矩和乘积得
\[
     {\bf E}B_m\le b_m\Pr(D),\quad {\bf E}A_m\le(1+b_m)\Pr(D),
                 \qquad b_m\le (C_0/m)^{2m}                        \tag{4}
\]
对某绝对 \(C_0\) 成立。具体以 \(b'_i=C_1 C_2^{2(m+i)+1}/(2(m+i)+1)!\) 界每带 \({\bf E}E_i/\Pr(N_i=0)\)；取 \(b_m=(\sum b'_i)\exp(\sum b'_i)\) 即可。

任何只用该行标签的方自由除数多项式 H，在展开后均有**精确**
\(M(W_t H)=M_t{\bf E}_{\pi_t}H\)：逐项是 \(\phi(d r)=\phi(d)\phi(r)\)，并不要求真实 \(S_t(n)\) 独立。

## 3. 先做乘积不重的精确记录

取绝对小常数 \(\xi>0\)（例如 \(10^{-7}\) 或依上游充分小的绝对界再缩），\(0<c<\xi/10,\ J=\lfloor\xi/c\rfloor\)。对完整记录 \(S\in\mathcal I_t,\ Q(S)\le\xi\)，写 \(r=\prod_{p\in S}p\)，对余下全部未选标签取上节 \(z=c\) 的筛。令 \(H_{S,m}=1_{r\mid n}A_m,\ V_{S,m}=1_{r\mid n}B_m\)。于是
\[
   |H_{S,m}-1_{S_t(n)=S}|\le V_{S,m},\qquad
   {\bf E}V_{S,m}\le b_m\pi_t(S).
\]
特别 \(H_{S,m}\ge0\)，\( |H_{S,m}-H_{S,m-1}|\le V_{S,m}+V_{S,m-1}\)。

按 \(i=\lfloor Q(S)/c\rfloor\) 分组。从 \(H_{S,1}\) 起，逐阶加入差直到 \(H_{S,J}\)，对第 m 阶用 LD53 的
\[
          \Delta=(i+4m+8)c,\qquad\delta=100\Delta.
\]
总指数不超 \(.5+\Delta\)，\(\Delta\le6\xi\)。第 1 阶用 \(H_{S,1}\) 本身上包，以后用两个 V 之和。此处**先对所有 t,S 合并**：为求逐 t,S 的绝对误差和，可各选误差符号，再对带这些符号的输入与全正上包应用一次 LD53。对固定最终模数 D，分成原支撑 d、命中积 r、余下各带筛积的方式不超 \(\tau(D)^2\)，给定 r 已定 S；原 d 的逐行绝对系数和有界。合并后的任一包遂仍受固定除数幂控制，主价上界由 §2 的期望逐项相加。此论证对每个 i,m 有效，不会把相同的逐行绝对误差用任意多次。

第 J 阶与精确记录的差，对真实输出用 (2)、模型用 (4)；按 \(V_{S,J}\) 先合后付。综上精确层中 \(Q(S)\le\xi\) 的误差总和至多
\[
 \ll\sum_t |M_t|\!\!\sum_{\substack{S\in\mathcal I_t\\Q(S)\le\xi}}\!\!
 \pi_t(S)\left\{(i+12)c(1+b_1)
   +\sum_{m=2}^J(i+4m+8)c(b_m+b_{m-1})+b_J\right\}
  +O_B(L^{-B}).
\]
花括号 \(O(Q(S)+c)\)，用 (3) 即得目标。给定记录的 S 与其层概率在展开中始终分开。

## 4. 重乘积的首个越界带，不能只估整表尾概率

令 \(z_\ell=c2^{-\ell}\)。若 \(Q(S)>\xi\)，在 \(\ell\ge1\) 处首次有
\[
       Q(S_{\le z_\ell})\le\xi<Q(S_{\le 2z_\ell}) .
\]
写 \(z=z_\ell\)，真整数的高位总命中数不超过 \(2/z\)。故对指定层的行只需保留低位命中数 \(j_t-v,\ 0\le v\le\min(j_t,2/z)\)。不限层时无需作此剖分。**模型自身**重乘积尾另由 (3) 取 \(z=c,v=0,s=\frac12\log(1/c)\) 直接支付，因为模型没有 \(2/z\) 这条整数限制。

真端以正权绝对值估计。逐个低位记录，用 \(1_{r\mid n}A_1\) 上包（这里只排除低位未命中者，\(r\) 为低位记录乘积）。有两种情形：

* 若 \(Q(S_{\le z})>\xi/2\)，直接收此包。由 (4) 与 (3) 取 \(s=\frac12\log(1/z)\) 的 Markov，模型和相对 \(q_t\) 的比至多
\[
 \ll (1+2/z)\exp\left\{-\frac{\xi}{4z}\log(1/z)+O_A(1/z)\right\}.    \tag{5}
\]
* 若 \(Q(S_{\le z})\le\xi/2\)，相邻带 \(z<\log_X p\le2z\) 至少命中 \(d_*=\lceil\xi/(4z)\rceil\) 枚。将低位包乘该带 \(\binom{N}{d_*}\)，模数指数仅增 \(\le\xi/2+2z\)，独立模型多付 \(C^{d_*}/d_*!\)。用 (3) 的 \(s=0\) 档和阶乘即仍得 (5)。

两类正包与 \(W_t\) 同乘后总指数
\(\le .5+c+\xi+10z+\xi/2+2z<.5+10\xi\)，逐 d 绝对合数仍为固定除数幂（至多多一项分解）。每个 \(\ell\) 用**同一**固定 \(\Delta=10\xi\) 的 (2) 即可。仅 \(O(1+\log L)\) 个带下端还可能有素数（取末带跨过 3），多取两次对数幂吸收余项；即使低位为空仍可照用。注意 (5) 中的 \(O_A(1/z)\) 包含所有 \(v\) 的代价，不依赖 X 与 \(\lambda_t\)。各带之和随 c 充分小为 \(o_A(c)\)。这补齐 (1)，并说明为什么不能在很小的单层上直接套原全表 TV 上界。

## 5. 例：R97r-Q 的原始未剪行可取更宽的标签

取 [R97r-Q](../repository/joint.md) 的 \(t,\beta,u,a=u/4\)，
\(W_t=|b_t|1_{t\mid n}W_a^*(n/t)\)，其中 \(W_a^*\) 是真实的半径 a 一次斜坡平方。先固定充分大 k 后令 X 无穷。因 \(tX^{2a}=X^{.5-u/2}\)，支撑无损；展开系数逐 d 合并时 \(t\mid d\)，固定 k 的 \(|b_t|\) 有界，允许余项常数依赖 k。取
\[
     \mathcal P_t=\{X^a<p\le X^{c_k},\ p\nmid t\},\qquad
           c_k\to0,\quad \log(1/c_k)=o(k).
\]
对每个 k，\(c=c_k\) 在 X 极限中是常数，\(\lambda_t\sim k\) 一致（先取 X 极限后 k）。于是对**不施加** Q 的 \(\mathcal A\) 与高门的原始行，即使每行独自任选 \(j_t\le A\lambda_t\)，两种输出在指定计数层的全部身份误差，按 \(H^{-1}\) 归一后分别是
\[
 \ll_A c_k\sum_t\frac{|b_t|}{a\phi(t)}q_t+o_{k,X}(1).              \tag{6}
\]
模型各原子的主项即 \(F |b_t|\pi_t(S)/(a\phi(t))\)，沿 LD53 §4；\(o_{k,X}(1)\) 表示固定 k 时随 X 消去。允许 \(c_k=1/\log k\) 甚至更慢，不要求 \(k c_k\) 小；同法也允许原来的 \(k^{-4}\)，此时 (6) 的相对费率为 \(O_A(k^{-4})\)。后者在**未剪**层上的结论不包括真实总 \(\Omega\) 门；不能把计数 \(|S|\) 当作 \(\Omega(n/t)\)。

若取中心 \(j_t=k+2-i\) 且 \(\log(1/c_k)=o(\sqrt k)\)，先固定 k 取 X 极限，\(\pi_t\) 的计数由 Poisson 逼近，随后局部 Stirling 给
\(q_t=(\varphi(v)+o(1))/\sqrt k\)，\(\varphi\) 是标准正态密度。此时可以接回 Q §3 的 \(\mathcal A\)：其在全部行上的额外归一费 \(\ll e^{-k/80}\sum_t |b_t|/(a\phi(t))\)，相对本层 \(\ll \sqrt k\,e^{-k/80}=o(c_k)\)。这个中心层自动满足高门；对任意更稀层不能不比较删价就接回。非负性再给中心层上真实 P 在 C 与 U 倍基准之间的逐原子夹逼，仍然是超出区间的总变差小，而不是证明 P 等于基准。

同一证明适用于随参数无关的共同输出 f：只需 LD53 (1) 的非负包估计在每个固定 \(\Delta\) 以 \(O(\Delta)\) 系数成立，另有 (2) 及同一主常数 F。没有为未验证分布的其他输出自动作保。复算见 marks54.py。
