# R92 LD22 · 真移位有号节省：一阶导数的半段与双导数三角

沿 [LD21](edge.md)，**有号**权 \(U_a=(C_{1+a}-C_1)/a\)，零点取右导数；\(D_a=|U_a|\)。不把正负抵消写成新增的素对。只引用 [Hughes 预印本 arXiv:2612.15815v1 §1 定理 1、2、3](https://arxiv.org/html/2612.15815v1#S1)（L43–67），不独立重证这些输入。两种 \(h=\pm2\) 分别，所有整数及重素。结论不涉及优先性。

## 1. 统一的真有号上包

设 \(L=\log X,\ell=\log L,\ I=(X,2X],\ H=\mathfrak S X/L^2\)，
\(\langle A,B\rangle_X=H^{-1}\sum_{n\in I}A(n)B(n+h)\)，P 真素指示。
任意固定 \(0<\delta<1/4\)，一致于 \(0\le a,b\le1/2\)，有
\[
\begin{split}
 |\langle U_a,P\rangle_X|
 &\le \int_1^{L^{1/2+\delta}} t^{-1-a}\,dt+O_\delta(1),\\
 |\langle U_a,U_b\rangle_X|
 &\le \iint_{\substack{1\le t,u\le L\\tu\le L^{1+\delta}}}
               \frac{dt\,du}{t^{1+a}u^{1+b}}
           +O_\delta(1+W_a+W_b),                                    \tag{1}\\
 W_a&=\int_1^L t^{-1-a}\,dt .
\end{split}
\]
第一式换向亦然。特别，记 \(U=\partial_k C_k|_{k=1}\)，对每个符号 \(\sigma=\pm1\)，\(x_+=\max(x,0)\)，
\[
\begin{array}{rl}
 |\langle U,P\rangle_X|\le(\tfrac12+o(1))\ell,\quad &
 \langle(\sigma U)_+,P\rangle_X\ge(\tfrac14-o(1))\ell,\\
 |\langle U,U\rangle_X|\le(\tfrac12+o(1))\ell^2,\quad &
 H^{-1}\sum_{n\in I}(\sigma U(n)U(n+h))_+
                    \ge(\tfrac14-o(1))\ell^2 .                       \tag{2}
\end{array}
\]
这里各个 \(o(1)\) 先固定 \(\delta\) 取极限，再令 \(\delta\downarrow0\)。双轴正部是**积的正部**，不宣称四象限各占四分之一。因 LD21 (2)，除合数素幂的可忽略价外，正、负两类按不同素因子数 \(\omega\) 的奇偶划分；真素输入自身 U 为零。

## 2. 在真整数上冻结与恢复

对 \(s>0\)，定义
\[
 f_s(n)=\sum_{dq=n}\mu(d)q^{-s}=
 \prod_{p^j\Vert n}\big(-p^{-s(j-1)}(1-p^{-s})\big).
\]
这是取值在单位圆盘的乘法函数，读出全部幂次。写
\(J_t(n)=f_{t/\log n}(n)=(-1)^{\omega(n)}K_t(n)\)，用 LD21 的 \(K_t\)。
取 \(t\in[1,L]\)，有
\[
 \begin{split}
 |J_t(n)-f_{t/L}(n)|&\ll (1+\ell)/L\qquad(n\asymp X),\\
 \sum_{n\in I}|J_t(n)|&\ll Xt/L,\qquad
 \sum_{n\in I}|f_{t/L}(n)|\ll X(t+1+\ell)/L .                         \tag{3}
 \end{split}
\]
首式只需对 s 求导。置 \(x_p=s\log p\)，乘积除一个 \(e^{-s\log(n/\operatorname{rad}n)}\) 外为 \(\prod(1-e^{-x_p})\)。用 \(s\partial_s\) 时，前一因子导数有界。对 \(x_p\le2\ell\)，导数项绝对值之和至多
\(2\ell\sum_p e^{-x_p}\prod_{q\ne p}(1-e^{-x_q})\le2\ell\)，因而无需对每个素另付 1；对 \(x_p>2\ell\) 用 \(\omega(n)\ll L\) 和 \(x_p e^{-x_p}\ll\ell/L^2\)。以两 s 的对数差 \(O(1/L)\) 积分即可。第二行用 [LD21 §3](edge.md) 的 \(B_t\) 单根上筛（去另一端），再用首式。对 \(I+h\) 同样。

取 \(\eta=\delta/5\)。在下述第一档 \(L^{1/2+\delta}\le t\le L\)，或双轴档 \(tu>L^{1+\delta},\ 1\le t,u\le L\) 中，有关的 t、u 都至少 \(L^\delta\)。把 \(f_{t/L}\) 在每个
\(p>\exp(L^{1-\eta})\) 的**素数位**改为 \(-1\)，其他素幂值不变，乘法扩张得 \(g_t\)。于 \(n\asymp X\)，改动不超过
\[
         \omega(n)\exp(-L^{\delta-\eta})\ll_A L^{-A}.                \tag{4}
\]
同一 dyad 两端取前缀差时，为杜绝不同高度阈值问题，也可在 \(p>\exp(\tfrac12 L^{1-\eta})\) 一律改 \(-1\)，(4) 指数内改常数即可。以下用后者。截点只依 X 与 \(\delta\)，满足原文大素取值条件，幂次自由。不能把未冻结的 \(J_t\) 直接当作乘法函数；在定理 1 或 2 中还须确保改后 \(g_t\) 的大素位恰为 −1。

## 3. 真实抵消的两个域

在第一档，对 \(g_t\) 取 Hughes 定理 3 的 \(\mathfrak a=1,\ \nu=-h\)；变量是素数 \(p=n+h\)。按 \(I+h\) 取共同 \(w=L^{B_0+1}\)（常数 \(B_0\) 如原文，必要时增大）。在两前缀端点都介于允许上下限。得
\[
 \sum_{n\in I}g_t(n)P(n+h)\log(n+h)
      =\sum_{n\in I}g_t(n)\Lambda_w(n+h)+O_\eta(X L^{-1/2+\eta}).
\]
右边不是零。为估它，将 \(\Lambda_w(m)=1_{P^-(m)>w}/V(w)\)，
\(V(w)=\prod_{p\le w}(1-1/p)\)。指示本身是 1 有界乘法函数，故**再用定理 1**，两形式 \(n,n+h\) 行列式 h 非零，第一形式放 \(g_t\)。再乘 \(1/V(w)\ll_\eta1+\ell\)，得右边合计 \(\ll_\eta X L^{-1/2+\eta}(1+\ell)\)。以上在任一共同前缀 \(x\asymp X\) 仍成立，故可分部去素权（或以 \(1/L\) 代替再用 PNT 绝对估）。由 (3)、(4) 得
\[
                   |\langle J_t,P\rangle_X|\ll_\delta L^{1/2+2\eta}.
                                                                         \tag{5}
\]
这里 \((1+\ell)/L\) 的逐点费仅乘约 \(X/L\) 的素数行数，再除 H。反向也成立。

双轴档用 Hughes 定理 2，仍取形式 \(n,n+h\)，各放 \(g_t,g_u\)。原始和为 \(O_\eta(X L^{-1+\eta})\)。恢复时必须保证含一个变化项的两项都付得起；用 (3) 的第二行得
\[
  |\langle J_t,J_u\rangle_X|
    \ll_\delta L^{1+\eta}+
                    (1+\ell)(t+u+1+\ell)\ll_\delta L^{1+2\eta}.       \tag{6}
\]
未对频率平均取消，也不要求一张伪素表能满足 Hughes 定理。

在 (5)–(6) 将 J 换成 \(\widetilde J_t=1_{\omega\ge2}J_t\) 仍成立：第一式多付真双素上筛 \(O(1)\)，第二式用 LD21 (4) 多付 \(O(t+u)\)，合数素幂都可略。

## 4. 积分与偏差阈值

沿 LD21 (2)，对 \(U_a\) 用 \(\widetilde J_t\) 取代 \(\widetilde K_t\)。在 \(t<1\) 或 \(t>L\) 及双轴的对应外部，用 LD21 (5) 上包，正好给 (1) 的 O 项。在第一档用 (5)，总费
\[
             \ll_\delta L^{1/2+2\eta}L^{-1/2-\delta}=o(1).
\]
在双轴档用 (6)，因
\[
 \iint_{\substack{1\le t,u\le L\\tu>L^{1+\delta}}}\frac{dt\,du}{t^2u^2}
           \le(1+\ell)L^{-1-\delta},
\]
费也 \(o(1)\)。余区取绝对值，用 LD21 (6) 的主项估计；其统一余、\(c_a-1=O(a)\) 与两端截断的费用同 LD21 §5。得 (1)。再由 \(2x_+=|x|+x\)，LD21 (1) 的绝对价、及 \([0,1]^2\) 内 \(x+y\le1\) 的面积，即得 (2)。

若 \(a,b>0\)，\(a\ell\to c,\ b\ell\to d\) 为有限常数，则
\[
\begin{split}
 \limsup_X|\langle C_{1+a}-C_1,P\rangle_X|
        &\le 1-e^{-c/2},\\
 \limsup_X|\langle C_{1+a}-C_1,C_{1+b}-C_1\rangle_X|
        &\le cd\int_{\substack{0\le x,y\le1\\ x+y\le1}}e^{-cx-dy}\,dx\,dy .
\end{split}                                                          \tag{7}
\]
确实令 \(x=(\log t)/\ell,\ y=(\log u)/\ell\)，然后 \(\delta\downarrow0\)。c=d 时第二式为 \(1-(1+c)e^{-c}\)。因而真素对比中，若有独立论证
\[
       \liminf_X \langle C_{1+a},P\rangle_X>1-e^{-c/2},
\]
则由 (7) 会得到正下界；**这条前提仍未证明**。取 \(c=1\)，所需下界门从仅用绝对值时的 \(1-1/e\approx.632121\) 改为 \(1-1/\sqrt e\approx.393470\)。它与 R85 的 R、V 及真粗层的账不同；不能相加。定理 3 本身的精度只在积分变量 t 足够大时有用，未在 \(t=O(1)\) 的新窄区证明抵消。

复验：[half_check.py](half_check.py) 测冻结前后不同情形、乘法与导数一阶分离、多项式积分及参数严格余量。解析估计依引用，脚本不是 Hughes 的复核。
