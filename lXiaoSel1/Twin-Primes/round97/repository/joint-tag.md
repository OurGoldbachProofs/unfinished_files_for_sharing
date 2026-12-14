# R97r-T · 将真半素的逐 p 绝对值放回每一行，可保留一枚商上的真标签

**差别与边界。** 固定一个 \(h=+2\) 或 \(-2\)，不在两向间平均。[S §4](shapes.md) 允许全输入记录，但输出半素上逐枚选择的符号须全行共用，且只做到四分之一。这里放弃全记录，保留一阶命中，允许每个首积 t 和命中素 r 各自选一套输出素 p、各自选真端点，p 直达 \(\sqrt X\)。分布证明只用经典大筛和小导子，**不以** LD56 为前提；最后一条计数分配界另以 S (5) 为输入。没有从半素推出 \(n+h\) 是素数，也没有把 t 行权换成 \(1_{\mathbb P}(n)\)。

## 1. 逐模、逐因子、区间最大

设 \(L=\log X\)，固定 \(0<\xi<1/2\)，下标 p 表示 \(X^\xi<p\le\sqrt X\) 的素数。令
\[
 D_p(m)=1_{\{m=pq,\ q>p\ \text{prime}\}}.
\]
任 \(A,B>0\)，有 \(C=C(A,B)>0\) 使
\[
 \sum_{\substack{d\le \sqrt X L^{-C}\\d\ {\rm odd}}}\tau(d)^B
   \sum_p\sup_{I\subset(X,2X]}
 \left|\sum_{\substack{m\in I\\ m\equiv h\bmod d}}D_p(m)
      -\frac1{\phi(d)}\sum_{m\in I}D_p(m)\right|
      \ll_{A,B,\xi} X L^{-A}.                                    \tag{1}
\]
这里及下文 I 为区间。h 在每个模都是单位；事实上可逐模换单位类。移位版 \(n\in I,\ t\mid n,\ m=n+h\) 用的模仍为 d，\(I+h\) 与 \((X,2X]\) 外交至多常数个 m。全表的这种端部例外为 \(X^{o(1)}\)：仅对这常数个 m 付 \(d\mid m-h\) 或主项 \(1/\phi(d)\)，不是对每种内部端点改动。内部端点随区间一起平移。

**证明。** 先令 B=0。\(p\mid d\) 时实和为零，模型总价
\(\ll XL\sum_{p>X^\xi}1/(p(p-1))\)；其余因 \(q>X/p\ge\sqrt X\)，根本没有 q 的非单位损失。将 p 分为 \(P<p\le2P\)，令 \(Y=X/P\)。以特征展开，去掉主特征；原始导子为 \(r>1,\ d=br\)，权 \(1/\phi(d)\le1/(\phi(b)\phi(r))\)，不要求 \((b,r)=1\)。在所求的 \(q\in I/p\) 上提升无改动。对 \(r\le L^{C_0}\) 用素数 Siegel–Walfisz 至任意对数节省：各 q 端在 \([Y/2,2Y]\)，导子数和原始特征数至多定次 L 幂，\(\sum_b1/\phi(b)\ll L\)，故足够。

大导子中固定 b 及 \(R<r\le2R\)。用 \(\{1,\ldots,2^j\}\) 包住 \(2Y\)，\(2^j<4Y\)（整端必要时取等）。原始特征和只在 q 轴定义
\[
 S_\chi(J)=\sum_{\substack{q\in J,\ q>\sqrt X\\q\ {\rm prime}}}\chi(q),\qquad
 F_{r,J}(z)=\sum_{\chi\bmod r}^{*}\chi(z\bar h)S_\chi(J).
\]
将每个 \(r,p\) 自己所选的 \(I/p\) 作二进制拆分，每层至多两块。固定一层 \(\mathcal J\)，相应项绝对值至多 \(2(\sum_{J\in\mathcal J}|F_{r,J}(p)|^2)^{1/2}\)。对 p 先 Cauchy，再用每个剩余类出现次数 \(\le1+P/r\) 与**对所有单位类**的 Parseval，得该层总价（略去公因子 \(1/\phi(b)\)）
\[
 \begin{split}
 &\ll \sum_{r\sim R}
 \frac{\sqrt{P(1+P/R)}}{\sqrt{\phi(r)}}
 \left(\sum_{J\in\mathcal J}\sum_{\chi\bmod r}^{*}|S_\chi(J)|^2\right)^{1/2}\\
 &\ll L^{1/2}\sqrt{P(1+P/R)}\,\sqrt{(Y+R^2)Y}.                    \tag{2}
 \end{split}
\]
首行正是允许 p **内绝对值**的原因；不是把 \(\sum_p\) 移回某个特征和再取绝对。次行对 r 用 Cauchy、\(\sum_{r\sim R}1/\phi(r)\ll L\)，对每个 J 用原始特征大筛，再用同层 J 不交。大筛的用法参看 [Granville–Shao v1 §5 pp.11–13](https://arxiv.org/pdf/1706.05710v1#page=11)；直接由原始 Gauss 和展开、模 r 单位类上的正交及不同约分点间距 \(\ge(2R)^{-2}\) 的加性大筛，得到 \(\sum_{r\sim R}r/\phi(r)\sum_\chi^*|S_\chi(J)|^2\ll(Y+R^2)\#\{q\in J:q>\sqrt X\}\)。

将 (2) 除 X，忽略固定对数幂后平方，得到
\[
                  1/R+1/P+R/Y+R^2/X.
\]
因 \(R\ll \sqrt X L^{-C}\)、\(Y\ge\sqrt X\)、\(P\gg X^\xi\)，先取 \(C,C_0\) 充分大即可付清 \(O(L)\) 层、两组 dyad 和 b。最后每 d 上原绝对误差合计
\(\ll XL/d+XL/\phi(d)+\sqrt X\ll XL/\phi(d)\)；用无权版更强的对数节省、Cauchy 与 \(\sum_{d\le X}\tau(d)^{2B}/\phi(d)\ll L^{O_B(1)}\) 恢复权。证毕。

## 2. 原近根号平方，按三种标签同时挑符号

下文令 \(\xi=.143\)。沿 [Q §1](joint.md)，固定首积秩 \(i\ge1\) 和实数 v，先每个充分大 k 下令 X 无穷，再令 k 无穷。重述必要记号：
\[
 \begin{gathered}
 H=\mathfrak S_2 X/L^2,\quad
 t=\text{i 个不同素数之积，各指数}>e^{-14k},\quad
 u=.5-\log_X t,\quad |\log(1/(2u))-(k-i+v\sqrt k)|\le1,\\
 a=u/4,\qquad G_t=1/(a\phi(t)),\qquad
 M=\sum_t |b_t|G_t,\quad\gamma_t=|b_t|G_t/M,\\
 W_a^*(l)=\left|\sum_{d\mid l}\mu(d)(1-\log_X d/a)_+\right|^2,\qquad
 \mathcal R_t=\{r\ {\rm prime}: X^a<r\le X^{2a},\ r\nmid t\}.
 \end{gathered}
\]
w 窗左开右闭，\(b_t\) 是 Q 的原首积权。固定 k 时 a 有统一正下界，\(b_t\) 有界，M 的下极限正。令
\[
 \begin{split}
 D_{tpr}(I)&=\frac1{H G_t}\sum_{\substack{n\in I\\ tr\mid n}}
                     W_a^*(n/t)D_p(n+h),\\
 C_p(I)&=\frac L X\sum_{X<m\le2X,\ m\in I+h}D_p(m).
 \end{split}
\]
还允许 \(r=1\) 表示**不限命中**，不是零中。则
\[
 \boxed{\displaystyle
     \sum_t\gamma_t\sum_p\sum_{r\in\{1\}\cup\mathcal R_t}
           \sup_I\left|D_{tpr}(I)-C_p(I)/\phi(r)\right|
        =o_{X;k}(1).}                                             \tag{3}
\]
诸 \(p,r,I\) 都可在每行单选，任一 \((t,p,r)\) 还可各自定相位求和。不能再从 \(\mathcal R_t\) 中按 n 选出一枚，如实际最小素或第一枚。

先限 \(r\le X^{2a}L^{-C}\)，不删 \(r=1\)。展开内平方，模 \(t r[d,e]\le\sqrt X L^{-C}\)，\(r=1\) 时余 \(X^{2a}\)。奇 n 下只要奇 d,e，给定总模至多 \(\tau^4\) 种 \(t,r,d,e\)（允许 t 与 d,e 有交）。乘 \(\gamma_t\) 后只余 \(|b_t|/(HM)\)，故 (1) 可用。主项在各 \((t,p,r)\) 内先合，\(r> X^a\) 且 \(r\nmid t\) 时乘子恰 \(1/\phi(r)\)。[R97m §4](../lead/moment.md) 的奇模平方主项给
\[
 \sum_{d,e\ {\rm odd}}
  \frac{\mu(d)\mu(e)(1-\log_X d/a)_+(1-\log_X e/a)_+}{\phi(t[d,e])}
   =(1+o_{X;k}(1))\frac{\mathfrak S_2}{aL\phi(t)}.
\]
含 \(p_0\mid t,\ p_0\mid de\) 项绝对误差仅 \(\ll_k L^{O(1)}X^{-e^{-14k}}/\phi(t)\)。素数定理在所有 I 上一致给
\[
 C_p(I)=\frac{|I|/X+O(1/L)}{p(1-\log_Xp)},\qquad
 \sum_p C_p((X,2X])\longrightarrow C_*=\log((1-\xi)/\xi).
\]
同样 \(\sum_{r\in\mathcal R_t}1/\phi(r)\to \log 2\) 一致，所以主项误差足够。

补回 \(X^{2a}L^{-C}<r\le X^{2a}\) 不必超半级。对 \(R_0\) 为 1、单枚 r 或两枚不同 r 的积，直接有充分大 X 下
\[
 \sum_p D_{tpR_0}((X,2X])\ \le\ 8/\phi(R_0),                       \tag{4}
\]
左侧按同一公式延拓。确实，\(n=tR_0j\)，内平方只读奇 j，真两素和不超过半径 \(\eta=.14\) 的输出平方 \(W_\eta^*(n+h)\)。照 [Q §4 (5)](joint.md) 不作额外容斥：若 D,E 为两平方的 lcm，CRT 价 \(X/(2tR_0DE)\) 于 \((E,tR_0D)=1\) 时成立，不兼容为零。每个相关素有固定正指数，去 \((E,tR_0)=1\) 省幂；同主值 \(\mathfrak S_2/(a\eta L^2)\)，每行端误 \(X^{2a+.28+o(1)}=o_k(X/(tR_0L^2))\)，因 \(tR_0\le\sqrt X\)。由 \(1/\eta<8\) 得 (4)。于是边段整体仅付其 \(o_{X;k}(1)\) 调和价。至此 (3) 包括闭端。

## 3. 恢复原截断，给同一表的分配限制

把 Q 的 \(\mathcal A=\{n\text{ 无重},\ \Omega(n)\le80k,\ P^-(n)>X^{e^{-14k}}\}\) 乘回 (3) 实和，记作 \(D^\circ_{tpr}\)，模型不变。则 (3) 左侧的上极限至多 \(O_{i,v}(e^{-k/160})\)。理由是：
* 由 [P §§4–5](first.md) 的内紧穷尽、普通平方绝对尾与粗输出上筛，未加 r 时删质量 \(\ll_{i,v}e^{-k/80}\)。仅须把其中粗上筛半径改 .14；这一步以 R97ℓ 和 R97m 的真尾估为输入。
* 写 \(N=\sum_{r\in\mathcal R_t}1_{r\mid n/t}\)。在 \(\gamma_t W_a^*(n/t)\sum_p D_p(n+h)/(H G_t)\) 下，(4) 对单、双标签给 \(\int N^2\ll1\)。用 Cauchy 支付删项的 \(1+N\) 倍。若用 \(1/a\) 作点态上包会损失该结论。

任取一张**事后**表：每对 \((t,p)\) 指定区间 \(I_{tp}\)（含空集），事件 E 为 n 落入所选区间。用 \(\mathcal A\) 后的上述测度记作 \(\Lambda\)。令 \(\lambda=\sum_{t,p}\gamma_t C_p(I_{tp})\)，\(\mu=\log2\)。由 (3)
\[
       \Lambda(E)=\lambda+o(1),\qquad
       \int_E N\,d\Lambda=\mu\lambda+o(1).                        \tag{5}
\]
这里 \(o(1)\) 是 X、k 依次趋无穷，一致于 E。故
\(\Lambda(E,N=0)\ge(1-\log 2)\lambda-o(1)\)，即使 E 按实际 t 和输出 p 自适应也成立。若 \(\lambda\) 有正下界，Cauchy 还给 \(\Lambda(E,N>0)\gg\lambda^2\)。

**另接 S (5) 时。** 在 \(\Lambda\) 全表下 N 的极限律是 \(C_*\) 倍的 \({\rm Pois}(\mu)\)：取 S 的 \(c=k^{-4}\)，此处 \(\mathcal R_t\) 属于记录，模型各位稀小、独立、总均值趋 \(\log2\)。取输出两素一格，较小素超 \(\sqrt X\) 的极薄带可删（模型质量 \(o_X(1)\)，实价用同一 (5) 的边格）。由上面二矩得一阶统一可积。任一固定整数 \(j\ge1\) 遂有
\[
 \frac{\mu\lambda-C_*\mathbf E(Z-j)_+}{j}-o(1)
 \le\Lambda(E,N>0)\le
 \mu\lambda+o(1),\qquad Z\sim {\rm Pois}(\mu),             \tag{6}
\]
左端是 \(N\le j1_{\{N>0\}}+(N-j)_+\)。例如取 \(\lambda=C_*/2+o(1)\)，j=1 给这一半在非空记录上占**本身**的比例落在
\([1-\log2,\log2]+o(1)\)。未证明各半都是 \(1/2+o(1)\)，更没有证明任意事后选的真素 p 与完整标签表相互独立。[S (7)](shapes.md) 的联合支持障碍正说明为何要区分一阶命中和全记录。

复核脚本 [joint-tag97.py](joint-tag97.py) 检查变截点按原始导子反演、Parseval 二矩和原整数上逐枚命中；它不证明渐近误差。
