# R95 LD32 · 按可见小部选择筛级，压出整段有号二次权的有效二次误差

沿 [LD30](pairs.md) 的 \(F,B,H,\mathfrak S_2,V_j,[\,\cdot\,]\)，\(h=\pm2\) 每向分别。这里筛的是**真正**的 \(P(n+h)\) 样本，
\(X<n\le 2X,\ L=\log X,\ H=\mathfrak S_2 X/L^2,\ F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\)。
与 [R95-L2](../literature/marker-tv.md) 的逐小素差别是本稿只求整段，保留了所有层的合符号；不能当成逐个小素的全变差。基本模型沿 [LD2](../../round86/long-divisors/rough.md) §3。取
\[
 0<a\le .018,\quad Y=X^a,\quad U=1/(2a),\quad
 \delta=.018,\quad \lambda=.074,\quad\Delta=\delta/a,\qquad
 G(a)=[1_{P^-(n)>Y}F(n)] .
\]
极限次序是先固定 a，后令 \(X\to\infty\)。令 \(\rho\) 为 Dickman 函数，取 \(\rho(0^-)=0\)，并记
\[
 J(b)=2\int_b^\infty(t-b)\rho(t)\,dt,\quad b\ge1,\qquad
 E(a)=19.4a^2+2.288aJ(\Delta)+\frac{28}{\lfloor U+\Delta-7\rfloor!}.
\]

## 1. 主张

\[
 \boxed{\limsup_X\left|G(a)-(4-8a+4ae^{-\gamma}J(U))\right|\le E(a).}       \tag{1}
\]
特别是 \(\limsup_X |[1_{P^-(n)\le Y}F]-8a|\le E(a)+4ae^{-\gamma}J(U)\)，用 [LD12](../../round89/long-divisors/riesz.md) 的整账 \([F]\to 4\)。
右边 \(=19.4a^2+o(a^N)\) 对任意固定 N（\(a\downarrow0\)）。在 \(a=.0075\) 它小于 .002314。

由 [LD31](phase.md) 的**高层正部**上价，而不是由它的最终三层下界单独推出，
\[
 \liminf_X\{B+V_2((a,1])+V_3((a,1])\}>3.85059995-8a-E(a),              \tag{2}
\]
其中 \(V_j(I)\) 把 \(\log_X P^-(n)\) 限于 I。确实，留下的粗层重素部分用 \(O_a(X/Y)\) 个整数各付 \(O_a(1)\)，平方自由的偶层 \(k\ge4\) 为零，五素层非正，奇 \(k\ge7\) 的正部限上小于 .14940005，限制到粗层只会减少。**没有**将 \(V_2((0,a])+V_3((0,a])\) 各自按 \(8a\) 定价。

## 2. 每个 d 的不同预算

展开限粗的 F；故只需奇平方自由的 \(P^-(d)>Y\)（允许 \(d=1\)）。写
\[
 y=\log_Xd,\quad r=\tfrac12-y,\quad
 A=A(d)=\prod_{p\mid d,\ p\le X^\lambda}p,\quad \alpha=\log_X A,\qquad
 z_*=\min(r+\delta,2r+\alpha).
\]
先限 \(r\ge\epsilon>0\)。在 \(d\mid n,\ n+h\) 素的轴上，再排掉所有 \(3\le p\le Y\)；2 自动排除。可在任一固定 \((y,\alpha)\) 小格与 \(\mu(d)\) 固定子族上，用全格共同的 \(X^z,\ z<\inf z_*\) 作筛级。此处只用 [Maynard I v2, Thm 1.1, (1.3)–(1.5)](https://arxiv.org/html/2006.06572v2) 和通常的 Bombieri–Vinogradov；下面说明所得是**绝对误差总和**。

设剩余筛模 e 为奇平方自由、\(P^+(e)\le Y,\ z'=\log_X e\le z\)，\(T=y+z'=1/2+\theta\)。取足够小的固定 \(\sigma>0\) 使 \(z\le\inf z_*-\sigma,\ 4\delta+1.5\sigma<\lambda\)。若 \(\theta<-\sigma/4\) 用 BV。否则
\[
 \log_X(eA)=z'+\alpha\ge 2\theta+\sigma,\qquad \theta\le\delta.
\]
若 \(eA\) 中一素具有指数 \(\ge 2\theta+3\sigma/4\)，就单取它；否则依次乘到首次达到此阈值。所得 \(q_1\mid de\) 的指数 \(w\in[2\theta+3\sigma/4,\lambda]\)。余部 \(q_2=de/q_1\)；三指数检查为
\[
 2T-w\le1-3\sigma/4,\quad 7T+5w\le3.996,\quad19T+w\le9.916 .
\]
按 \((w,T-w)\) 再作有限个足够小的固定格，用上角即可在两个端点 \(X+h,2X+h\) 套该定理，取同一固定剩余 \(h\)。每个 de 唯一恢复 d、e（粗部和光滑部），不选择所有可能的 \(q_1\)，只选一个，故在 d、e 上合计的绝对素数误差为 \(O_{\epsilon,z,C}(X/L^C)\) 对每个固定 C。没有跨符号或跨模相消假设。

## 3. 正负线性筛与极限

具体用 [Tao, 254A Supplement 5, Thm 2, (1)–(13)](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) 的线性筛记 \(\mathcal F(v),f(v)\)。在格内取非负序列 \(P(n+h)\sum_{d\mid n,\ d\ {\rm selected}}1\)；其主质量是
\[
 (\pi(2X+h)-\pi(X+h))\sum_{d\ {\rm selected}}1/\varphi(d).
\]
令 \(g_p=1/(p-1)\) 对奇素、\(g_2=0\)，故 \(0\le g_p\le1/2,\ g_p=1/p+O(p^{-2})\)。任意筛约束 \(e\mid n\) 给主质量乘 \(\prod_{p\mid e}g_p\)，所需余项总额由 §2 给出。主存活积为 \(\mathfrak S_2e^{-\gamma}/(aL)(1+o(1))\)。若记 \(v=z/a\)，则归一每 \(1/\varphi(d)\) 的上下价分别为 \(e^{-\gamma}\mathcal F(v)/a,\ e^{-\gamma}f(v)/a\)。\(v>1\) 用所引定理；\(0<v\le1\) 上界只筛到 \(X^{z/2}\)（比 2），下界取零，即延定义 \(\mathcal F(v)=2e^\gamma/v,\ f(v)=0\)。筛端点的严格号均可用 \(\lfloor Y\rfloor+1/2\) 和缩小级后的连续极限。由该处 (8)–(9) 的延迟方程，
\[
 f(v)\le 1\le\mathcal F(v),\qquad
 \mathcal F(v)-f(v)=2e^\gamma g(v),\quad
 g(v)=\begin{cases}1/v&0<v\le1,\\ \rho(v-1)/v&v>1.\end{cases}              \tag{3}
\]
后式在 \((1,2]\) 显然，之后用 \((v(\mathcal F-f))'=-(\mathcal F-f)(v-1)\) 递推。格内可用非负权 \((1-2y)^2\) 或直接以其上、下角夹；\(\log_n d-y=O(1/L)\) 也可由同一无权上筛处理。固定 \(\epsilon,a\) 先取 X 极限，后使有限格变细、筛级逼近下确界，故可分符号用 \(v=z_*/a\) 的连续价。

靠半点的部分必须先有另一个绝对上包。对 \(|r|\le C_0\log L/L\) 连同 \(d\le\sqrt{2X}\) 超出的部分，用 Brun–Titchmarsh 粗价 \(O(X/(\varphi(d)L))\)；乘回 \(O((\log L/L)^2)\) 再除 H，总和 \(o_a(1)\)，因 \(\sum_{d\le\sqrt{2X},P^-(d)>Y}\mu^2(d)/\varphi(d)=O_a(1)\)。对余下 \(R<r\le2R,\ C_0\log L/(2L)\le R<\epsilon<a\) 的二进段，只上筛到 \(X^{R/8}\)，取筛级 \(X^{R/2}\)，比 4 固定。此时 \(de\le \sqrt X/L^{C_0/4}\)，取足够大常数 \(C_0\)，所有段余项合计用 BV，仍由 de 确定 d、e 和其段。主价每 \(1/\varphi(d)\) 至多 \(O(1/R)\)，再乘 \(O(R^2)\)，总和 \(O_a(\epsilon)\)。故可令 \(\epsilon\downarrow0\)。

在 \(t=y/a\in[0,U]\)，依 [LD2 §3](../../round86/long-divisors/rough.md) 的固定 a 有限卷积，\(\mu(d)/\varphi(d)\)、\(\mu^2(d)/\varphi(d)\) 两个限粗测度分别趋于
\[
 d\rho(t),\qquad dD^+(t)=\delta_0+\omega(t)\,dt.
\]
后一个用全正号；\(t\omega(t)=1+\int_1^{t-1}\omega(x)dx\) 对 \(t\ge2\)，\(\omega=1/t\) 在 \([1,2]\)，此前为 0。其依据是 k 重素数积分 \(\prod dt_i/t_i\) 除以 \(k!\)，乘 \(t=\sum t_i\) 后约一分母，重复素弥散代价 \(O_a(1/Y)\)。将筛函数均换成 1 的基准遂为
\[
 \frac{e^{-\gamma}}a\int_{0^-}^U(1-2at)^2d\rho(t)
 =8ae^{-\gamma}\int_0^U(U-t)\rho(t)\,dt
 =4-8a+4ae^{-\gamma}J(U).
\]
用过 \(t\rho(t)=\int_{(t-1)_+}^t\rho(x)\,dx,\ \int\rho=e^\gamma\)，所以 Fubini 给 \(\int t\rho=e^\gamma,\ \int t^2\rho=\tfrac32e^\gamma\)。

## 4. 误差不能把两种符号分别付满

无条件地，每个符号在任一方向的误差都至多 \(2g(v)/a\)。更好的是，正、负两种误差分别是 \((\mathcal F-1)e^{-\gamma}/a,\ (1-f)e^{-\gamma}/a\)，顺序随方向调换。因此**在共同价 v 下**，若每种符号各自的谐和密度都不超过 c，则总误差至多 \(2c g(v)/a\)，不是 \(4c g(v)/a\)。

具体地，\(\omega(t)\le1\) 且 \(t\ge2\) 时 \(\omega(t)\le.57\)：在 \([2,3]\) 用 \((1+\log(t-1))/t\)，极值检验只需 \(.57e^{.57}>1\)，之后用延迟平均。又 \(\rho(t)\le1/\lfloor t\rfloor!\)，故 \(t\ge6\) 时 \(|\rho'(t)|\le1/720\)。两符号在该段各有密度 \((\omega\pm\rho')/2<.286\)。
记 \(H'=U-t=r/a\)，注意 \((1-2y)^2=4a^2(H')^2\)。

* **通常档** \(r+\alpha\ge\delta\)：\(v=H'+\Delta\)。按符号的非负误差可放大到全部 d，不要求截后仍有符号抵消。\(t\ge6\) 的代价至多
\(8a\cdot.286\int_0^\infty H'^2 g(H'+\Delta)\,dH'=2.288aJ(\Delta)\)，因 \(g=-\rho'\) 在 1 以上。\(0\le t<6\) 全部质量至多 7，且 \(H'^2g(H'+\Delta)\le U/\lfloor U+\Delta-7\rfloor!\)，故至多 \(28/\lfloor U+\Delta-7\rfloor!\)。
* **短小部档** \(r+\alpha<\delta\)：写 \(d=A b\)，\(P^-(b)>X^\lambda,\ \log_X b>.482\)，所以 \(\log_{X^\lambda} b>6\)。固定 A 及其符号，b 的两符号各自的谐和密度在 \(\log_X b\) 上至多 \(.286/\lambda\)。用同一有限卷积或两组互斥素区间上的积测度即可，边界图形对 b 无原子，**不需**逐个增长 A 上的 PNT。A 在 \(s=\alpha/a\) 下的无号质量由 \(\delta_0+1_{s\ge1}ds\) 控制，\(v=2H'+s,\ |d\log_X b|=a\,dH'\)。由此费用至多
\[
 \frac{8a^2\cdot .286}{\lambda}
 \left\{\int_0^\infty H'^2g(2H')dH'
       +\int_1^\infty\int_0^\infty H'^2g(2H'+s)dH'\,ds\right\}
 \le\frac{8a^2\cdot .286}{\lambda}
 \left(\frac{1/2+2e^\gamma}{8}+\frac{3e^\gamma/2}{24}\right)<19.4a^2 .
\]
第一积分代入 \(2H'=v\)，第二换序得 \(\int_0^\infty x^3\rho(x)/(1+x)\,dx/24\)；末用 \(e^\gamma<1.8\)。这证明 (1)。取 \(m=\lfloor b\rfloor\ge1\)，分单位段亦有 \(J(b)\le4(m+1)/m!\)，足给所述任意阶尾。

## 5. 定价与接口

在 \(a=.0075\)，(2) 右边大于 **3.788286**。为比较两个不同的充分门，普通模型删掉的二、三素量至少
\[
 4a+8a\log(2(1-2a)).
\]
第一项直接积分 \(4x(1-x)\,dx/(x(1-x))\)。第二项只取 \(x\le a\) 且最大因子 \(z\ge1/2\)，令 \(t=\log(z/y)\)，积分 \(8/(1+e^t)\) 从 \(-\log(1-2x)\) 到 \(\log((1-2x)/x)\)，得 \(8\log(2(1-2x))\) 后取 x 右端。故 (2) 相对 LD31 的**普通模型诊断**余量增逾 .008368，不是对真素残量多得这笔净值。

例如再沿 [批30 double-mark (1)](../../community/batch30/double-mark.md) 的独立上游输入，保持该处 \(\lambda_0(t)=1_{1/7<t\le2/7}\min(4t^2,.26)\) 及 \(J_2\)，只从 (2) 扣它的整笔上价一次，得
\[
 \liminf\{B+V_2((a,1])-J_2(\lambda_0)+V_3((a,1/7])\}>
 \begin{cases}2.484887,&h=\pm2\text{ 分别},\\
 2.485604,&h=-2\text{ 且取 R93r-A} .
 \end{cases}
\]
后一门的普通模型间隙大于 .014225。尚缺真素残量上界；这不是孪生正下界。

复现 **py -3 -B coarse_check.py**。取 \(N=20000,\ Q=10^{30}\)，\(u_j=Q\) 至 \(j=N\)，之后 \(u_j=\lceil \sum_{i=j-N}^{j-1}u_i/j\rceil\)。由 \(t\rho(t)\) 的积分式及左端矩形，\(u_j/Q\ge\rho(j/N)\) 归纳成立。计算 J 至 14，用 t 的右端与 \(\rho\) 左端，余尾至多 \(32/14!\)；对数只用 atanh 前 50 正项。脚本表的七个结果列依次为 J 上界、总删段绝对误上界、(2) 右边下界、普通删额下界、诊断增量下界、末两门下界（均以 \(10^{-8}\) 为单位）。另核有限指数样本；不以数值代替分布输入。
