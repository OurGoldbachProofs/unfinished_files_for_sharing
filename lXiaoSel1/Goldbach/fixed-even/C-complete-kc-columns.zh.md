# C　KC 标记上的逐列真素数上界与绝对平均

使用项目 Dirichlet GRH 和 [KC 标记稿](C-complete-kc-marked.zh.md) 第 1 节列出的主仓输入。下文保留末列系数的任意性，先把整数除数和化成可以对每个 \(z\) 使用的主项，再从非负平方权中扣去分离合数盒。仍须保留标记，不识别某个指定斜率的素数分布。

## 1　结论及记号

令 \(N\) 为充分大偶数，\(L=\log N,\ I=[N/4,3N/4]\)，\(|I|=N/2\)。沿用 [KC 标记稿第 1 节](C-complete-kc-marked.zh.md) 的一组合法素数带 \((e^{\lambda_i},e^{2\lambda_i}]\)，去除 \(p\mid N\)，固定 \(0<\alpha<\beta<1/2,\ L^\alpha\le\lambda_i\le L^\beta,\ 7\lambda_i\le\lambda_{i+1}\)，每带取一枚。乘积集合为 \(\mathcal A\)，\(V=\sum_{a\in\mathcal A}1/a=(\log 2)^k+o(1)\)。固定 \(k\ge k_0\)，同前稿选择 KC 双线性式中的节省指数 30。以下估计在这些带上一致。

对正整数 \(z\)，只在 \((z,N)=1\) 上求和，定义
\[
 K_z=\#\{a\in\mathcal A:N-az\in I\},\qquad
 P_z=\#\{a\in\mathcal A:N-az\in I,\ N-az\text{ 素数}\},\qquad
 M_z=K_z\mathfrak S_{Nz}.
\]
\(\mathfrak S_m=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,\ p\mid m}(p-1)/(p-2)\) 对偶数 \(m\) 定义。记 \(\mathcal M(c)=\sum_z c(z) M_z\)。

**单侧上界。** 对每个固定 \(\epsilon>0\)，一致于任意 \(0\le c(z)\le1\)，有
\[
 \boxed{\displaystyle
 \sum_z c(z)P_z
    \le (1+\epsilon)\mathcal M(c)/L + O_\epsilon(N L^{-8}).}        \tag{1}
\]
特别地，\(\sum_z(P_z-(1+\epsilon)M_z/L)_+\ll_\epsilon NL^{-8}\)，因为可在看过 \(P_z\) 后选取正部的指示。这里和后文的常数还可依赖固定的带参数和 \(k\)。

**绝对平均。** 有
\[
 \boxed{\displaystyle
 \sum_z |P_z-M_z/L|=o(N/L),\qquad
 \sum_{z\ {\rm prime}}|P_z-K_z\mathfrak S_N/L|
                =o(\mathfrak S_N N/L^2).}                         \tag{2}
\]
第二式单独控制素数 \(z\)，不由第一式按三角不等式推出。由此也可在素数列再指定任意有界复权。若在某个过薄的子集上主项小于这里的绝对误差，没有相对渐近。

## 2　对任意末列权的整数除数和

写
\[
 \mathcal B_F(c)=\sum_{a\in\mathcal A}\sum_{\substack{z\ge1,\ (z,N)=1\\x=N-az\in I}}
                     c(z) F(x).
\]
本节允许 \(|c|\le1\)。设 \(T\le N^{1/2-\eta}\)，\(\eta>0\) 固定，并且
\[
 F(x)=\sum_{\substack{r\le T\\(r,N)=1}}\! b_r c_r(x),\qquad
 b_r=0\ \text{若 }r\text{ 非平方自由},\qquad
 |b_r|\le L^C\tau(r)^C/r .                                      \tag{3}
\]
这里 \(c_r(x)\) 表示 Ramanujan 和，\(C\) 固定，未定义的 \(b_r\) 为零。给定 \(B>0\) 可取任意充分大的固定 \(D\)，\(R=L^D\)，使得
\[
 \mathcal B_F(c)=
   \sum_z c(z)K_z
      \sum_{\substack{r\le R\\(r,N)=1}}
          b_r\frac{\mu(r)c_r(z)}{\varphi(r)}
      +O_{B,C,\eta,D}(NL^{-B}).                                 \tag{4}
\]
特别地，(4) 允许 \(T\) 比标记大很多。

### 2.1　低分母

对固定 \(z\)，全部合法 \(a\)落在一个区间。对 \(r\le R,\ (r,N)=1\)，这些 \(a\) 都与 \(r\) 互素。固定除第一枚外的乘积 \(a'\)，第一枚在原带和条件 \(N-a'pz\in I\) 的区间交上求和。对任意 \(B'>0\)，每个单位类中的个数等于该区间内合法第一枚的总数除以 \(\varphi(r)\)，误差 \(O_{B',D}((N/(za'))L^{-B'})\)。非空时 \(N/(za')\ge e^{\lambda_1}\)，故 [twistedPrefix 及特征正交](C-complete-kc-shifted.zh.md) 的平方根误差与删去整除 \(N\) 的素数的费用都满足此界。乘以 \(a'\) 只置换单位类。又 \(\sum_{a'}1/a'\ll_k1\)，故可把 \(c_r(N-az)\) 换成单位类平均。该平均为 \(c_r(N)c_r(z)/\varphi(r)=\mu(r)c_r(z)/\varphi(r)\)。选 \(B'\) 足够大即吸收类数、\(r\) 和 \(\sum_{z\le N}1/z\) 的全部对数损失。

### 2.2　高分母

在 \(a\) 的倍长段 \([A,2A)\) 内，先将每行 \(x=N-az\) 的 \(r\) 写成 \(et\)，其中 \(e\mid a,\ (t,a)=1\)。则 \(c_r(x)=\mu(e)c_t(x)\)。对截断 \(r>R\)，落到 \(t\le R\) 的项必有 \(e>1\)，故 \(e>e^{L^\alpha}\)。其折叠系数绝对值 \(\ll_k L^C\tau(t)^C e^{-L^\alpha}/t\)，用 \(|c_t(x)|\le t\) 逐项付出任意对数幂的小量。剩余各行形如
\[
 U_{a,z}=1_I(N-az)\sum_{\substack{R<t\le T\\(t,aN)=1}}
                   b_{a,t}' c_t(N-az),\qquad
 |b_{a,t}'|\ll_k L^C\tau(t)^C/t .
\]
互素条件 \((z,N)=1\) 并入 \(c\)。行间交区间长 \(O(N/A)\)。按 [共同测试第 3 节](C-complete-kc-aggregate.zh.md) 的周期计算，完整平均只保留相同分母项，贡献
\[
 \sum_{\substack{R<t\le T\\(t,abN)=1}}
      b_{a,t}'\overline{b_{b,t}'}\, c_t(N(b-a)).
\]
由 \(c_t(x)=\sum_{d\mid t,d\mid x}\mu(t/d)d\)，每对行的取整总误差为
\(O((\sum_{t\le T} L^C\tau(t)^C\sum_{d\mid t}d/t)^2)=O(T^2N^{o(1)})\)。
对角的完整平均为 \(O(L^{C_1})\)，因为 \(\sum_{t\le T,\ t\ {\rm sf}}\tau(t)^{2C}/t\) 由 Euler 乘积给固定对数幂。

对不同两行，利用 \((t,N)=1\)，先在 \(b\) 上求和。有
\[
 \sum_{\substack{A\le b<2A\\ b\ne a}}|c_t(N(b-a))|
 \le\sum_{d\mid t}d\!\sum_{\substack{0<|j|\le A\\d\mid j}}1
 \le 2A\tau(t).
\]
这里放宽到全部整数，因此不要求标记在任意大模数上均匀。对 \(t>R\)，\(\sum \tau(t)^{2C+1}/t^2\ll_C R^{-1/2}\)。从而
\[
 \|UU^*\|_{\rm op}
 \ll (N/A)L^{C_1}+N L^{2C}R^{-1/2}+A T^2N^{o(1)}.
\]
因 \(e^{L^\alpha}\ll A=N^{o(1)}\)，\(T^2\le N^{1-2\eta}\)，取 \(D\) 大即可压到 \(NL^{-2B-6}\)。再对行指标的全 1 向量、列权 \(c\) 作 Cauchy，二者范数乘积 \(O(\sqrt N)\)。共 \(O(L)\) 个倍长段，证毕。

### 2.3　局部主项

记 \(g=N/\varphi(N)\ll\log L\)。由 Euler 乘积，
\[
 g\sum_{(r,N)=1}\frac{\mu^2(r)c_r(z)}{\varphi(r)^2}=\mathfrak S_{Nz}. \tag{5}
\]
在 \(\mathcal B\) 的求和口径内，以 \(R=L^D\) 截断可使绝对总误差 \(\ll_B NL^{-B}\)。确实对正整数 \(z\le N/a\) 有 \(\sum_z|c_r(z)|\le(N/a)\tau(r)\)，故总成本由 \(\sum_a1/a\ll1\) 与 \(\sum_{r>R}\tau(r)/\varphi(r)^2\ll R^{-1/2}\) 吸收。此外
\[
                  \mathcal M(1)=V|I|+o(N).                     \tag{6}
\]
在 (5) 中先截断，对固定 \(a\) 在相应 \(z\) 区间加互素条件。对 \(r>1,\ (r,N)=1\)，按 \(e\mid N\) 反演，每个 \(e\mid z\) 上完整周期和为零，取整误差 \(O(r^2\tau(N))\) 足够。\(r=1\) 只保留主密度 \(1/g\)，其余误差因 \(R\) 仅为对数幂及 \(\#\mathcal A=N^{o(1)}\) 而可忽略。

## 3　分离合数盒的下界

设 \(J\Subset(0,1/2)\) 为固定区间。设 \(E'\) 为有序单纯形中的固定分离内盒或素数原子，且
\[
 (1-\sup J)\inf_{\mathbf u\in E'}u_1>\sup J.
\]
令 \(E\) 表示 \(x=mn\) 的下述集合。\(n\) 为素数，\(\log n/L\in J\)，\(m\) 是平方自由数且其按 \(\log m\) 归一的素因子指数在 \(E'\) 中。对充分大 \(N\)，\(n\) 严格小于 \(m\) 的最小素因子，所以分解唯一。写
\[
              v_E=\nu(E')\int_J\frac{dt}{t(1-t)}.
\]
其中 \(\nu\) 为 [半径稿第 1 节](C-complete-half.zh.md) 的有序模型。

对任意 \(0\le c\le1\)，有
\[
             \mathcal B_{1_E}(c)
          \ge (v_E-o(1))\,\mathcal M(c)/L-O(NL^{-10}).          \tag{7}
\]
证明如下。取与 [KC 标记稿第 2 节](C-complete-kc-marked.zh.md) 相同的 \(Z=\exp(L^\zeta)\)，\(\zeta=(1+\beta)/2\)，\(\mathcal V=\prod_{p\le Z}(1-1/p)\)。按该节已核实的第一列扭和，用 KC 以
\[
       \nu(E')1_{P^-(m)>Z}/(\mathcal V\log m)
\]
替换 \(1_{m\in E'}\)，第二列为 \(n\) 所在的素数区间，末列为给定 \(c(z)1_{(z,N)=1}\)。互素条件对 \(m,n\) 自动满足，因 \(x=N-az,\ (az,N)=1\)。这里采用按边界细分的矩形网格保留误差精度。

在每轴的整数区间树上，从固定倍长段出发，对与 \(mn=N/4,3N/4\) 相交的边界格同时二分两轴。第 \(j\) 层每个原始矩形至多 \(O(2^j)\) 个边界格，因为曲线单调，按两方向网格线的交点计数。内格一旦保留不再切分。原始倍长段相交的组合仅 \(O(L)\) 个。在 \(2^j\asymp L^{12}\) 处停止，已保留的矩形共 \(O(L^{13})\) 个。各矩形适用 KC 的独立子区间版本，原始倍长段两轴均为固定正幂，乘积介于 \(N/16\) 与 \(N\) 之间，可取固定充分小的 \(\eta\)。总双线性误差 \(O(NL^{-17})\)，归一化 \(V\asymp_k1\) 不改变指数。舍去的边界带只涉及 \(x\) 到端点距离 \(O(NL^{-12})\)，每个 \(a\) 上至多 \(O(NL^{-12}/a+1)\) 个 \(z\)。每个 \(x\) 至多 \(1/\inf J\) 个指定 \(n\)，两个版本的 \(m\) 权均有界，故可放回替换后完整区间而只损 \(O(NL^{-12})\)。子区间端点用相同半开约定，向整数取整的误差远小于此带宽。

因 \(0\le c\le1\)，且 \(\log m=\log(N/n)+O(1)\)，替换后的和可按相对误差 \(1+O(1/L)\) 使用
\[
 F(x)=\frac{\nu(E')}{\mathcal V L}
        \sum_{\substack{n\mid x,\ \log n/L\in J\\n\ {\rm prime},\ n\nmid N}}
             \frac{1_{P^-(x)>Z}}{1-\log n/L}.
\]
这里 \(n>Z\)，故检查 \(m\) 粗度等同于检查 \(x\)。在 \((x,N)=1\) 上用 Bonferroni 奇阶 \(s\) 截断作下界，\(s\) 为足够大的固定常数乘 \(\log L\) 附近的奇数。只筛 \(p\le Z,\ p\nmid N\)。得到除数 \(nd\)，其中 \(d\) 平方自由、\(\omega(d)\le s,\ p\mid d\Rightarrow p\le Z,\ p\nmid N\)。故 \(nd\le N^{\sup J+o(1)}\)。用 \(1_{u\mid x}=u^{-1}\sum_{r\mid u}c_r(x)\)，所得下权满足 (3)，因为对固定 \(r\)，所有 \(nd\) 的倒数和至多 \(O(L/r)\)（\(n\) 是 \(nd\) 唯一大于 \(Z\) 的素因子）。

对 \(r\le R=L^D,\ (r,N)=1\)，只有 \(r\mid d\) 且 \(r\) 平方自由才有贡献。于是低分母系数等于
\[
 b_r=\frac{\nu(E')}{\mathcal V L}
 \sum_{\substack{\log n/L\in J\\ n\ {\rm prime},\ n\nmid N}}
  \frac{1}{n(1-\log n/L)}
 \frac{\mu(r)}r
 \sum_{\substack{d'\mid\prod_{p\le Z,\ p\nmid Nr}p\\
                  \omega(d')\le s-\omega(r)}}\frac{\mu(d')}{d'} .
\]
先在 (4) 选定足够大的 \(D\)，再选 \(s\) 的常数。因 \(\omega(r)\le D\log L/\log 2\)，内和与完整乘积相差任意固定对数幂小量，直接用 \(\sum_{p\le Z}1/p\ll\log L\) 的指数级数尾。补去 \(p\mid N,\ p>Z\) 成本 \(O(L/Z)\)。于是
\[
 b_r=\frac{\nu(E')}{L}
      \left(\sum_n\frac{1}{n(1-\log n/L)}\right)
           \frac{g\mu(r)}{\varphi(r)}
      +O(L^{-2D-30}).
\]
括号内的和按素数定理趋于 \(\int_Jdt/(t(1-t))\)。代入 (4)、(5)，取 \(B\ge12\) 即得 (7)。

## 4　平方上权及其低分母系数

固定 \(0<\rho<1/4\)，置 \(Y=N^\rho\)，
\[
 H_C(t)=\sum_{\substack{d\le t\\(d,C)=1}}\frac{\mu^2(d)}{\varphi(d)},
 \quad H=H_N(Y),\qquad
 W(x)=H^{-2}\left(\sum_{\substack{d\le Y\\(d,N)=1}}
                     \frac{\mu(d)c_d(x)}{\varphi(d)}\right)^2.
\]
在 \(x\in I\) 的素数上 \(W=1\)。有
\[
       \mathcal B_W(c)
       \le (1/\rho+o(1))\mathcal M(c)/L+O(NL^{-10})              \tag{8}
\]
对所有 \(0\le c\le1\) 一致成立。

确实，利用 \(c_p(x)^2=(p-1)+(p-2)c_p(x)\)，按两分母的素因子归类，得到 (3) 的系数。对平方自由 \(r\) 与 \(N\) 互素，
\[
 H^2 b_r=\sum_{a b d=r}
    \frac{\mu(a)\mu(b)\prod_{p\mid d}(p-2)}
         {\varphi(a)\varphi(b)\varphi(d)^2}
       H_{rN}\left(\frac{Y}{\max(ad,bd)}\right).                \tag{9}
\]
这里 \(a,b\) 是分别只在一个分母出现的因子，\(d\) 是在两分母都出现且保留在频率中的因子，两侧其余共同因子给 \(H_{rN}\)。这些字母仅用于 (9)，不表示外层标记。可见 \(T=Y^2\) 且 \(|b_r|\le 3^{\omega(r)}/(\varphi(r)H)\)，满足 (3)。

对 \(r\le R=L^D\)，由 [逐矩形稿 (5) 的卷积计算](C-complete-kc-rank.zh.md)，有
\[
 H_{rN}\left(\frac{Y}{\max(ad,bd)}\right)
    =\frac{\varphi(r)}r H+O_D((\log L)^2),\qquad
 H=\frac{\rho L}{g}+O((\log L)^2).
\]
因每个 \(p\mid r\) 的三种选择在 (9) 的系数和为 \(-p/(p-1)^2\)，得到
\[
 b_r=\frac{\mu(r)}{\varphi(r)H}
       +O_D\left(\frac{3^{\omega(r)}(\log L)^2}{\varphi(r)H^2}\right).
\]
代入 (4)，主项用 (5)。为对稀疏末列保持相对上界，余项用对每个 \(z\le N\) 的估计
\[
 \sum_{\substack{r\le R\\r\ {\rm sf}}}
    \frac{3^{\omega(r)} |c_r(z)|}{\varphi(r)^2}
 \le\prod_{p\le R}(1+3/(p-1))\ll_D(\log L)^3 .
\]
故每列余项 \(O_D(K_z(\log L)^7/L^2)=o(M_z/L)\)，因偶数奇异因子有绝对正常数下界。式 (8) 得证。

## 5　从上权中扣除真实合数

在 \((x,N)=1\) 且 \(x\) 平方自由、全部素因子大于某个固定 \(N^\xi\) 的集合上，
\[
 W(x)=w_\rho(\mathbf u(x))+o_\xi(1),\quad
 w_\rho=F_f^2,\quad f(t)=(1-t/\rho)_+ .
\]
这是因为平方根内未归一化的和精确等于
\[
        \sum_{\substack{d\mid x\\d\le Y}}
              \frac{\mu(d)d}{\varphi(d)}\,H_{dN}(Y/d).
\]
用第 4 节同一卷积估计，统一到 \(Y/d=1\) 即可，\(\log x/L=1+O(1/L)\) 也可带入。由 [半径稿第 1 节](C-complete-half.zh.md) 的等距式，
\[
                \int w_\rho\,d\nu=1/\rho,\qquad
                  w_\rho((1))=1.
\]
分段线性 \(f\) 可用导数在 \(L^2\) 中、函数一致收敛的光滑逼近，有限阶坐标逐点收敛识别平方范数极限。

给定 \(\epsilon>0\)，只需选取有限多个第 3 节类型的分离合数盒，令 \(l_E\ge0\) 为各盒上略低于 \(w_\rho\) 最小值的下界（最小值为零时取零），使
\[
               \sum_E l_E v_E > 1/\rho-1-\epsilon/2 .
\]
说明其可行性。先限有限阶、各坐标分离且最小坐标有固定正下界，再用紧集内的下和逼近。此处 \(t\) 是最小坐标，其他坐标为 \((1-t)\mathbf u'\)，故 \(d\nu=dt\,d\nu(\mathbf u')/(t(1-t))\)。所有相邻坐标相等及 \(t=1/2\) 的边界均为零测度。可以在这些乘积坐标内选不交的紧矩形。实际检验用 \(\log n/L\) 与模型 \(\log n/\log x\) 只差 \(O(1/L)\)，故有严格余隙的下界仍成立。不同盒的实际整数集合也不交，因为 \(n\) 必为唯一最小素因子。对充分大 \(N\)，逐点有 \(1_{\mathbb P}+\sum_E l_E1_E\le W\)。将 (7) 及 (8) 合用即得 (1)，无需在未取的合数区域上估计任何带符号的尾。

## 6　从单侧上界到绝对平均

在全部单位列，按 \(a\) 固定计数 \(x\in I,\ x\equiv N\bmod a\) 的真素数。由模数 \(a=N^{o(1)}\) 的素数定理，删去 \(x\mid N\) 的代价可忽略，得到
\[
           \sum_z P_z=(1+o(1))V|I|/L .
\]
用到 \(a/\varphi(a)=1+o(1)\) 一致。(6) 给同一主项。取 \(c=1_{\{P_z>M_z/L\}}\) 应用 (1)，正部之和至多 \(\epsilon\mathcal M(1)/L+O_\epsilon(NL^{-8})\)，先取 \(N\to\infty\) 再令 \(\epsilon\downarrow0\)，第一条绝对平均成立。

若 \(z\) 也是真素数，它的大小为 \(N^{1-o(1)}\)，故有 \(M_z=(1+o(1))K_z\mathfrak S_N\)。逐 \(a\) 的素数定理给
\[
        \sum_{z\ {\rm prime}}K_z=(1+o(1))V|I|/L .
\]
另一方面 [KC 标记稿第 4 节](C-complete-kc-marked.zh.md) 对一组固定带、左右两侧都取素数原子，给 \(\sum_{z\ {\rm prime}}P_z=(1+o(1))V|I|\mathfrak S_N/L^2\)。再对这一批中的正部选择 \(c\)，同样先 \(N\to\infty\) 后 \(\epsilon\downarrow0\)，得到 (2) 的第二式。

式 (1) 可以把 \(c\) 选成对任意指定偏移事件的筛选，即使该事件本身依赖全部素数表。式 (2) 则给两种母集合中的绝对平均。它们都保留整个标记集合的行和，\(x=N-az\) 为真素数时，\(az\) 仍含预定的标记。没有 \(a=1\) 的贡献，也没有把任何指定的 \(z\) 从可能的单列例外中剔除。本文未作 Lean 编译或公开发布。
