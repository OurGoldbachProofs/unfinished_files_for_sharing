# C　半径 \(1/2\) 的线性权、精确等距式与三因子主项

本稿取对称中段 \(I=[N/4,3N/4]\)，以避免两方向的记号差异。\(N\) 是趋于无穷的偶数，\(H=|I|,\ L=\log N,\ U=H\mathfrak S_N/L^2\)。沿用 [有序单纯形](C-complete-simplex.zh.md) 与 [条件行和](C-conditioned-rows.zh.md)。不假设 GRH 或超过 \(1/2\) 的分布水平。新的线性形状在合数上可以变号。它严格去掉所有偶数个素因子且至少四个的项，把三因子目标的剩余问题集中在奇数阶尾的两个真实相关量上。尚未给出足以完成三因子缩减的尾界。

## 1　连续权与精确积分

令 \(\nu=\delta_{(1)}+\sum_{m\ge2}\nu_m\)，其中 \(\nu_m\) 在 \(0<u_1<\cdots<u_m,\ \sum u_i=1\) 上的密度为 \(du_1\cdots du_{m-1}/\prod u_i\)。对 \(f\in C^{1,1}[0,1]\) 定义
\[
 F_f(\mathbf u)=\sum_{S\subseteq\{1,\ldots,m\}}(-1)^{|S|}f\!\left(\sum_{i\in S}u_i\right).
\]
有
\[
 \int F_f\,d\nu=-f'(0),\qquad
 \int F_f F_g\,d\nu=\int_0^1 f'(t)g'(t)\,dt. \tag{1}
\]
两式均绝对可积。第一式中导数指右导数。

先证指数 \(f(t)=e^{-zt},g(t)=e^{-wt},\ z,w>0\)。此时 \(F_f=\prod_i(1-e^{-zu_i})\)。将总和 1 改成 \(x>0\)，单因子原子质量改为 \(1/x\)。对 \(x\) 作 Laplace 变换，排序等效于无序积分除以 \(m!\)。对两个形状的乘积得到
\[
 \exp\int_0^\infty e^{-st}(1-e^{-zt})(1-e^{-wt})\frac{dt}{t}-1
 =\frac{(s+z)(s+w)}{s(s+z+w)}-1
 =\frac{zw}{s(s+z+w)}.
\]
单形状则为 \(z/s\)。按正项换序，逆变换给出 \(\int_0^x f'g'\) 和 \(z\)，在正 \(x\) 上逐点成立，因为指数情形各阶积分在紧区间上连续且一致可和（用 \(1-e^{-zu}\le zu\)）。由线性与 \(e^{-t}\) 的多项式在 \(C^1[0,1]\) 中稠密，第二式推广到一般 \(C^1\) 函数，极限由每一固定阶上逐点收敛识别。相同证明给出总和为任意 \(0<x\le1\) 的版本。

为控制一阶绝对值，在 \(0<b<1/2\) 时标记一个 \(t\le b\) 的因子，其余因子总和为 \(1-t\)。新函数是 \(f(v)-f(v+t)\)，由平方等距
\[
 \int_{\min u_i\le b} F_f^2\,d\nu
 \le\int_0^b\frac{dt}t\int_0^{1-t}|f'(v)-f'(v+t)|^2\,dv
 \le \tfrac12\operatorname{Lip}(f')^2 b^2. \tag{2}
\]
而 \(\nu(\min u_i\ge b)\le1/b\)。确实用 \(\sum u_i=1\) 选定一个因子消去分母，其余因子独立放宽到 \([b,1]\)，求和至多 \(\exp(\log(1/b))\)。在 \((b/2,b]\) 上 Cauchy 后绝对值成本 \(O(\sqrt b)\)，二进求和可控。将 \(f(e^{-t})\) 型的逼近严格地写成在 \(y=e^{-t}\) 坐标中逼近 \(f(-\log y)\)，可先延拓和光滑化，再以多项式同时逼近二阶以下导数，保持统一有界的导数 Lipschitz 常数。因此一阶式亦可传递，得到 (1)。

以下取
\[
 f(t)=(1-2t)_+^2,\qquad F=F_f .
\]
每个偶数 \(m\ge4\) 上 \(F=0\)。把 \(S\) 与补集配对，两项合成同一符号乘 \((1-2\sum_{i\in S}u_i)^2\)，故为次数 2 多项式的 \(m\) 阶差分的一半。\(m=1\) 时 \(F=1\)，\(m=2\) 时 \(F=4u_1(1-u_1)\)。\(m=3\) 时若 \(u_3\ge1/2\)，\(F=8u_1u_2\)，其余为 \(F=1-\sum_i(1-2u_i)^2\)。故第 2、3 阶均非负。

记 \(C=F1_{m=2,3},\ T=F1_{m\ge4}\)，即 \(T\) 只含奇数阶 \(m\ge5\)。则
\[
\begin{aligned}
 \int F\,d\nu&=4,\qquad \int F^2\,d\nu=8/3,\\
 s:=\int C\,d\nu&=2+4\log 2-\pi^2/6,\qquad
 \tau:=\int T\,d\nu=1-4\log 2+\pi^2/6,\\
 \int T^2\,d\nu&=7-\tfrac{16}3\log 2-\pi^2/3
 =0.0133469033\ldots .
\end{aligned} \tag{3}
\]
其中 \(s=3.1276546553\ldots,\ \tau=-0.1276546553\ldots\)。数值仅用于阅读。第 2 阶两项积分为 \(2,4/3\)。第 3 阶在 \(u_3\ge1/2\) 部分以 \(t=u_1+u_2\) 积分，两项为 \(4(\log 2-1/2)\) 和 \((16/3)(\log 2-2/3)\)。在 \(u_3<1/2\) 时令 \(x_i=1-2u_i\)，则 \(\sum x_i=1\)，写 \(P=x_1x_2+x_1x_3+x_2x_3\)，\(F=2P\)。去掉排序并除以 6，利用 \(\sum(1-x_i)=2\) 及对称性，两项分别是
\(\int P/((1-x_1)(1-x_2))\) 及 \(\int 2P^2/((1-x_1)(1-x_2))\)，在 \(x_1,x_2\ge0,\ x_1+x_2\le1\) 上积分。逐项用
\[
 \int\frac{x_1^i x_2^j\,dx_1dx_2}{(1-x_1)(1-x_2)}
 =\zeta(2)-\sum_{a=1}^{i}a^{-2}-\sum_{b=1}^{j}b^{-2}
 +\sum_{\substack{0\le a<i\\0\le b<j}}\frac{a!b!}{(a+b+2)!}
\]
（直接把两个分子各写成 \(1-(1-x)\sum_{a<i}x^a\)）得到 \(2-\zeta(2)\) 和 \(2\zeta(2)-28/9\)。合并即为 (3)。

## 2　真实计数的极限及边际上界

按 \(x+y=N,\ y\in I\) 计有序对，必要时去掉 \((x,N)>1\)。对 \(x\) 合数、\(y\) 真素数的组合，记除以 \(U\) 后的极限测度为 \(\mathcal S\)；对两侧均合数的记为 \(\mathcal J\)，对两侧均真素数的极限归一量记为 \(G\)。这些极限不预设唯一。任取偶数序列，按各固定阶及远离零坐标的紧集抽取共同子列。平方因子及与 \(N\) 有大公因子的点在每个这种区域只有 \(O(N^{1-a}\log N)\) 个，\(a>0\) 固定，可忽略。相等坐标薄带由 [双侧边际上界](C-complete-split.zh.md) 第 3 节控制。对称区间保证交换 \(x,y\) 后仍是同一计数。

由条件行稿对 \(x\) 固定分离盒、在 \(y\) 上用半径 \(N^\rho/L^{B_0}\) 的平方权，\(\rho<1/4\)，得到
\[
 \mathcal S\le4\nu,\qquad
 \mathcal J(dx,\{\min u_i(y)\ge b\})\le (2/b)\nu(dx)
 \quad (0<b<1/2). \tag{4}
\]
第一式使 \(\rho\uparrow1/4\)，第二式取 \(\rho=b/2\)，因为 \(y\) 的每个素因子大于筛权半径时 \(W_\rho(y)=1\)。先用于固定内盒，再用正测度逼近。相同上界在交换两侧后成立。它们也保证上述紧集上的取列有界。极限可能在某些双侧关系上有奇异部分，不需要假设对乘积测度有密度。

## 3　真实单侧与逐行的线性权转移

直接把模型的 \(L^2\) 小量替换成真实尾界是不合法的。以下采用反演的线性权和有预留的 CRT。固定小 \(h>0\)，取 \(r=1/2-3h\) 及
\(f_r(t)=(1-t/r)_+^2\)。在 [平权稿](C-complete.zh.md) 的对角坐标中，\(l\le N^r\) 平方自由且与 \(N\) 互素，取
\[
 y_l=\mu(l)h_1(l)\frac{\mathfrak S_N}{L}[-f_r'(\log l/L)],\qquad
 y_l=\sum_{d:\,l\mid d}\lambda_d g_1(d),\qquad
 A_r(n)=\sum_{d\mid n}\lambda_d.
\]
此处 \(h_1(\ell)=1/(\ell-2),\ g_1(\ell)=1/(\ell-1)\)。有限反演给
\[
 \lambda_d=\mu(d)D(d)\frac{\mathfrak S_N}{L}
 \sum_{\substack{j\le N^r/d\\(j,Nd)=1}} h_1(j)[-f_r'(\log(dj)/L)] .
\]
\(j\) 仍平方自由。故 \(|\lambda_d|\ll_h D(d)\)，且 \(\lambda_1=1+o(1)\)。在全部素因子 \(\ge N^\eta\) 的平方自由 \(n\asymp N\) 上，固定 \(\eta>0\)，有 \(A_r(n)=F_{f_r}(\mathbf u(n))+o(1)\) 一致。这由 \(H_N(N^v)\mathfrak S_N/L\to v\) 的一致性、分部求和及 \(D(d)=1+o(1)\) 得到。定义时不强制 \(\lambda_1\) 精确为 1。

用普通最大型 BV 展开 \(A_r(x)\)，外层为真素数 \(y\in I\)，主项由 \(\sum_d\lambda_d g_1(d)=y_1=(2/r)\mathfrak S_N/L\) 给出。素数计数的主项要用 \(\int_I dt/\log t\)，可由分部求和在各进程上先提取该公共因子，不能在有符号权内逐项以相对误差求和。因此
\[
 U^{-1}\sum_{y\in I,\ y\ {\rm prime}} A_r(N-y)=2/r+o(1).
\]
对 \(x\) 取固定分离合数盒 \(B\) 的一行，改用条件行稿的乘积 BV，在 \(y\) 上展开 \(A_r(y)\)，同理得到
\[
 U^{-1}\sum_{x\in E_B} A_r(N-x)=(2/r)\nu(B)+o(1)
\]
其中始终有 \(N-x\in I\)。两式中的有公因子例外按上文可忽略。

**排除小因子处的真实逃逸。** 令 \(0<\delta<h/4\)，考虑 \(x\) 的最小素因子属于 \((N^\delta,N^{2\delta}]\)，且 \(y\) 是真素数或固定分离乘积，最小素因子大于 \(N^h\)。给定分离盒时预先选 \(h\) 小于其最小坐标下界的一半。平权 \(W_h(y)=1\)。在 \(x\) 的小因子 \(\ell\le N^{2\delta}\) 上折叠 \(A_r\)，得到平方型 \(A_r^2\) 的条件对角量
\[
 Q_\ell\le
 \left(\frac{\mathfrak S_N}{L}\right)^2
 \sum_{l\le N^r}h_1(l)
 \left| f'_r(\log l/L)-f'_r(\log(l\ell)/L)\right|^2
 \ll_h \frac{\mathfrak S_N}{L}\left(\frac{\log\ell}L\right)^2 .
\]
这里 \(f'_r\) 在端点连续归零，故支撑边界也有同一估计。按 [双侧 CRT](C-complete-dual.zh.md) 对全整数和 \(A_r(x)^2 W_h(y)1_{\ell\mid x}\) 取上界。展开的联合模数及重数和至多 \(N^{2r+2h+2\delta+o(1)}\)，有固定幂余量。取整误差在除以 \(U\) 后为 \(O_h(N^{-c_h})\)。主项可去掉独立模型中的互素限制，故除以 \(U\) 后至多常数乘
\[
 \frac{L^2}{\mathfrak S_N^2}
 \left(\sum_{\ell\le N^{2\delta},\ell\nmid N}g_1(\ell)Q_\ell\right)
 \frac{\mathfrak S_N}{h L}
 \ll_h \delta^2 .
\]
在同一带上，点数除以 \(U\) 为 \(O_h(1/\delta)\)，因为可用半径 \(N^{\delta/2}\) 与 \(N^h/L^{B_0}\) 的两侧平方权上筛。即使 \(\delta\) 随 \(N\) 变小，仍有 \(H_N(z)\ge H_2(z)/D(N)\gg (1+\log z)/\mathfrak S_N\)，将 \(H_2\) 中每项的 \(N\) 素因子提出即可。故 Cauchy 给该带的 \(A_r\) 绝对质量 \(O_h(\sqrt\delta)+O_h(N^{-c_h/2}/\sqrt\delta)\)。只需累计到 \(\delta\asymp1/L\) 覆盖全部可能的素因子，余项仍为 \(o(1)\)。

所以先固定 \(h\)，再令小端截点趋于零，可把前述两式传给真实极限，因素数上的 \(A_r=1+o(1)\) 得
\[
 \mathcal S(F_{f_r})+G=2/r,\qquad
 \mathcal J(1_B\otimes F_{f_r})+\mathcal S(B)=(2/r)\nu(B).
\]
这里 \(\mathcal S,\mathcal J\) 的自变量只取合数阶。为令 \(h\downarrow0\)，单侧用 (4) 和模型 (2) 的一致绝对尾。固定盒 \(B\) 的第二式交换 (4) 的两侧，因 \(B\) 位于某个 \(\min u_i\ge b\) 内，得到同样的一致绝对尾。故
\[
 \boxed{\mathcal S(F)=4-G,\qquad
 \mathcal J(1_B\otimes F)=4\nu(B)-\mathcal S(B).} \tag{5}
\]

## 4　真实双侧、剩余相关量与界限

在 \(\min\mathbf u\in(a,2a],\ \min\mathbf v\in(b,2b]\) 的双带上，(2)、(4) 及 Cauchy 给
\[
 \int |F(\mathbf u)F(\mathbf v)|\,d\mathcal J
 \ll\sqrt{\frac{a^2}b\frac{b^2}a}=\sqrt{ab}.
\]
各带按二进求和收敛，所以可将 (5) 的 \(1_B\) 替换为 \(F,C,T\)。于是
\[
 \mathcal J(F,F)=8+G,\qquad \mathcal J(T,F)=4\tau-\mathcal S(T)
\]
以及所需的精确恒等式
\[
 \boxed{G=\mathcal J(C,C)-8+8\tau-2\mathcal S(T)-\mathcal J(T,T).} \tag{6}
\]
这里 \(\mathcal J(C,C)\) 两侧都只取 2、3 个素因子，权严格非负。余下 \(\mathcal S(T)\) 只含一个真素数与奇数个至少 5 因子的配对，\(\mathcal J(T,T)\) 两边均为这样的奇数阶。没有第 4 阶或其他偶数高阶未知项。

若要恢复 [低阶稿](C-low-degree.zh.md) 的 96.9% 型条件，改用这里的 \(C\) 加权基准 \(s^2\)，足够但未证的另一项条件是
\[
 2\mathcal S(T)+\mathcal J(T,T)<.969s^2-8+8\tau
\]
并具有固定余量，且 \(\mathcal J(C,C)\ge.969s^2\)。两项均需对同一固定偶数的极限成立。数值优化不能把该第二条件删掉。由 (2)、(4) 已有绝对收敛和幂次截断，尚未达到使尾部自动满足这条常数预算的上界。模型中的 \(\int T^2\,d\nu\) 不能直接充当 \(\mathcal J(T,T)\) 的上界。
