# R93 LD24 · 另一端保稀的有号切块：三角收成方形，各阶真导数

**样本。** \(h=\pm2\) 分别固定，\(I=(X,2X],\, L=\log X,\,\ell=\log L,\,
\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\,H=\mathfrak S X/L^2\)，
\(\langle A,B\rangle=H^{-1}\sum_{n\in I}A(n)B(n+h)\)，
\([A]=\langle A,P\rangle\)，P 真素指示。使用 [LD21](../../round92/long-divisors/edge.md) 至 [LD23](../../round92/long-divisors/quadrants.md)，不改 n 的奇偶或幂次。本稿的额外外部输入是
[Hughes arXiv:2612.15815v1, §1 Thm 12 第一个估计，§2 Lemma 14](https://arxiv.org/html/2612.15815v1#S1)（HTML L139–148、196–214），不独立重证。非优先性声明，非孪生下界。

## 1. 稀度保持引理

令 \(c_0=10^{-5}\)，对 \(t\ge1\) 置
\[
 B_t(n)=\prod_{2<p\le\exp(c_0 L/t),\ p\mid n}\frac{2t\log p}{L},\quad
 t'=\min(t,L).
\]
空积为 1。固定 \(0<\eta<1/4\)，允许 \(f_i\) 依 X 变化，分别为绝对值至多 1 的乘法函数，满足
\[
 f_i(p)=-1\quad(p>\exp(L^{1-\eta})),\qquad
 |f_i(n)|\le B_{t_i}(n)\quad (X/2<n\le3X).
\]
则在这些假设下，一致有
\[
 \boxed{|\langle f_1,f_2\rangle|\ll_\eta
       \prod_{i=1,2}\min(t_i,L^{1/2+\eta}) .}                         \tag{1}
\]
与直接用同文定理 2 和双根上筛两者取小不同，(1) 允许两端极不均衡。证明只将**有标的一端**交给定理 12，漏集的绝对上包还要读另一端。

取 \(\vartheta=1/2-\eta/4\)，\(0<\kappa<\min(\vartheta,(1-2\vartheta)/3,\eta)\)，再取固定 \(c\ge2\) 使
\(\gamma=(\vartheta-\kappa)\log c/\log(8c)>1/2-\eta/2\)。
按原文 \(w_1=L^\kappa,\ w_{i+1}=8cw_i,\ cw_i\le L^\vartheta\)
的全部 \(N_*\) 个带 \(\mathcal P_i=(e^{w_i},e^{cw_i}]\cap\mathbb P\)。取 Thm 12 的 \(A=10\) 与相应的固定 K，记 \(\varpi\) 为不同被占带数。

设 \(t=t_1\ge L^{1/2+\eta}\)，\(u=t_2\le L^{1/2+\eta}\)。当 \(\varpi(n)\ge K\)，按**最早** K 个带选 T，其余早带记 \(T^-\)。若所有带内素无重复幂，原和第一项的带选择权恰为
\[
 f_1(n)1_{\text{最早为 }T}=\sum_{\substack{a b=n\\a\in A_T}}
    \underbrace{\prod_{p\mid a} f_1(p)}_{\xi(a)}
    f_1(b)\rho_T(b),\qquad
 \rho_T(b)=\prod_{i\in T}\frac1{1+\omega_i(b)}
            \prod_{j\in T^-}1_{\omega_j(b)=0}.
\]
\(A_T\) 取各一枚 T 内带素，\(\omega_i\) 数该带不同素。分母补同带选择重数。所有 n 上右侧的绝对和不超过 1，故每 T 的平方坏行只费 \(O(Xe^{-L^\kappa})\)。对每个 T 以 \(\nu=-h\) 代入 Thm 12，令被估函数为 \(f_2(ab+h)\)。原文的高度 \(X<ab+h\le2X\) 改成本稿 \(ab\in I\) 只涉 \(O(1)\) 个 n，且每 n 按上式的重数仍有界。因 \(\eta>\kappa\)，大素条件满足；b 的系数仅依 b，绝对值至多 1。有标项在除 H 前共费 \(\ll X L^{-10}(1+\ell)^K\)。

当 \(\varpi(n)<K\)，枚举至多 \(K-1\) 个允许带，n 不能被余带任一素整除。放掉 \(|f_1|\) 后仍留 \(|f_2|\le B_u\)。按 LD21 §3 随机激活第二端禁根，在每个实现上先作双根上筛，最大截点 \(\le X^{c_0}\)（最终成立）。共用奇素时两个根不同，\(1-2/p\le(1-1/p)^2\)。由 Mertens 或原文 §2 带价，余带的欧拉乘积
\(\ll_{c,K} c^{-N_*}\ll_{c,K}L^{-\gamma}\)。还原 \(B_u\) 期望得 \(O(u'/L)\)。漏标项除 H 后
\[
       \ll_{\eta}(1+\ell)^K L^{1-\gamma}u'
         \ll_\eta L^{1/2+\eta}u'.
\]
反向只需交换，改 \(I+h\) 为 I 时付有界个整数。若两端均不超过 \(L^{1/2+\eta}\)，直接用 LD21 (4)；若两端均超过，Hughes [Thm 2](https://arxiv.org/html/2612.15815v1#S1)（HTML L57–59，取损耗 \(\eta\)，前缀上端 \(2X\) 的大素阈值更高）给 \(\ll_\eta L^{1+\eta}\)。这证明 (1)。

## 2. 互补核的全高频与真正的方形

沿 LD22–23，置
\[
  J_t(n)=\sum_{dq=n}\mu(d)q^{-t/\log n}
   =(-1)^{\omega(n)}K_t(n),\quad
  K_t(n)=\left(\frac n{\operatorname{rad} n}\right)^{-t/\log n}
          \prod_{p\mid n}(1-p^{-t/\log n}).
\]
\(\omega\) 数不同素。对固定 \(0<\delta<1/4\) 及所有 \(t,u\ge L^\delta\)，有
\[
 \boxed{|\langle J_t,J_u\rangle|\ll_\delta
       \min(t,L^{1/2+\delta})\min(u,L^{1/2+\delta}).}                 \tag{2}
\]
允许任意一参数为 \(\infty\)，即 \(J_\infty=\mu\)。不能直接把 \(J_t\) 当乘法函数。

证明。先冻结 \(s=t/L\) 得 \(f_s(n)=\sum_{dq=n}\mu(d)q^{-s}\)。在 \(s=t/v,\ L-1\le v\le L+2\) 上有
\[
 |f_s(n)|\le B_t(n),\qquad
 |s\partial_s f_s(n)|\ll(1+\omega(n))B_t(n).
\]
前者逐因子取上界，后者用 \(x e^{-x}\le1-e^{-x}\) 控制每枚素的相对导数，及空位导数 \(x e^{-x}\le1\) 的绝对上界。故冻结误差逐行 \(\ll (1+\omega(n))B_t(n)/L\)。取 \(\eta=\delta/2\)，将 \(p>\exp(L^{1-\eta})\) 的素数位改成 −1，其他幂次不变，乘法扩张。改动 \(\ll L e^{-L^{\delta-\eta}}\)；这些 p 不可能出现在 \(B_t\) 内，故新函数仍满足 (1)。无穷参数不用改。

为估冻结误差，LD21 (4) 还给
\[
       \langle(1+\omega)B_t,B_u\rangle\ll(1+\ell)t'u'.
\]
确实 \(p>X^{.01}\) 只有有界枚；\(2<p\le X^{.01}\) 固定 \(p\mid n\)，在其他素处上筛，对每 p 多 \(O(1/p)\)（LD21 指定平方的同一证明，将 \(p^2\) 改 p），p=2 直接略。故两端恢复共费
\(O((1+\ell)t'u'/L)\)。因 \(t'\le L^{1/2-\eta}\min(t,L^{1/2+\eta})\) 及 u 同式，费用被 (2) 吸收。对去掉 \(\omega=1\) 的 \(\widetilde J_t\)，单独恢复素轴用 [LD22 (5)](../../round92/long-divisors/half.md) 及 LD21 (4) 取小，得
\[
 |[J_t]|+|[\widetilde J_t]|\ll_\delta\min(t,L^{1/2+\delta})
 \qquad(t\ge1).
\]
这里 \(t>L\) 的延伸仍用 LD22 §§2–3：冻结与大素误差同上，Hughes Thm 3 再 Thm 1 的共同端点无 t，上面的导数或 LD22 (3) 的逐点界不需 \(t\le L\)，也可用 \(\omega(n)\ll L\) 的粗界再按素轴对小素求和；合数素幂仅 \(O(\sqrt X L)\) 行。故 (2) 两端换成 \(\widetilde J\) 仍成立。

特别，令 \(t=L^x,u=L^y\)。对固定 \(0<x,y<1\) 且 \(\max(x,y)>1/2\)，选 \(\delta<\min(x,y,\max(x,y)-1/2)\) 即有
\[
        \langle\widetilde J_{L^x},\widetilde J_{L^y}\rangle/L^{x+y}=o(1).
                                                                        \tag{3}
\]
所以 [LD22 (1)](../../round92/long-divisors/half.md) 中不可消的三角形现收成边长 \(1/2\) 的方形。仅称此法未消；不宣称方形上确有非零极限。

## 3. 全部固定阶导数和四象限

对 \(n>1\) 定义 \(C_z(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^z\)，底为0时该项恒0。对固定正整数 r 写
\[
   T_r=(-1)^{r-1}\partial_z^r C_z|_{z=1},\qquad
   H_r(n)=r\int_1^L\widetilde K_t(n)(\log t)^{r-1}\frac{dt}{t^2},
   \quad \widetilde K_t=1_{\omega\ge2}K_t .
\]
这里 \(H_r\) 是正权，不是归一 H。对固定 \(r,j\ge1\)，有
\[
 \begin{array}{ll}
 [|T_r|]=\ell^r+O_r((1+\ell)^{r-1}),&
      |[T_r]|\le(2^{-r}+o(1))\ell^r,\\
 \langle |T_r|,|T_j|\rangle=\ell^{r+j}+O_{r,j}(\ell^{r+j-1}),&
      |\langle T_r,T_j\rangle|\le(2^{-r-j}+o(1))\ell^{r+j},\\
 |\langle T_r,|T_j|\rangle|+|\langle |T_r|,T_j\rangle|
      \ll_{r,j}\ell^{r+j-1}.&
 \end{array}                                                           \tag{4}
\]
因此对 \(\sigma,\tau\in\{\pm1\}\)，
\[
 \frac{\langle(\sigma T_r)_+,(\tau T_j)_+\rangle}{\ell^{r+j}}
   =\frac14\left(1+\sigma\tau
          \frac{\langle T_r,T_j\rangle}{\ell^{r+j}}\right)+O_{r,j}(1/\ell)
   \in \left[\frac{1-2^{-r-j}}4-o(1),\frac{1+2^{-r-j}}4+o(1)\right].
                                                                        \tag{5}
\]
\(r=j=1\) 的新区间为 \([3/16,5/16]\)（极限意义），替换 LD23 的 \([1/8,3/8]\)，不可相加。

证明。在 \(\omega\ge2\) 的行上，按 LD21 (2) 及解析延拓有
\[
   C_{1+a}(n)=\frac{a(1+a)}{\Gamma(1-a)}
     \int_0^\infty\widetilde J_t(n)t^{-2-a}dt\qquad (|a|<1).
\]
因核在 \(t<1\) 时 \(\le t^2\)，其余 \(\le1\)，逐阶微分成立。乘 \((-1)^{r-1}\) 后的首项因子是 \(r(\log t)^{r-1}\)，余项为次数 \(\le r-2\) 的多项式（r=1 无）。在 LD21 (5) 的 \(b(t)\) 上包中，\(t<1,t>L\) 对首项合费 \(O_r((1+\ell)^{r-1})\)，其余次数在全域同样。n 真素的导数恒0，合数素幂上 \(O_r(1)\)，总付 \(o(1)\)。因此 \(T_r\) 可换为 \((-1)^{\omega}H_r\)，绝对值换为 \(H_r\)，单端及双端误差为 (4) 的低一阶；双端误差由 LD21 (5) 的乘积上包逐项积分，未假设独立性。由 LD21 (6)，正核主项取 \(t,tu\)，得头两行左侧；相对误差中的 \(t^{-1}+t/L\) 积分只费低一阶。末行用 LD23 §3 的积分前一式
\[
 |\langle\widetilde J_t,\widetilde K_u\rangle|
     \ll tu(1/t+1/u+u/L)\qquad(1\le t,u\le L).
\]
最后用 \(x=(\log t)/\ell,\ y=(\log u)/\ell\)。归一后单端与双端测度为 \(r x^{r-1}dx,\ rj x^{r-1}y^{j-1}dxdy\)，被积有号值分别为 \([\widetilde J_t]/t\) 和 (3) 左侧。二者以 LD21 (5) 一致有界，内点绝对上极限由 (6) 不超过1。在 \(x>.5\)、分别 \(\max(x,y)>.5\) 趋零，用有界支配的上极限式即得 (4) 右侧。可同样把 (5) 两端正部换成 \(1_{(-1)^\omega=\sigma}H_r\) 与 \(1_{(-1)^\omega=\tau}H_j\)。

## 4. 共用轮廓与两点测试的准确代价

令 \(A_z=C_{1+z/\ell}-P\)。固定紧集中的实或复 z,w。取任一 \(X\to\infty\) 序列，可同时取子列和实函数 \(f_h\) 于 \([0,1/2]\)，\(g_h\) 于 \([0,1/2]^2\)，各绝对值几乎处处至多1，使
\[
 \begin{split}
 [A_z]&=z\int_0^{1/2}e^{-zx} f_h(x)\,dx+o(1),\\
 \langle A_z,A_w\rangle&=
 zw\int_0^{1/2}\!\int_0^{1/2} e^{-zx-wy} g_h(x,y)\,dxdy+o(1) .
 \end{split}                                                            \tag{6}
\]
误差在紧集上一致；\(g_{-h}(x,y)=g_h(y,x)\)。确实取 §3 最后两个一致有界的函数于单位区间/方形作弱星子列（\(L^1\) 可分）；点态上极限与 (3) 给范数和支撑。把 \(a=z/\ell\) 代入上述解析式，低端及高端按 LD21 (5) 的积分仍 \(O(1)\)，乘 \(a\) 为 \(O(1/\ell)\)，主区的 \(a c_a\ell=z+O(1/\ell)\)。积式同理，弱星极限对紧族指数核可取有限网格，得 (6)。换向时只差有界个端点，其核有界。特别 \(z=w=1\) 的**中心化双式**绝对上界为 \((1-e^{-1/2})^2+o(1)\)，不是未减两个单项的双素下界。

示例：给定 \(c>0\)，只读同一真样本的两个量
\(Y_\pm=[C_{1\pm c/\ell}]\)。在仅有 (6) 的单端包络 \(|f_h|\le1\) 下，把
\(\alpha Y_++(1-\alpha)Y_-\) 与 \(B=[P]\) 比较，最小一致误差为
\[
 \begin{split}
 u_*&=\operatorname{arsinh}\left(\tfrac12\sinh(c/2)\right),\quad
 \alpha_*=(1+\tanh u_*)/2,\\
 |\alpha_*Y_++(1-\alpha_*)Y_--B|
       &\le 1+\cosh(c/2)-\sqrt{4+\sinh^2(c/2)}+o(1) .              \tag{7}
 \end{split}
\]
因为最坏价为 \(\int_0^{c/2}|\alpha e^{-u}-(1-\alpha)e^u|du\)，其加权中位使 \(\int_0^{u_*}2\cosh u\,du=\sinh(c/2)\)。两段积分给 (7)。符号测试取满仅在**抽象包络**里成立，不声称能由真整数达到。\(c=1\) 时 \(\alpha_*\simeq .62606511\)，门小于 .060856；若能独立给出这个线性组合的下极限 \(>.060856\) 就有定量孪生下界。**没有这样的下界**。与 LD22 的 .39347 不是同一假设；新增的左侧量允许负数，不能只减小阈值却沿用单点数据。也不排除极限 \(B=0,f_h=g_h=0\)。

复算：[square_check.py](square_check.py) 核微素重数、乘法冻结、阶导数归一、三角与方形之差及两点门。不能代替外部定理或真下界。
