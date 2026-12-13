# C　奇实特征的例外零与逐偶数同奇偶配对

本页检验 [行上界稿](C-complete-row-projection.zh.md) 未解决的同奇偶配对。分清两种输入。

* 在不采纳项目 Dirichlet GRH 的传统路线中，下文给出一个条件蕴含。若奇实特征有一列趋近 1 的例外零，则在一列真正的偶数上，粗数同奇偶表示的归一质量趋零，且 [半径稿](C-complete-half.zh.md) 的双合数主项达到特定值。推导不声称这列零存在。
* 在采用项目所给 Dirichlet GRH 的口径下，本文设想的零已被排除。这个例外零障碍不再生效。反向由“没有这种零”推出“同奇偶正量”仍需另一条论证。项目声明与传统输入的区别见 本轮公开资料核对 及[公开独立仓库说明](https://github.com/Goldbach-Proofs/binary-goldbach-chowla#mathematical-statements)。本文没有重新验收该形式化链。

## 1　量词与直接后果

设有奇实本原特征 \(\chi\bmod q\)，\(q\to\infty\)，\(\chi(-1)=-1\)，且 \(L(\beta,\chi)=0\)，满足
\[
 0<\kappa=(1-\beta)\log q\longrightarrow0.
\]
取 \(T=(\log q)/\sqrt\kappa,\ a=\kappa^{1/8}\)。则对这列特征逐个可以选出一个 \(2q\mid N\)，\(T\le\log N\le 2T\)，使
\[
 \boxed{\#\{x+y=N:\ x,y\in I,\ P^-(xy)\ge N^a,\
               \lambda(x)\lambda(y)=1\}
       \ll \kappa^{1/8} U_N .} \tag{1}
\]
这里 \(I=[N/4,3N/4]\)，\(P^-\) 是最小素因子，\(\lambda=(-1)^\Omega\) 用带重数的素因子数，
\[
 U_N=|I|\mathfrak S_N/(\log N)^2,\qquad
 \mathfrak S_N=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
                   \prod_{p\mid N,\ p>2}\frac{p-1}{p-2}.
\]
不要求 \(x,y\) 平方自由。该结论同时压住所有固定正粗度，不声称每个 \(2q\) 的倍数都满足 (1)。因而对全部大偶数给出任意固定正粗度、任意固定正比例的同奇偶配对，都将排除上述零序列。“有一对”或 \(o(U_N)\) 级下界不能直接这样使用。

## 2　例外素数的调和和

仅需以下局部对数导数不等式，在 \(1<\sigma\le 1.1\) 上一致，
\[
 \frac{L'}L(\sigma,\chi)\ge\frac1{\sigma-\beta}-O(\log q). \tag{2}
\]
给出不调用例外零素数定理的证明。非主特征的前缀和至多 \(q\)，故由分部求和，\(L(2+z,\chi)\) 在 \(|z|\le1.8\) 解析且绝对值至多 \(20q\)。中心的绝对值由 Euler 乘积至少为 \(\zeta(4)/\zeta(2)\)。Jensen 公式给出半径 1.5 内的零点连重数共 \(O(\log q)\) 个。取 \(1.35<R<1.5\) 无边界零，对 \(|b|<R,\ L(2+b,\chi)=0\)，用
\[
 B_b(z)=\frac{R(z-b)}{R^2-\bar b z}
\]
逐个消去零点。余函数 \(D(z)=L(2+z,\chi)/\prod_b B_b(z)\) 无零，边界模至多 \(20q\)，且 \(|D(0)|\ge\zeta(4)/\zeta(2)\)。正调和函数 \(\log(21q/|D|)\) 的中心值 \(O(\log q)\)，在 \(|z|\le1\) 的梯度也是 \(O(\log q)\)，由圆盘 Poisson 核在该内盘的导数有界可知。因此在 \(z=\sigma-2\) 上
\[
 \Re\frac{L'}L(\sigma,\chi)
   =\sum_b\Re\frac1{\sigma-(2+b)}+O(\log q).
\]
确实每个 \(B_b'/B_b\) 的另一项 \(\bar b/(R^2-\bar b z)\) 有绝对常数界。所有零点实部至多 1，因而每项实部非负。对充分大的 \(q\)，\(\beta\) 属于此盘，保留它即可。

令 \(\sigma=1+1/T\)。用 \(\zeta\) 在 1 处的展开及 (2)，
\[
 \sum_{n\ge1}\frac{(1+\chi(n))\Lambda(n)}{n^\sigma}
 \le T-\frac1{1/T+1-\beta}+O(\log q)
 \ll T\sqrt\kappa .
\]
全部系数非负。记 \(z=e^{aT}\)，则 \(z>q\)，在 \(z\le p\le e^{2T}\) 上 \(p^{-1/T}\ge e^{-2}\)。因此
\[
 \sum_{\substack{z\le p\le e^{2T}\\ \chi(p)=1}}\frac1p
 \ll \sqrt\kappa/a . \tag{3}
\]
定义坏整数为 \(P^-(x)\ge z\) 且含一枚 \(\chi(p)=1\) 的素因子。取出一枚这样的素因子，余部粗数的调和和由 Mertens 乘积控制，
\[
 \sum_{\substack{x\le e^{2T}\\ x\ {\rm 坏}}}\frac1x
 \ll\frac{\sqrt\kappa}a
       \prod_{z\le p\le e^{2T}}(1-1/p)^{-1}
 \ll \frac{\sqrt\kappa}{a^2}. \tag{4}
\]
允许余部为 1，这一步已包含坏整数本身为素数的情形。

## 3　同一偶数上的上筛与选择

在所有二进 \(X\) 满足 \(e^T\le X,\ 2X\le e^{2T}\) 的档中，共有 \(\gg T\) 档。区间 \([X/4,2X]\) 重叠有界，故由 (4) 至少有一档满足
\[
 \#\{X/4\le x\le 2X:\ x\ {\rm 坏}\}
 \ll \frac{\sqrt\kappa}{a^2}\frac XT. \tag{5}
\]
用调和和先选档很重要，单从 (3) 不能对预先给定的长度 \(X\) 窗口读出 \(X/T\) 尺度。

固定这档并令 \(N=2qm\in[X,2X]\)，\(m\) 的个数为 \(M\asymp X/(2q)\)。每个坏 \(x\) 均与 \(2q\) 互素。计 \(y=2qm-x\) 为正且 \(P^-(y)\ge z\) 的 \(m\)，去掉 \(\ell\nmid 2q,\ \ell<z\) 各自唯一的禁类，得到一致上界
\[
 \ll\ \frac{2q}{\varphi(2q)}\,\frac M{\log z}. \tag{6}
\]
为核实变动模数的常数，取 \(R=z/2\)，
\(H=\sum_{d\le R,(d,2q)=1}\mu^2(d)/\varphi(d)\)。对每个平方自由 \(d\le R,\ (d,2q)=1\)，定义系数 \(\lambda_d^*\) 使
\[
 \sum_{d:\ l\mid d}\lambda_d^*/d=\mu(l)/(\varphi(l)H)
\]
对同支撑上的 \(l\) 成立。反演给 \(\lambda_1^*=1,\ |\lambda_d^*|\le d/\varphi(d)\)。平方 \((\sum_{d\mid 2qm-x}\lambda_d^*)^2\) 覆盖幸存点。每个合并模数的取整误差至多 1，且 \(1/[d,e]=\sum_{l\mid(d,e)}\varphi(l)/(de)\)，故总上界为
\(M/H+O(R^{2+o(1)})\)。所有 \(d\) 不限互素时相应的和至少 \(\sum_{n\le R}1/n\)，因为 \(\sum_{\operatorname{rad}(n)=d}1/n=1/\varphi(d)\)。拆出 \(2q\) 中的素数，代价至多 \(2q/\varphi(2q)\)。又 \(R^{2+o(1)}\le e^{(2+o(1))aT}\)，\(M\gg e^{(1-\sqrt\kappa)T}\)，所以 (6) 成立。略去 \(\ell\mid 2q\) 不会丢失任何上界。

若 \(x+y=N\) 且两数均 \(z\) 粗，则它们均与 \(q\) 互素，有
\(\chi(x)\chi(y)=\chi(-1)=-1\)。若均非坏数，由完全乘法性 \(\lambda(x)=\chi(x),\ \lambda(y)=\chi(y)\)。所以同奇偶配对至少有一侧坏。合并两方向、(5) 和 (6)，所有这些 \(N\) 的中段同奇偶 \(z\) 粗配对总数至多
\[
 \ll M\,\frac{2q}{\varphi(2q)}\frac X{T^2}\,\frac{\sqrt\kappa}{a^3}.
\]
对每个这样的 \(N\)，均有
\[
 \frac{2q}{\varphi(2q)}
 \le 2\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2}
 \ll\mathfrak S_N,\qquad U_N\gg\mathfrak S_N X/T^2 .
\]
因为 \(N^a\ge z\) 且 \(\sqrt\kappa/a^3=\kappa^{1/8}\)，按 \(m\) 平均后有一个确切的 \(N\) 满足 (1)。对该 \(N\) 即使 \(m\) 还有其他素因子，也只会增大归一化所用的奇异因子。

## 4　对双合数主项的实际限制

对 (1) 选出的偶数序列取 [半径稿 §2–4](C-complete-half.zh.md) 的任意共同子列极限。因 \(a\to0\)，每个固定正指数内盒中同奇偶质量为零。实际坐标用 \(\log x\) 或 \(\log y\) 归一时，由 \(x,y\asymp N\) 仍有上述包含。真素数自身指数为 1，故 \(G=0\)。有号尾 \(T_{\rm tail}\) 只在奇数阶 \(m\ge5\) 上非零，因而
\[
 \mathcal S(T_{\rm tail})=\mathcal J(T_{\rm tail},T_{\rm tail})=0 .
\]
这里是对极限测度的支持判断，绝对可积性及小端转移已由半径稿给出。该稿 (6) 随即推出
\[
 \boxed{\mathcal J(C,C)=8-8(3-s)=8(s-2),\qquad
             s=2+4\log2-\pi^2/6.} \tag{7}
\]
固定截断 \(2^{-44}\) 的 \(D_{23,N}\) 最多保留该非负量。确实固定正下界的二、三因子截断可由边际控制及内盒逼近传到共同极限，阈值和相等坐标边界均为零测。因此在选出的序列上
\[
 \limsup D_{23,N}/s^2\ \le\ \frac{8(s-2)}{s^2}
        =.9222072170\ldots .
\]
任意传统无条件的逐偶数 \(\liminf D_{23,N}/s^2>8(s-2)/s^2\) 都将排除上述奇实例外零序列。这是 [先前奇偶模型](C-kernel-independent.zh.md) 数值在例外零假设下的一种算术实现，仅针对主项 (7)。未证明联合极限的每个盒都等于该模型。式 (1) 也没有排除每个偶数仍有少量真素数表示，故上述零假设不能据此反驳哥德巴赫猜想本身。
