# C　把斜率判据的平方权改成最优连续形状

此处只是一条对每个充分大漏点的必要条件。**没有证明不存在这样的漏点。** 记 \(L=\log N,\ X=N^{1/6}, R=X/L^B,\ Y=N/X,\ Z=\log R\)，B 取充分大固定数。偶数 N 上
\[
 {\cal S}(N)=2\prod_{p>2}(1-1/(p-1)^2)\prod_{p\mid N,p>2}(p-1)/(p-2).
\]
对 \(k<Y,\ (k,N)=1\) 令
\(F_k=\sum_{p+kq=N,\ q>X}\log p\log q\)，p,q 均素，
\(M_k=(N/k-X){\cal S}(kN)\)。
若 N 不能写成两个素数之和，必有
\[
 \max_{2\le k<Y,\ (k,N)=1}\frac{F_k}{M_k}
 \ \ge\ 1+\log(5/4)-o(1)=1.22314355\ldots-o(1).
\]
式中并不要求该 k 固定。下文还可排除 \(k>Y/2\)。不直接沿用平权稿的多项式条数结论。

## 1　对角坐标

以下 d,e,l,r 只取与 N 互素的平方自由数，素数局部参数 \(g(p)=1/(p-1), h(p)=1/(p-2)\)，乘法延拓。取固定正的 \(C^1[0,1]\) 函数 f，\(t_r=\log r/Z,\ G=\sum_{r\le R}h(r)f(t_r)\)。取支撑在 \([1,R]\) 上的唯一系数满足
\[
 y_r=\sum_{d:r\mid d}\lambda_d g(d)=\mu(r)h(r)f(t_r)/G.
\]
由倍数反演，\(\lambda_1=1,\ |\lambda_d|\ll h(d)/g(d)\ll(\log\log N)^C\)。令 \(W(k)=(\sum_{d\mid k}\lambda_d)^2\)，\(W(1)=1\)。若 \(l=[d,e]\)，定义
\[
 Q=\sum_{d,e}\lambda_d\lambda_e g(l)=\sum_r y_r^2/h(r),
\qquad
 D=-\sum_{d,e}\lambda_d\lambda_e g(l)\sum_{p\mid l}(1-g(p))\log p.
\]
恒等式来自 \(1/g((d,e))=\sum_{r\mid (d,e)}1/h(r)\)。

## 2　真实项与模型各自的总量

两者的共同表达式为
\[
 \frac1N\sum_{k<Y,(k,N)=1}W(k)\{F_k\text{ 或 }M_k\}
 =(\log Y)Q+D+o({\cal S}(N)). \tag{1}
\]

**真实项。** 对 \(n=N-p\)，任一 \(q>X\) 的素因子不影响平方权，\(W(n/q)=W(n)\)。所有 p 整除 N 的行总共 \(N^{o(1)}\)，可先不管互素。用 \(\log n=\sum_{a\mid n}\Lambda(a)\)，扣去 \(a\le X\)。余下 \(a>X\) 中非一次幂对总量的影响为 \(O(N^{1+o(1)}X^{-1/2})\)，由 \(\sum_{p^j>X,\ j\ge2}p^{-j}\ll X^{-1/2}\log X\)；这里按整数 n 计至多 \(N/a\) 个倍数，\(W(n)\le N^{o(1)}\)。

展开 W，模数为 l 或 \([l,a]\le R^2X\)。分部求和处理 \(\log(N-p)\)，用[最大型 Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=1)代入素数的等差数列主项。各模 m 的重数系数至多 \(L^{O(1)}\tau(m)^3\)，由 Cauchy、单模平凡上界 \(O(NL^2/m)\) 及 \(\sum_{m\le N}\tau(m)^6/m\ll L^{64}\)，取 B 足够大支付所有对数损失。用 \(\theta\) 替 \(\psi\) 的高次幂亦可用总模数乘 \(\sqrt N L^2\) 后加约数权平均支付。若 \(a\) 与 N 不互素，则原 p 必为 N 的素因子，已含在例外行。

真主项除以 N 为
\[
 Q\left(L-1-\sum_{p^j\le X,\ p\nmid N}\frac{\log p}{\varphi(p^j)}\right)
 -\sum_{d,e}\lambda_d\lambda_e g(l)
 \sum_{p\mid l}(1-g(p))\log p\sum_{1\le j\le\log_p X}p^{1-j}.
\]
第一括号为 \(\log Y+O(1+\log\log N)\)，来自 Mertens 估计及 \(\sum_{p\mid N}(\log p)/p\ll 1+\log\log N\)。第二部分去掉 \(j\ge2\) 的总误差为 \(O(Q)\)，证明在下面。按第 3 节的 Q 量级即得 (1)。

**模型。** 记 \(B_0(k)=1_{(k,N)=1}\prod_{p\mid k,p\nmid N}(p-1)/(p-2)\)。固定 l，\(B_0(lj)=B_0(l)(1*c_l)(j)\)，其中
\[
 \sum_{a\ge1}c_l(a)a^{-s}=\prod_{p\mid N}(1-p^{-s})
 \prod_{p\nmid lN}(1+p^{-s}/(p-2)).
\]
在 \(s=1\) 值为 \(A_l\)，且 \({\cal S}(N)B_0(l)A_l/l=g(l)\)。对 \(y=Y/l\) 展开，利用 \(\sum_{j\le z}(1/j-1/z)=\log z+\gamma-1+O(1/z)\)。对每个 l 得
\[
 \sum_{k<Y,\ l\mid k}M_k/N=
 g(l)\left(\log Y+C_N-\sum_{p\mid l}(1-g(p)^2)\log p\right)
 +O\left(\frac{N^{o(1)}}l (Y/l)^{-1/4}\right),
\]
此处非互素的模型置零。对数导数给 \(C_N=\gamma-1+\sum_{p\mid N}\log p/(p-1)-\sum_{p\nmid N}\log p/(p-1)^2\)。余项由 \(\sum |c_l(a)|a^{-1/2}\le N^{o(1)}\) 支付。因 \(l\le R^2\)，平方权展开后总余项仍为负幂量级。括号的局部系数和 D 相差 \(O(g(p)\log p)\)。

**公共误差引理。** 对 \(p\nmid N\)，令 \(Q_p=\sum_{p\mid[d,e]}\lambda_d\lambda_e g([d,e])\)。从 Q 减去所有 d,e 都不被 p 整除的型，按对角公式得
\[
 Q_p=\sum_{p\nmid r}\frac{2y_r y_{rp}+(1/h(p)-1)y_{rp}^2}{h(r)}
 \quad (y_s=0\text{ 若 }s>R).
\]
故 \(|Q_p|\ll h(p)Q\)，由 f 上下有界且严格为正。于是两处误差均由 \(\sum_p g(p)h(p)\log p<\infty\) 付清，未使用取绝对值后的非对角大和。

## 3　计算并优化总价

写 \(I=\int_0^1 f\)，\(J=\int_0^1 f^2\)。一致有
\[
 \sum_{r\le z}h(r)=\frac{\log z}{{\cal S}(N)}+O((1+\log\log N)^C),\qquad 1\le z\le R.
\]
将 h 与 \(1/n\) 解卷积，Euler 因子为 \(1-p^{-1-s}\)（\(p\mid N\)）或 \((1-p^{-1-s})(1+h(p)p^{-s})\)（其余）。在 \(s=0\) 乘积为 \(1/{\cal S}(N)\)，绝对系数和与绝对系数的一阶对数矩均为 \(O((1+\log\log N)^C)\)。这由 \(\sum_{p\mid N}(\log p)/p\ll 1+\log\log N\) 与 Mertens 乘积界得到。截断后用调和和即得，超过 z 的尾由一阶对数矩控制。因而
\(G\sim Z I/{\cal S}(N),\ Q\sim {\cal S}(N)J/(ZI^2)\)。

代入上节的 \(Q_p\) 等式，含 \(y_{rp}^2\) 的部分对 D 贡献
\[
 -G^{-2}\sum_{r\le R}h(r)f(t_r)^2
 \sum_{p\mid r}(1-2g(p))\log p
 =-\frac{{\cal S}(N)}{I^2}\int_0^1 t f(t)^2dt+o({\cal S}(N)).
\]
此处 \( (1-g(p))(1-h(p))=1-2g(p)\)。交叉部分为
\[
 2G^{-2}\sum_{r\le R}h(r)f(t_r)
 \sum_{p\le R/r,\ p\nmid Nr}g(p)\log p\, f(t_r+\log p/Z).
\]
内和由 Mertens 与分部求和一致等于 \(Z\int_{t_r}^1 f(u)du+O(1+\log\log N)\)。再积一次，交叉部分等于 \({\cal S}(N)+o({\cal S}(N))\)。综上，两个主项除以 \(N{\cal S}(N)\) 均趋于
\[
 1+\frac{\int_0^1(5-t) f(t)^2dt}{I^2}.
\]
**常数 f** 给 \(11/2\)。Cauchy 给该比值中分式的下界 \(1/\log(5/4)\)，取 \(f(t)=1/(5-t)\) 可达。最优性限于此固定分界与连续型函数族。

## 4　漏点的代价

当 N 是漏点，\(F_1=0,\ W(1)=1,\ M_1=(N-X){\cal S}(N)\)。其余 k 的真实总量与模型总量之比为 \(1+\log(5/4)+o(1)\)，故至少一项达到该级别。可排除 \(Y/2<k<Y\) 这一段。确实，展开 \(\sum_{Y/2<k<Y}W(k)B_0(k)/k\)，只差固定倍数的截断相减，主项为 \(O(Q/{\cal S}(N))=O(1/L)\)，局部常数相消，端点取整如前。又 \(F_k\ll N{\cal S}(kN)/k\)，这是在 \(q\le N/k\) 上对 \(q,N-kq\) 双筛、扣小素数后乘 \(L^2\) 的结果（\(N/k\ge N^{1/6}\)，可用[四阻尼稿上筛](../abc-20261212-r4/C/moments.zh.md)）。故此段两侧归一费用均为 \(o(1)\)。

该判据不含 EH 或预印本输入。它要求从一个假想漏点推出另一组必须出现的真实相关性。还没有上界排除这样的相关性，不能用“比值接近 1”替代证明。
