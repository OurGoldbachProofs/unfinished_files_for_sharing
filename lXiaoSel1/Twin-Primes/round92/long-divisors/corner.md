# R92 LD18 · 不平衡档逐频完备：双端广义权的误差基数降至 \(143/625\)

**范围。** 这是 [LD17](dual.md) 的改进，不是在旧下界上另加一笔。输入是同一整数及其真实差 \(h=\pm2\) 的**两端广义** von Mangoldt 权。固定阶 k 后取 \(X\to\infty\)，再考 k 的增长；不能放 k=1。本文使用经典完备 Kloosterman 估计和 LD17 已列的输入，不声称文献优先性。LD17 §5 的 \(d_0\) 在该节按 R90r-C 的记号使用，已先将跨层 f 与大素部的公因子 \(c_0\) 拆出，有别于 LD17 §2 临时用的 \(d_0\)。

## 1. 新域和角

沿 LD17 §1 记号 \(I=(X,2X], L=\log X,\ H=\mathfrak S X/L^2,\ m=n+h\)，
\[
 R_a(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+,\qquad
 C_k(n)=\Lambda_k(n)/\log^k n,\qquad
 T_X(a,b)=H^{-1}\sum_{n\in I}R_a(n)R_b(m).
\]
令 \(P=\max(a,b), S=\min(a,b)\)，\(0<a,b<1\)。若下列**任一行**成立，则 \(T_X(a,b)=1+o(1)\)：
\[
 \begin{array}{ll}
 P+S\le1;\\
 10P+5S\le8,\qquad 243P+146S\le207;\\
 P+3S\le2,\qquad 2P+S\le2 .
 \end{array}                                                        \tag{1}
\]
前两行来自 LD17，第三行来自 §2。所有量均按常数位移，无额外平均 h 的步骤。于是 (1) 的补集 \(\mathcal U\) 可替代 LD17 (3) 的 \(\mathcal R\)，且对每个 \(0<\beta<3/2-\sqrt2\)，
\[
 \boxed{\
 \limsup_{X\to\infty}\left|
     H^{-1}\sum_{n\in I} C_k(n) C_k(n+h)-k^2\right|
       \ll_\beta k^{2-\beta}(143/625)^k\quad(k\ge2).\ }               \tag{2}
\]
累计版本同 LD17。这里 \(143/625=.2288\)，相对误差再除以 \(k^2\)。它不是任一固定 k 的等价式。

## 2. 可另用的完备估计

记 \({\rm e}(t)=e^{2\pi i t}\)。设 \(1\le N\le M\le3X,\ 0<|k|\le X^2\) 为整数频率（本节 k 与阶数无关），\(d\asymp M,e\asymp N\) 为两 dyad 的任意子区间，系数绝对值不超过 1。则
\[
 \left|\sum_{(d,e)=1}\alpha_d\beta_e\,{\rm e}(k\bar d/e)\right|
   \ll X^{o(1)}\left(M\sqrt N+\sqrt{MN^3}\right).                    \tag{3}
\]
对反序相位 \({\rm e}(k\bar e/d)\) 先用互反式，额外 \({\rm e}(k/(de))\) 用 Abel 分出，至多损 \(O((1+|k|/(MN))^2)\)，实际 Poisson 场景可吸入快降。这里与 [Pascadi v1 Lemma 2.4 (2.1)–(2.2)](https://arxiv.org/html/2611.34917v1#S2.E1) 同取完备和的 Weil 估计及零次 Ramanujan 估计，不在逐频步骤使用频率平均收益。

证明。先对 d 用 Cauchy；外因 M，内平方和展开 \(e_1,e_2\)。写 \(g=(e_1,e_2),\,u=e_1/g,\,v=e_2/g,\,q=guv,\,\lambda=k(v-u)\)。d 只余公共区间和与 q 互素限制，差相为 \({\rm e}(\lambda\bar d/q)\)。分完整周期和尾段，尾段按模 q 离散 Fourier，归一系数 \(\ell^1\) 代价 \(O(\log(2q))\)，所得界为
\[
 \ll X^{o(1)}\left(\frac Mq(\lambda,q)+\sqrt{q(\lambda,q)}\right).
\]
\(q=1\) 也成立。同一公式含对角：因 \((u,v)=1\)，不论是否方自由，
\((\lambda,q)\le g(k,u)(k,v)\)。于是第一项至多
\(O(Mg^2(k,u)(k,v)/N^2)\)，第二项至多
\(O(N\sqrt{(k,u)(k,v)})\)。
对每个 \(g\ll N\) 有 \(\sum_{u\ll N/g}(k,u)\ll(N/g)\tau(|k|)\)，v 同。故第一项总共 \(\ll MN X^{o(1)}\)，第二项 \(\ll N^3 X^{o(1)}\)，乘 M 开方给 (3)。绝对值不要求 Möbius 假随机。

## 3. 全整数的等差列均值

说明一个用于增长阶的统一版本。写
\[
 \begin{split}
 Z_{x}(a,b)&=\sum_{(d,e)\mid 2}\frac{\mu(d)\mu(e)}{[d,e]}
       (a-\log_x d)_+(b-\log_{x+h} e)_+,\\
 Z_X^*(a,b)&=H^{-1}\int_X^{2X} Z_{x}(a,b)\,dx,\qquad
 \Delta_X=T_X-Z_X^* .
 \end{split}
\]
此处 \((d,e)\) 为最大公因数，\([d,e]\) 为最小公倍数。注意 \(Z_x\) 只取零频，不是纸上先填常数 1。

* 无条件 \(0\le a,b\le1\) 均有
\[
 |\Delta_X(a,b)|\ll X^{a+b-1}\min(1,aL)\min(1,bL).                  \tag{4}
\]
对每个 d,e 兼容即一个同余类，两正部的乘积随 x 不减，故误差由末端权控制。对 \(t\asymp X\)，
\(\sum_{d\le t^a}(a-\log_t d)\ll t^a\min(a,L^{-1})\)，由平凡上界和递减函数与 0 起积分比较即得。
* 设 \(P+S\ge1\)。若 (1) **第二或第三行**的两条不等式均在右边减去固定小常数 \(\eta>0\) 后仍真，则
\[
                 \Delta_X(a,b)\ll_{\eta,J} L^{-J}
                         \quad(\text{任意固定 }J>0).                 \tag{5}
\]
这里包括偶整数、重复素，允许 a,b 随 X 变。

详证 (5)。沿 [LD17 §3](dual.md) 在 \(\log n\) 上分格冻结两条折线，格宽 \(L^{-C}\) 取 \(C=100(J+2)\)，按等宽分格使每格原长 \(\asymp XL^{-C}\)。格内用两边缘 \(XL^{-3C}\) 的光滑函数；冻结与磨光的原和误差由该节第四矩、总边缘 \(O(XL^{-2C})\) 足付。模型积分同样成立，因 \(\sum 1/[d,e]\ll L^2\)（限 \((d,e)\mid 2,\ d,e\le3X\)）。模型格内按实变量 x 积分，不是另算端点。

先分 n 奇偶。奇 n 正是 LD17 的 \(d,e\) 奇互素式，零频 \(1/(2de)\)。偶 n 置 \(n=2l\)，令 \(d=2^i d',\ e=2^j e'\)（\(i,j\in\{0,1\}\)，新两轴奇，记 d 的 i 和 e 的 j 不再代表阶数）。只余
\[
       d'\mid l,\qquad e'\mid l+h/2.
\]
零频按 n 计 \(1/(2d'e')\)，非零频为 \({\rm e}(-kh\bar d'/(2e'))\)。故相对于奇式仅少 \((-1)^k\)，尺度以 \(d',e'\) 为准。两种零频相加，恰得 \(Z_X^*\) 的权，包括两轴都为偶数的情况。没有删奇偶中一个样本却照用另一半的 2。

第二行沿 [LD17 §3](dual.md) 的 Pascadi 双长估计，固定余量下原幂省对所有这些格一致；两个奇部 dyad 端点各至多损 \(O(1/L)\)。第三行对每个频率分别用 (3)，\(M,N\) 为两奇部 dyad 的长、短尺度，按实际长度排序。以 \(Y=X/(2MN)\)，光滑振幅及分离 d,e 的混合导数（各乘回尺度）均
\(\ll_{B,J} L^{O_{B,J}(1)}Y(1+|k|Y)^{-B}\)；互反相额外损耗可被增大 B 吃掉，\(k>X^2\) 的尾部亦可忽略，两号同样。因
\(\sum_{k\ge1}Y(1+kY)^{-B}\ll_B1\) 对 \(B>1\) 一致，(3) 直接给总非零频
\[
     \ll X^{o(1)}\big(X^{P+S/2}+X^{(P+3S)/2}\big)
                  \ll X^{1-\eta/2+o(1)} .
\]
这里不用给每个 dyad 强加 \(N\asymp X^S\)：**两项对两尺度各自单增**。恢复对数个 dyad 和格数、除 H 后都达 (5)。

为了取极限，另有
\[
     Z_X^*\ll1\quad(0\le a,b\le1),\qquad
     Z_X^*(a,b)\longrightarrow1\quad(a,b>0\text{ 固定}).              \tag{6}
\]
在 LD17 §3 的二变量级数中不再排 2，局部乘子改为
\[
 G(s,t)=\prod_p\left(1+
 \frac{\sigma_p}{(p^{1+s}-1)(p^{1+t}-1)}\right),\qquad
       \sigma_2=1,\quad \sigma_p=-1\ (p>2);
\]
两个 \(\zeta^{-1}\) 不变。G 的双 Dirichlet 系数绝对可和，且 \(G(0,0)=\mathfrak S\)。去卷积后每个一元截和 \(\sum_{d\le e^z}\mu(d)(z-\log d)/d\) 一致有界、随 \(z\to\infty\) 趋 1；\(z<0\) 时取 0。支配收敛和两对数分母给 (6)。由 (4)–(6) 得 (1) 的严格内部；原样本的闭边同 LD17 §§4–5 的连续延拓，无须对闭边主张 (5)。

## 4. 两角和复验

LD17 §§2、4 给 (1) 补集上的误差公式，现只需确定
\(f=(1-P)(1-S)\) 最大处及损失。在 \(\overline{\mathcal U}\) 上：
1. 若 \(2P+S\ge2\)，则 \(f\le S(1-S)/2\le1/8\)。余者必有 \(P+3S\ge2\)。
2. 若 \(P\ge.56\)，有 \(f\le(1-P^2)/3\le.2288\)，等号迫 \(P=.56,S=.48\)。
3. 若 \(P\le.56\)，必有 \(10P+5S\ge8\) 或 \(243P+146S\ge207\)。前者给 \(f\le(1-P)(2P-.6)\le.2288\)，等号也只有同一点；后者给 \(f\le(1-P)(243P-61)/146\)，后式递增到 .56，届时仍小于 .227。

两条活动上界在 .56 的导数分别为 \(-28/75\) 与 \(9/25\)，余出的 S 另按 \(1-P\) 扣。故在两对称角旁
\(.2288-f\gg |P-.56|+|S-.48|\)，在余集有固定间隙。两角在闭域 (1) 上。复用 LD17 (8) 的 Hölder 界及同一积分给 (2)。这不是“可控面积折算素数收益”：即使 (2) 成立也未迫出 \(\langle P_{\mathbb P},P_{\mathbb P}\rangle_X>0\)。

同录 [corner_check.py](corner_check.py) 运行 py -3 -B corner_check.py，复算有理边角、最大公因子和奇偶列的零频权。有限检查不用于证明上游的解析输入。
