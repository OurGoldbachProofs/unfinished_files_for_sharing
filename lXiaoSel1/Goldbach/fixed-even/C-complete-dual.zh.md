# C　完整补数两侧的真素性与双乘积缺额

[完整平方权](C-complete-whole.zh.md) 给出「一个真素数加一个乘积」的超额要求。再把同一平方权放到另一侧，可以在不预设任何双乘积渐近式的情况下，证明同一偶数上「两个乘积」必须出现相反方向的缺额。两侧同时使用时，真素数上的权严格等于 1，这一步可以检出 [粗整数对照](C-complete-rough.zh.md) 所丢失的信息。

## 1　可直接检验的判据

取 \(L=\log N\)，\(I\subset[N/4,3N/4]\) 为任意区间，\(H=|I|\ge N/(4L^{A_0})\)，\(A_0\ge0\) 固定。沿用完整平方权稿的 \(\mathfrak S_N\) 和 [完整计数稿](C-complete-simplex.zh.md) 的有序单纯形 \(\Delta_j\) 及测度 \(d\nu_j=du_1\cdots du_{j-1}/\prod_i u_i\)。

对 \(m,n\ge2\) 和 \(B\subset\Delta_m,\ C\subset\Delta_n\)，定义 \(D_I(B,C)\) 为下列**完整的真实乘积计数**
\[
 x=p_1\cdots p_m\in I,\qquad y=q_1\cdots q_n=N-x,\qquad
 p_1<\cdots<p_m,\quad q_1<\cdots<q_n ,
\]
全部因子为真素数，并要求 \((\log p_i/\log x)_i\in B,\ (\log q_i/\log y)_i\in C\)。每个 \(x\) 由唯一分解至多数一次。计数不附加 \((x,N)=1\) 条件。

任意固定 \(0<\epsilon<1/9\)，存在 \(a,c,\delta_*>0\)，整数 \(M\ge2\)。对每个充分大偶数 \(N\) 和上述任一 \(I\)，若 \(p\in I,\ p+q=N\) 的有序二素数表示少于 \(c H\mathfrak S_N/L^2\)，就有以下两个同时成立的要求。

- 同一 \(I\) 上满足完整平方权稿的 \(4/3-\epsilon\) 单乘积超额结论。
- 存在 \(2\le m,n\le M\)，每个步长 \(1/L\le\delta\le\delta_*\) 下至少 \(c\delta^{2-m-n}\) 个完整网格盒对 \(B,C\)，满足
\[
 D_I(B,C)<(8/9+\epsilon)\,
 \frac{H\mathfrak S_N}{L^2}\nu_m(B)\nu_n(C). \tag{1}
\]
各侧的最小坐标及相邻坐标间距均大于 \(a\)。网格分别取前 \(m-1\)、\(n-1\) 坐标的半开正方网格。若一批非空有限个 \(I\) 都满足低计数条件，可统一选择 \(m,n\)，使每个入选盒对在这批区间中至少 \(c\) 的比例上满足 (1)。

这是对每个单独 \(N\) 的条件结论。尚未证明出现缺额与超额互相矛盾。要单凭缺额排漏，一个足够输入是在预先固定的有限分离网格中，所有此类双乘积完整计数的下界均严格超过 (1) 的右端。本文不声称已有这一下界。

## 2　全整数双侧平方权

沿用完整平方权稿的固定 \(\alpha>0\)、\(\rho=1/4-\alpha/2,\ R=N^\rho/L^{B_0}\) 及平权 \(W\)，记 \(Q=1/H_N(R)\sim \mathfrak S_N/(\rho L)\)。这里要估计
\[
 \mathcal B=\sum_{\substack{x\in I\cap\mathbb Z\\(x,N)=1}}W(x)W(N-x).
\]
展开 \(W(x)=\sum_{d\mid x}\beta_d\) 后，每个 \(d,e\) 都是与 \(N\) 互素的平方自由数。若 \((d,e)>1\)，整除 \(x\) 和 \(N-x\) 的两个条件不相容。其余情形按 CRT 加 \((x,N)=1\) 容斥可得
\[
 \mathcal B=H\frac{\varphi(N)}N\sum_{(d,e)=1}\frac{\beta_d\beta_e}{de}
 + O(R^4 N^{o(1)}).
\]
每对的取整误差至多 \(\tau(N)\)，\(\sum|\beta_d|\le R^2 N^{o(1)}\)。由于 \(R^4\le N^{1-2\alpha}\)，误差为 \(o(H/L^2)\)。

以下用有限个独立的 Bernoulli 随机变量精确计算主项。只看 \(\ell\le R,\ \ell\nmid N\) 的素数。取随机平方自由数 \(A,B\)，两数独立，对每个数，各素数独立以 \(g(\ell)=1/(\ell-1)\) 的概率出现。则 \(\mathbb E W(A)=\mathbb E W(B)=Q\)。对每个 \(\ell\)，CRT 对 \(x,N-x\) 的两侧整除指标给出的 \((0,0),(1,0),(0,1),(1,1)\) 概率依次为
\[
 \frac{\ell-2}{\ell},\quad \frac1\ell,\quad \frac1\ell,\quad 0 .
\]
前三者各为独立模型对应概率的
\(\kappa_\ell^{-1}=(\ell-1)^2/(\ell(\ell-2))\) 倍。因此
\[
 \sum_{(d,e)=1}\frac{\beta_d\beta_e}{de}
 =\prod_{\ell\le R,\ell\nmid N}\kappa_\ell^{-1}\,
 \mathbb E\big[W(A)W(B)1_{(A,B)=1}\big]
 \le \prod_{\ell\le R,\ell\nmid N}\kappa_\ell^{-1} Q^2.
\]
直接相乘得
\[
 \frac{\varphi(N)}N\prod_{\ell\nmid N}\kappa_\ell^{-1}=1/\mathfrak S_N .
\]
这已足够给出以下所需的上界。实际上去掉随机变量的互素限制只损失 \(o(Q^2)\)。由 [完整平方权稿](C-complete-whole.zh.md) 的折叠公式，
\(\mathbb E[W(A)\mid\ell\mid A]=Q_\ell\le Q\)，且对任意固定 \(\ell\nmid N\) 有 \(Q_\ell/Q\ll\log\ell/L\)。所损失的相对量至多 \(\sum_{\ell\le R,\ell\nmid N}g(\ell)^2(Q_\ell/Q)^2=o(1)\)，先取固定截点再用 \(\sum g(\ell)^2<\infty\)。故
\[
 \mathcal B=(\rho^{-2}+o(1))H\mathfrak S_N/L^2 . \tag{2}
\]

## 3　真实的两侧扣除

若 \(x\) 是 \(I\) 中的真素数，则 \(x>R\)，从而 \(W(x)=1\)。用完整平方权稿 (3) 并利用 \(\log x=L+O(1)\) 和非负性，
\[
 \sum_{\substack{x\in I,\ x\ {\rm prime}\\(x,N)=1}} W(x)W(N-x)
 =(\rho^{-1}+o(1))H\mathfrak S_N/L^2 .
\]
对 \(N-x\) 是真素数同样成立，取反射区间 \(N-I\) 即可。两者交集的权是 1，若 \(p+q=N,\ p\in I\) 的有序计数低，则交集至多 \(cH\mathfrak S_N/L^2\)。因而 (2) 中两边都为合数的总量至多
\[
 (\rho^{-2}-2\rho^{-1}+c+o(1)) H\mathfrak S_N/L^2 . \tag{3}
\]
此处只在交集中加回一次。两边的次序始终由 \(x\in I\) 指定，即使区间关于 \(N/2\) 对称也不另除以 2。

## 4　双侧合数基准与缺额传递

取 \(\Psi_j\) 如完整平方权稿第 4 节。它是完整补数权在 \(j\) 个分离素因子上的极限。由该稿的独立整数模型 (5) 扣去真素数的 1、再用 (6) 排除任意不超过 \(N^\alpha\) 的小因子及平方因子，可选取 \(M=\lfloor1/\alpha\rfloor\) 与各侧相同的分离闭域 \(D_j\subset\Delta_j\)，使
\[
 T:=\sum_{j=2}^M\int_{D_j}\Psi_j\,d\nu_j
 \ge \rho^{-1}-1-O(\alpha).
\]
确实固定 \(\alpha\) 后可取边界带和相等坐标邻域足够小，使额外损失至多 \(\alpha\)。其余 \(O(\alpha)\) 常数在 \(\alpha\downarrow0\) 时一致。此处只取两个边际的模型测度乘积作比较量，不把实际双乘积计数当作独立。

在 \(\alpha\downarrow0\) 时，
\[
 \frac{\rho^{-2}-2\rho^{-1}}{(\rho^{-1}-1)^2}\longrightarrow\frac89 .
\]
所以先选 \(\alpha\) 很小，再选 \(c\) 很小，(3) 的归一化上界小于 \((8/9+\epsilon/4)T^2\)。把 \(T^2\) 展成有序的积分乘积和。对每个 \(m,n\) 只留完全落在 \(D_m\times D_n\) 内的网格盒，在每盒上取 \(\Psi_m\Psi_n\) 的下确界并减去统一的 \(o(1)\)，最后取正部记 \(h_{B,C}\)。由完整平方权稿的一致逼近，对盒中每个真实组合均有 \(W(x)W(y)\ge h_{B,C}\)。由于 \(\Psi_m,\Psi_n\) 连续有界、各域边界为有限片超平面，取 \(\delta_*\) 充分小，所有允许的 \(\delta\) 都有
\[
 \sum_{m,n}\sum_{B,C}h_{B,C}\nu_m(B)\nu_n(C)
 \ge T^2-O_\alpha(\delta_*)-o(1).
\]
若 \(x\) 与 \(N\) 有公因子，因两边都是分离大素因子乘积，该公因子至少含某个 \(\ell\mid N,\ \ell>N^a\)。全部此类 \(x\) 至多 \(O(LN^{1-a})=o(H/L^2)\)，故可将 (3) 用于没有互素限制的完整计数。这里无需任何双乘积逐盒上筛。

写 \(\widehat D_I=L^2 D_I/(H\mathfrak S_N)\)。由 (3) 和上面的下矩形和估计，取 \(\Gamma=8/9+\epsilon/2\)，有固定正下界
\[
 \sum_{m,n}\sum_{B,C} h_{B,C}
 [\Gamma\nu_m(B)\nu_n(C)-\widehat D_I(B,C)]\gg_\epsilon1 . \tag{4}
\]
若要在所有网格上统一 \(m,n\)，先把 (3) 中的归一实际总量按 \(D_m\times D_n\) 分配，按精确 \(W(x)W(y)\) 加权。对任意一批低计数区间取平均，总上界相同。将 \((8/9+\epsilon/3)\int_{D_m}\Psi_m\,d\nu_m\int_{D_n}\Psi_n\,d\nu_n\) 减去各自所分得实际量，先选一个差有固定正下界的 \(m,n\)。再对这一对使用上面的下矩形和，便得到只含这一对和平均计数的 (4)。没有按网格重新选择阶数。

每个正贡献至多 \(O_\alpha(\delta^{m+n-2})\)，故至少 \(\gg\delta^{2-m-n}\) 个盒对满足平均 \(\widehat D_I(B,C)<\Gamma\nu_m(B)\nu_n(C)\)。对各盒用真实计数非负，立刻有至少 \(1-\Gamma/(8/9+\epsilon)\) 比例的区间满足 (1)。这证明双侧缺额结论。单乘积超额用原稿并统一取小常数即可。

## 5　和此前对照的精确区别

上述扣除需要真素数上的 \(W(p)=1\)。粗整数稿的抽样在同一条件下做不到这一点。记其权为 \(\Omega_N(N-x)\ll\log z=o(L)\)。在中段，粗整数抽样对 \(x\in\mathcal A_N\) 的双侧总量的期望至多
\[
 \sup_{x\in I}\frac{\Omega_N(N-x)}{\log x}\,\mathcal B
 =o(H\mathfrak S_N/L^2).
\]
这是因为每个入选点与 \(N\) 互素。可在那一次 Hoeffding 事件清单加入 \(W(x)W(N-x)\) 的区间和，单点幅度至多 \(N^{o(1)}\)，用偏差 \(N^{2/3}\) 即可同时覆盖所有区间。所得典型对照仍满足原稿条件，却无法达到真素数必须贡献的 \((\rho^{-1}+o(1))H\mathfrak S_N/L^2\)。这指出了原来抽样机制失效的具体新增观测，不推断任意其他对照都不可能。
