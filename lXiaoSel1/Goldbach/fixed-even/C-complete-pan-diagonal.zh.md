# C　非匹配的两个实际模数族的原始计数上界与平方估计的下限

检验 [实际除数稿第 6 节](C-complete-pan-real.zh.md) 的非匹配构型。下列各量对每个充分大偶数 \(N\) 分别估计。结论有两层。真实双素数变量在这两个窄盒内的非负计数有与各自主项同阶的上界。若用 [乘积均值稿 (3)](C-complete-pan-bv.zh.md) 的平方控制有符号误差，则所需平方界本身在这些盒上失败。

## 1　实际素数与模数

置 \(L=\log N\)，取
\[
 V=N^{.503},\quad M=N^{.497}/2,\quad P=N^{.504},\qquad
 H(T)=[T,1.01T].
\]
令 \(\mathcal V,\mathcal M\) 分别为 \(H(V),H(M)\) 中的真素数。\(y=mn,\ m\in\mathcal M,\ n\in\mathcal V\) 时 \(y\in I\)。对 \(b=2,3\) 两种情形，依次令
\[
 (a_1,a_2)=(.180,.324),\qquad
 (a_1,a_2,a_3)=(.165,.168,.171).
\]
取 \(\mathcal Q_b\) 为所有 \(q=p_1\cdots p_b,\ p_i\in H(N^{a_i})\) 均素且 \((q,N)=1\) 的整数。各素数段严格分离。普通素数定理和 \(N\) 只有 \(O(L)\) 个素因子给出
\[
 \#\mathcal V\asymp V/L,\quad
 \#\mathcal M\asymp M/L,\quad
 \#\mathcal Q_b\asymp P/L^b .
\]
在这些集合内 \(q\in(Q,N^{.505}]\)，\((mn,q)=1\)，\(\varphi(q)\asymp P\)，\(\lambda(q)\) 的绝对值上下有正的固定界，两个族的符号分别正、负，\(\psi(mn)\asymp1\)。符号见实际除数稿第 6 节。

定义
\[
 A_q(m)=\sum_{n\in\mathcal V}1_{mn\equiv N\bmod q},\qquad
 B_q=\#\mathcal V/\varphi(q),\qquad
 \mathcal T_b=\sum_{q\in\mathcal Q_b,m\in\mathcal M}A_q(m),\qquad
 \mathcal H_b=\sum_{q\in\mathcal Q_b,m\in\mathcal M} B_q .
\]
则 \(\mathcal H_b\asymp N/L^{b+2}\)。本文证明
\[
 \boxed{\mathcal T_b\ll\mathcal H_b .}\tag{1}
\]
乘上 \(|\lambda(q)|\psi(mn)\) 的原始计数和相应均值也满足同阶上界。未得到 \(\mathcal T_b\sim\mathcal H_b\) 或相对误差趋零。该窄盒自身的尺度已经是 \(o(N/L^2)\)。把指数区间展宽至固定宽度时，相同的二进盒求和会付出新的对数幂。

## 2　对普通变量的因子施加进程条件

取固定非负光滑 \(W\)，支撑于 \([.95,1.05]\)，在 \([1,1.01]\) 上至少为 1。对每个 \(D\le N^{.008}\) 有
\[
 \sum_{q\in\mathcal Q_b}\sum_{D\mid m} W(m/M) A_q(m)
  =\frac{Z_b}{D}+O(N^{.989}),\qquad
 Z_b=M\widehat W(0)\#\mathcal V\sum_{q\in\mathcal Q_b}\frac1q
 \asymp MV/L^{b+1}. \tag{2}
\]
事实上 \(D\) 小于任意 \(p_i\)，故 \((D,q)=1\)。令 \(u=Dn,\ m=Dm'\)。Poisson 后主项如上，非零频为对 \(q\in\mathcal Q_b,\ u\in D\mathcal V\) 的和
\[
 \frac{M/D}{q}\sum_{f\ne0}\widehat W(f M/(D q))
                  e(f N\bar u/q).
\]
两列系数都是各自支撑集的指示函数，\(u\asymp DV\)，\(q\asymp P\)。用 [中央方块稿 (3)](C-complete-pan-bc.zh.md) 的三线性输入。代入频率 \(P D/M\) 处的尺度，两项幂次分别至多
\[
 .15+.7(.504+.511)+.25\cdot.511=.98825,\qquad
 .875(.504+.511)+.125\cdot.511=.952 .
\]
其余频率 \(F\) 的额外系数至多为 \(s^{17/20}(1+s)^{1/2}\) 和 \(s(1+s)^{1/2}\)，\(s=FM/(PD)\)。乘上 \(W\) 的任意次衰减后二进可和。定理的小幂损失取足够小即得 (2)。只在普通整数 \(m\) 上用光滑主控，尚未把它换为素数。

## 3　对 \(m\) 的非负上筛

令 \(R=\lfloor N^{.004}\rfloor\)，\(G=\sum_{j\le R}\mu^2(j)/\varphi(j)\gg\log R\)。下界由 \(1/\varphi(j)\ge1/j\) 及平方自由数的正密度即得。令
\[
 Y_j=\mu(j)/(G\varphi(j))\quad (j\le R),\qquad
 \rho_d=d\sum_{\substack{j\le R\\d\mid j}}\mu(j/d)Y_j.
\]
则 \(\rho_1=1,\ \rho_d=0\) 在非平方自由数上，且
\[
 |\rho_d|\le \frac d{\varphi(d)},\qquad
 \sum_{d,e\le R}\frac{\rho_d\rho_e}{[d,e]}
 =\sum_{j\le R}\varphi(j)
 \left(\sum_{j\mid d,\ d\le R}\frac{\rho_d}d\right)^2
 =\sum_{j\le R}\varphi(j)Y_j^2=1/G .
\]
第二式使用 \((d,e)=\sum_{j\mid d,e}\varphi(j)\) 及有限反演。

当 \(m\in\mathcal M\) 时，\(m>R\) 为素数，故 \((\sum_{d\mid m,\ d\le R}\rho_d)^2=1\)。对其余 \(m\) 此权非负。用它及 \(W\) 主控 \(\mathcal T_b\)，再将 (2) 用于 \(D=[d,e]\le R^2\)，得到
\[
 \mathcal T_b\le Z_b/G+
 O\!\left(N^{.989}\bigg(\sum_{d\le R}|\rho_d|\bigg)^2\right)
 \ll N/L^{b+2}+N^{.997+o(1)}.
\]
这就证明了 (1)。此处只给上界，筛权没有下界含义。

## 4　平方的实际大小

在同一族上考虑乘积均值稿所用的内层平方
\[
 \Sigma_b=\sum_{q\in\mathcal Q_b}\sum_m W(m/M)
 \left|A_q(m)-1_{(m,q)=1}B_q\right|^2 .
\]
因 \(H(V)\) 的区间长度小于每个 \(q\)，当 \(m\) 为单位时 \(mn\equiv N\bmod q\) 至多有一个 \(n\in\mathcal V\) 命中。当 \(m\) 非单位时无解。因此 \(A_q(m)\in\{0,1\}\)，且 \(B_q\ll V/(PL)=o(1)\)。在命中点平方至少 \(1/4\)，在其余点至多 \(B_q^2\)。由 (2) 取 \(D=1\) 得
\[
 \boxed{\displaystyle
 \Sigma_b\asymp MV/L^{b+1},\qquad
 \frac{\Sigma_b}{MV^2/P}\asymp\frac{P}{V L^{b+1}}
 =\frac{N^{.001}}{L^{b+1}}\longrightarrow\infty .}\tag{3}
\]
上界中额外的 \(O(M\,\#\mathcal Q_b\max B_q^2)\) 已吸收。即使已经将模数限制在单一符号、实际素数乘积的窄盒上，也无法建立所需的平方估计。若第一列取 \(\alpha_m=1_{m\in\mathcal M}\) 而模数列取 \(\gamma_q=\lambda(q)1_{q\in\mathcal Q_b}\)，Cauchy 给出的数值上界本身约为
\[
 \left(\#\mathcal M\sum_{q\in\mathcal Q_b}|\lambda(q)|^2\right)^{1/2}
 \Sigma_b^{1/2}\asymp\frac{M\sqrt{PV}}{L^{b+1}},
\]
远大于该盒主项。

若把内层平方只求真素数 \(m\in\mathcal M\)，也有简单的两分情形。若 \(\mathcal T_b<\mathcal H_b/2\)，则未加权真实偏差本身已达半个主项。否则内层平方至少为 \(\mathcal H_b/8\)，用两列指示权的同一步 Cauchy，上界与 \(\mathcal H_b\) 的比至少为常数倍的 \(\sqrt{PL/V}\)。故不能仅靠缩短平方求和范围证明相对消去。上述论证只排除了这一步平方控制，没有说明实际有符号和必须很大，也没有排除按不同模数盒相互抵消。
