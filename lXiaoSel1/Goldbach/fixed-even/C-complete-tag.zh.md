# C　允许权识别大素因子时，一维最优解不再驻定

[先除后展开稿](C-complete-divide.zh.md) 第 3 节只在固定一维连续权中求最优。下文在同一无条件 BV 预算、同一个指定偶数上给出超出该族的严格检验。意义在于厘清最优性范围。数值增量很小，不能排除母题的漏点。

## 1　判据

沿用该稿全部参数，特别是 \(X=N^x,\ R=N^{1/4-x/2}/L^B,\ Z=\log R,\ A=(1-x)/(1/4-x/2)\)。若把该稿第 1 节的 \(\log(4/3)\) 换成 \(0.28768816\)，两个版本的二择一仍成立。依旧要先按 \(\epsilon\) 固定 \(x>0\)。并不主张这是全部平方权能给的最优数。

令 \(\theta=2/3,\ b=1/200\)，\(t_r=\log r/Z\)，
\[
 f(t)=\frac1{A-t},\qquad e_r=1_{\exists \ell\mid r,\ \ell>R^\theta},\qquad w_r=f(t_r)+b e_r
\]
其中 \(\ell\) 为素数。对支撑上的 \(r\) 取 \(y_r(1)=\mu(r)h_1(r)w_r/G_w,\ G_w=\sum_r h_1(r)w_r\)。此时仍有 \(\lambda_1=1,\ |\lambda_r|\ll D(r)\)，故前稿 (1)、(2) 和全模型均适用。只需另算导数和短端。

## 2　给大素因子作标记

写 \(\langle u\rangle=\mathfrak S_N Z^{-1}\sum_r h_1(r)u_r\)，\(u_\ell=\log\ell/Z\)。和式只含 \(r\le R\) 平方自由且与 \(N\) 互素的数。记 \(h=h_1\)，并在 \(u\) 为权向量时定义
\[
 {\cal B}_N(u,v)=\langle (A-t_r)u_rv_r\rangle+
 \left\langle\sum_{\substack{\ell\nmid Nr\\r\ell\le R}}
 \kappa_\ell h(\ell)u_\ell^{*}(u_r v_{r\ell}+v_r u_{r\ell})\right\rangle ,
 \qquad u_\ell^{*}=\frac{\log\ell}{Z}.
\]
以下素数的对数坐标统一写 \(u_\ell^{*}\)，避免与权向量冲突。由前稿第 3 节的导数恒等式，对任意一致有界且 \(\langle w\rangle\) 有正下界的权，
\[
 \frac{\sum_k W(k)F_k}{N\mathfrak S_N}
 =\frac{{\cal B}_N(w,w)}{\langle w\rangle^2}+o(1).
\]
这里 \(\log Y/Z=A+o(1)\)，对角导数中 \(-\log r+O(\log L)\) 的余项除以 \(Z\) 后一致消失。

当 \(e_r=1\) 时唯一写 \(r=\ell a,\ \ell>R^\theta\)，\(a\le R/\ell<\ell\)。前稿的 \(H_N\) 渐近式与 Mertens 给出对连续 \(\psi\)
\[
 \langle e_r\psi(u_\ell^{*},t_a)\rangle
 \longrightarrow \int_\theta^1\frac{du}{u}\int_0^{1-u}\psi(u,v)\,dv . \tag{3}
\]
左端仅在已标记项上读 \(\ell,a\)。严格说，\(a\) 坐标的累积分布 \(H_N(R^v)\mathfrak S_N/Z\to v\) 在整个 \([0,1]\) 一致，由单调性与极限连续；\(\ell\) 坐标的质量 \(\sum h(\ell)\) 在任意 \([\alpha,\beta]\subset[\theta,1]\) 收敛到 \(\log(\beta/\alpha)\)，删去 \(\ell\mid N\) 的损失 \(O(LR^{-\theta})\)。两者乘积测度在三角形边界的极限质量为零，可先用矩形逼近。由此
\[
 \langle e\rangle\to M=\log(1/\theta)-1+\theta,\quad
 \langle f\rangle\to I=\log(A/(A-1)),\quad {\cal B}_N(f,f)\to I+I^2 .
\]

在 \({\cal B}_N(e,e)\) 中已标记的 \(r\) 乘任意允许的素数仍已标记。内和按 Mertens 变为 \(2(1-t_r)+o(1)\) 一致。故
\[
 {\cal B}_N(e,e)\to C=\int_\theta^1\frac{du}{u}\int_0^{1-u}(A+2-3u-3v)\,dv
 =(A+1/2)M-\tfrac34(1-\theta)^2.
\]

对混合项，把含 \(e_{r\ell}\) 的项改按 \(r\ell\) 求和，乘法权 \(h(\ell)\) 正好吸收。于是
\[
 {\cal B}_N(f,e)=
 \left\langle e_r\left[1+\int_{t_r}^1 f(s)ds+
 \sum_{p\mid r}\kappa_p u_p^{*} f(t_r-u_p^{*})\right]\right\rangle+o(1).
\]
最后一和中 \(\kappa_p\) 可换成 1，误差一致 \(O(1/Z)\)。对 \(r=\ell a\)，特出 \(\ell\) 项给 \(u f(v)\)。其余 \(p\mid a\) 写 \(a=pc\)。按 (3) 再分一层，坐标 \(z=\log p/Z\) 的极限权为 \(dz\)，因为 \(\sum_{p\le R^v,p\nmid N}h(p)u_p^{*}=v+o(1)\) 一致。去掉 \(p\mid c\) 的影响 \(\ll\sum_p h(p)^2\log p/Z=o(1)\)，这里用 \(\sum_{p\mid c}h(c)\) 在固定 \(p\) 下至多 \(h(p)H_N(R)\)，求和只随 \(c\) 变动。令 \(v=z+t_c\)，三角形积分给
\(\int_0^v f(u+v-z)dz=\int_u^{u+v}f(s)ds\)。
故
\[
 {\cal B}_N(f,e)\to (1+I)M+E,\quad
 E=\int_\theta^1\frac{du}{u}\int_0^{1-u}
 \left(u f(v)-\int_0^u f(s)ds\right)dv <0.
\]
严格符号由 \(v\le1-u\le u/2\) 及 \(f\) 严格递增且严格凸得到。因而全总价除以 \(N\mathfrak S_N\) 的极限在 \(b=0\) 处对 \(b\) 的导数为 \(2E/I^2<0\)。这已严格否定一维最优权在扩大族内的驻定性。

从全总价扣去 \(k=1\) 模型后，余下总价的倒数为
\[
 U(A,b)=\frac{(I+bM)^2}{I+2b(M+E)+b^2(C-M^2)} .
\]
在 \(A\to4\) 时 \(U(4,1/200)>0.28768816>\log(4/3)\)，有理区间核算见第 4 节。

## 3　短端没有重新出现

令 \(H_u=H_N(R^u)\)，\(\lambda_{d,u}\) 为半径 \(R^u\) 的平权。对 \(d\mid k\le N^\eta<R^\theta\)，新增 \(e\) 部分在反演后贡献
\[
 \frac{b}{G_w}\sum_{\ell>R^\theta,\ \ell\le R,\ \ell\nmid N}
 h(\ell)H_{1-u_\ell^{*}}\,\lambda_{d,1-u_\ell^{*}} .
\]
因为 \(d\) 本身不含该 \(\ell\)，且 \(R/\ell<\ell\)，余因子自动与 \(\ell\) 互素。系数 \(h(\ell)\) 的总和 \(O(1)\)，在 \(1-u_\ell^{*}<3\eta/(1/4-x/2)\) 的区间总和为 \(O_x(\eta)+o(1)\)。故按前稿第 4 节同样用 Cauchy，大半径取平权的短端，极小半径取全模型调和和，得到短端 \(O_x(\eta)+o(1)\)。长端只用 \(Q(1)\ll\mathfrak S_N/L\)，保持原证。先固定 \(x\) 使 \(U(A,b)>0.28768816-\epsilon/2\)，再取 \(\eta\) 充分小，逐行上筛仍给相同的多项式个数推论。

## 4　可重算的常数

在 \(A=4\) 把 \(E\) 积去 \(v\)，展开对数后
\[
 E=\sum_{j\ge1}\frac1{j4^j}\int_\theta^1
 ((1-u)^j-(1-u)u^{j-1})du .
\]
各项非正，截至 \(J\) 后尾绝对值至多 \(2/(3(J+1)4^J)\)。下列标准库代码用有理上下界已通过，浮点数只用于显示。

```python
from fractions import Fraction as F
t,b=F(2,3),F(1,200)
J=30
def logs(k):
 lo=sum(F(1,j*k**j) for j in range(1,J+1))
 return lo,lo+F(1,(J+1)*(k-1)*k**J)
I0,I1=logs(4)
M0,M1=[s-(1-t) for s in logs(3)]
B1=sum(((1-t)**(j+1)/(j+1)-(1-t**j)/j+(1-t**(j+1))/(j+1))/(j*4**j) for j in range(1,J+1))
B0=B1-F(2,3*(J+1)*4**J)
C0,C1=[F(9,2)*s-F(3,4)*(1-t)**2 for s in (M0,M1)]
D0=I0+2*b*(M0+B0)+b*b*(C0-M1*M1)
D1=I1+2*b*(M1+B1)+b*b*(C1-M0*M0)
assert D0>0 and (I0+b*M0)**2/D1>F(28768816,10**8)>I1
print(float((I0+b*M0)**2/D1), float((I1+b*M1)**2/D0),float(I1))
```
