# C　按实际除数选择可消去的硬区间混合项

固定单个充分大偶数 \(N\)，沿用 [整数盒稿](C-complete-pan-hb.zh.md) 的 \(I,L,\eta,Q,\psi,\lambda\)，取
\[
 \theta=.505,\quad Z=\exp(L^{.01}),\quad R=N^{.01},\quad
 J_d\subset(Q,N^\theta],\quad J\subset[1,N].
\]
令 \(K(x)=\sum_{d\mid x,\ d\in J_d}\lambda(d)\)，
\(F_J(y)=\sum_{e\mid y,\ e\in J}\lambda(e)\)。以下 \(\sum_y\) 限 \(y\in I,\ x=N-y\)。定义两个条件
\[
 \mathcal P(y):\ \exists p\mid y,\ p\text{ 为素数},\ Z\le p\le R,
 \qquad
 \mathcal C(y):\ \exists n\mid y,\ N^{.5055}\le n\le N^{.5085}.
\]
第二个条件允许 \(n\) 为任意普通整数。

## 1　两个不同的结论

对任意 \(A>0\)，有原始硬区间和
\[
 \boxed{\displaystyle
 \sum_y K(x)F_J(y)1_{\mathcal C(y)}\ll_A NL^{-A},\qquad
 \sum_y K(x)F_J(y)1_{\mathcal P(y)\ \mathrm{or}\ \mathcal C(y)}
 \ll_A NL^{-A}.}\tag{1}
\]
这给 [短标记稿](C-complete-pan-mark.zh.md) 增加了一个实际除数条件。比如 \(y\) 各素因子的对数除以 \(L\) 接近
\((.245,.249,.252,.254)\)，总乘积在 \(I\)，则后二者的乘积满足 \(\mathcal C\)，但没有单枚素数处在这两个标记段。是否有非零的 \(F_J\) 仍取决于 \(J\)。

进一步，取任意固定 \(0<\delta<.0001\)，设
\[
 A_0=\exp((\log L)^3),\quad a=(d,N)\le A_0,\quad k=d/a,\quad X=N/a,\quad
 E_k(y/a)=1_{y/a\equiv X\bmod k}
                 -\frac{1_{(y/a,k)=1}}{\varphi(k)} .
\]
第 5 节显式给出剩余集合 \(\mathcal R\)，使
\[
 \boxed{\displaystyle
 \sum_y K(x)F_J(y)
 =\sum_{\substack{d\in J_d,\ y\in I,\ a\mid y\\(d,y)\in\mathcal R}}
  \lambda(d)F_J(y)E_k(y/a)+O_{A,\eta,\delta}(NL^{-A}).}\tag{2}
\]
上式中的 \((d,y)\in\mathcal R\) 指有序对。在 \(\mathcal R\) 上 \(\mathcal P,\mathcal C\) 均不发生，且
\[
 \boxed{\qquad
   \forall n\mid y,\ \forall q'\mid d,\qquad
   n/q'\notin [N^{3\delta},N^{.009-3\delta}].
   \qquad} \tag{3}
\]
(3) 是所留集合的必要条件。本文不把它换成与 \(\mathcal R\) 等价的定义。选择删除更多盒以后，须保留 (2) 中的中心化项。只对 \(d\) 加因子条件后直接宣称原始计数有同样消去，会漏掉主项。

## 2　先删短素数，再按真素因子分组

短标记稿已经给出 \(\sum_y K(x)F_J(y)1_{\mathcal P(y)}\ll_A NL^{-A}\)。同样的证明还给出 \(\mathcal P\cap\mathcal C\) 的界。具体地，在其第 3 节写 \(y=pm\) 时，\(\mathcal C(pm)\) 等价于某个 \(s\mid m\) 自己落在目标段，或 \(ps\) 落在目标段。对固定 \(m\) 新增跳变格至多 \(2\tau(m)\) 个，照原稿处理。所用权仍除以标记素数个数，以免多次扣除。

以下只考虑 \(\neg\mathcal P\)。对该条件，或再交 \(\mathcal C\)、\(\neg\mathcal C\)，均可用整数盒稿第 3 节逐 \(y\) 消去主项，因这些条件不涉及 \(d\)。先截 \(a\le A_0\)，再用
\[
 \lambda(ak)=\mu(a)1_{(a,k)=1}\lambda(k),\qquad
 \sum_{\substack{a\mid(N,y)\\a\le A_0}}\mu(a)
 \sum_{\substack{ak\in J_d\\(k,Ny)=1}}\frac{\lambda(k)}{\varphi(k)}
 \ll_{A,\eta}\tau(y)L^{-A}.
\]
于是可改用 (2) 的中心化形式，暂时还保留相应的所有 \(d,y\)。只取 \((k,N)=1\)。

不含短标记的 \(y\) 有唯一分解
\[
 y=t p_1\cdots p_h,\qquad P^+(t)< Z,\qquad p_i>R ,
\]
其中 \(p_i\) 是按从小到大排列的真素数，\(P^+(1)=1\)。可以丢弃大素数重复或 \(t>N^{\delta/4}\) 的情形。前者由 \(\sum_{p>R}p^{-2}\ll 1/R\)，后者由 \(\sigma=1/\log Z\) 及
\[
 \sum_{\substack{u>N^{\delta/4}\\P^+(u)<Z}}\frac1u
 \le e^{-(\delta/4)L^{.99}}\prod_{p<Z}(1-p^{-1+\sigma})^{-1}
 \ll e^{-(\delta/4)L^{.99}}L^{O(1)}
\]
给出。此时 \(1\le h\le99\)，\(a\mid t\)，而 \(y/a=(t/a)\prod p_i\)。由于 \(\psi\) 支撑中的素因子都至少 \(N^{\eta/10}>Z\)，对 \(p_S=\prod_{i\in S}p_i\) 有精确式
\[
 F_J(y)=\sum_{S\subseteq[1,h]}\lambda(p_S)
               \sum_{\substack{s\mid t\\s p_S\in J}}\mu(s),\qquad
 \lambda(p_S)=\sum_{\substack{T\subseteq S\\|T|=2,3}}
                    (-1)^{|S|-|T|}\psi(p_T). \tag{4}
\]
特别 \(F_J\) 只涉及有限个素数子集和 \(t\) 上的 Möbius 和。

取固定 \(0<\xi<\min(\eta/20,\delta/10)\)。对模数写
\[
 k=w z_1\cdots z_b,\qquad P^+(w)\le N^\xi,\qquad z_i>N^\xi.
\]
这些 \(z_i\) 也是真素数。重复的 \(z_i\) 可用 \(\sum_{p>N^\xi}p^{-2}\) 丢弃，\(b\le1/\xi\)。由同一支撑条件，
\[
 \lambda(k)=\mu(w)\lambda(z_{[1,b]}),\qquad
 \lambda(z_{[1,b]})=
 \sum_{\substack{T\subseteq[1,b]\\|T|=2,3}}
         (-1)^{b-|T|}\psi(z_T). \tag{5}
\]
因此只取 \(w\) 平方自由。单个模数的大素因子个数可很大，但有依赖 \(\xi\) 的固定上界。

## 3　硬截断与独立区间

取 \(\varepsilon=L^{-B_1}\)，把各 \(p_i,z_i\) 分成公比 \(1+\varepsilon\) 的格。每侧有两素数落在同一格时可删。事实上，固定第一枚 \(p>N^c\) 后，第二枚落在相对 \(O(\varepsilon)\) 区间的整数调和和为 \(O(\varepsilon)\)，对第一枚求和只损失 \(O(L)\)。故坏 \(y\) 的数目 \(\ll N\varepsilon L\)，坏 \(k\) 的调和和 \(\ll\varepsilon L^2\)。这里 \(c\) 可取 \(.01\) 或 \(\xi\)。余下格按大小严格分离，不再有跨组的排序或重数问题。

对 (4)、(5) 各 \(\psi\) 权以格内代表素数计算。其门槛 \(v\ge N^{.1}\)、单因子 \(\ge v^\eta\) 的边界按整数盒稿第 2 节处理。即固定其余素因子后，某个大素因子落在相对 \(O_\eta(\varepsilon)\) 区间，令 \(v\) 为相应子乘积时后一门槛对该素因子的指数系数为 \(1-\eta>0\)。候选数的调和和为 \(O_\eta(\varepsilon)\)，对其余因子只损失固定对数幂。其余连续权误差 \(O_{\eta,\xi}(\varepsilon)\)。

同样，在 (4) 中固定 \(p_S\) 的代表值，\(s\mid t\) 仍按实际值求和。对支撑 \(y\in I\)，及需要时的 \(\mathcal C(y)\)，也固定各 \(p_i\) 的代表值。若跳格，则 \(y\) 或某个实际除数 \(s p_S\) 落在端点相对 \(O_{\eta,\xi}(\varepsilon)\) 薄带中。对 \(J\) 端点只计 \(\lambda(p_S)\ne0\) 的项，其除数至少为 \(N^{.1}\)。对 \(\mathcal C\) 的端点更大。薄带内整数的调和和为 \(O_{\eta,\xi}(\varepsilon)\)，计其倍数即可。可将与 \(I\) 端点相交的格全部排除，确保保留格内恒有 \(X/4\le y/a\le3X/4\)。这一步对固定 \(t\) 进行，所余条件只落在随后的 \(m\) 列上。

说明以上坏集如何付费。每个 \(y\) 的真计数总权由 \(\tau(N-y)^2\tau(y)^2\) 控制，均值总权由 \(L^{O(1)}\tau(y)^{O(1)}\) 控制，含 \(\sum_{a\mid(N,y)}\tau(a)\) 的因子也可并入。对坏 \(k\) 固定 \(a\) 后，不带权的真计数至多 \(O(X\sum_{\rm bad}1/k)\)，因为 \(k\mid X-y/a\ne0\) 且 \(k\ll X\)。均值用 \(1/\varphi(k)\le\tau(k)/k\)。两者 Cauchy 的另一端由 \(\tau(a)^{O(1)} X L^{O(1)}\) 的固定阶矩控制，再按 \(\sum_{a\mid N}\tau(a)^C/a\ll L^{O_C(1)}\) 汇总。所有边界代价合计 \(O(N\varepsilon^{1/2} L^{O_{\eta,\xi}(1)})\)，在分盒逐项求和以前已整体估计。取 \(B_1\) 足够大。恢复所留盒上的原始权时沿用相同的全局误差估计。

## 4　从有可用除数到两个独立系数

将 \(w\) 切成二进段 \([W,2W)\)，\(W=1,2,4,\ldots\)。给定第 3 节的两列素数格及 \(W\)，对每个非空 \(S\subseteq[1,h]\) 和每个 \(T\subseteq[1,b]\)，记
\[
 d_0=\frac{\log(p_S^*/z_T^*)}{L},\qquad t_0=\frac{\log W}{L},
\]
星号表示各格左端的乘积，空积取 1。若存在一对使
\[
 2\delta\le d_0\le t_0+.009-2\delta, \tag{6}
\]
则取按预先固定顺序的第一对。只在这个盒处理一次。令
\[
 c=\max(0,d_0-.009+2\delta),\qquad 0\le c\le t_0 .
\]
若 \(c=0\)，写 \(w=u v\) 取 \(u=1\)。若 \(c>0\)，按增序相乘 \(w\) 的素因子，以第一个达到 \(N^c\) 的前缀作 \(u\)，余数作 \(v\)。因 \(w\ge W\ge N^c\)，此选择总存在。\(w\) 平方自由，所以分解等价于
\[
 P^+(u)<P^-(v),\qquad u/P^+(u)<N^c\le u,\qquad
 u,v\text{ 平方自由且其素因子均}\le N^\xi ,
\]
其中 \(P^-(1)=+\infty\)。因此 \(N^c\le u\le N^{c+\xi}\)。置
\[
 n=p_S,\quad m=(t/a)p_{S^c},\qquad
 q=u z_T,\quad r=v z_{T^c}.
\]
则 \(mn=y/a,\ qr=k\)，而且
\[
 N^\delta\le n/q\le N^{.009-\delta}.
 \tag{7}
\]
确实 \(d_0-c\) 在 \([2\delta,.009-2\delta]\) 内，前缀只使其向下移动至多 \(\xi\)，格内误差为 \(o(1)\)。

把 \(q,r\) 再分到二进段 \(P,R_1\)，\(m\) 分到 \([M,1.01M]\)，\(n\) 所在窄区间左尺度记为 \(V\)。只处理含有合规实际元组的盒。其尺度满足
\[
 MV\asymp X,\quad PR_1\le N^\theta/a,\quad
 N^{\delta/2}\le V/P\le N^{.009}.
\]
宁可把相交的 \(m\) 区间截短以保证 \(mn\le3X/4\) 在选定支撑上成立。因第 3 节已排除 \(I\) 的端点格，不产生新的边界误差。

为使用匹配估计，把 \(q,r\) 间的耦合限制逐项分离。\(u,v\) 可分别由 \(q,r\) 的小素数部分恢复。除 \((qr,X)=1\) 外，\((a,qr)=1\) 可在两列独立施加，\(\mu(w)=\mu(u)\mu(v)\)；前缀达到阈值的条件只涉及 \(u\)。剩下 \(P^+(u)<P^-(v)\)、\(W\le uv<2W\)、\(a q r\in J_d\) 是固定个数的整数大小比较。如 \(uv<B\) 等价于 \(u\le\lceil B/v\rceil-1\)。每个比较在所用范围可写为 \(F(q)\le H(r)\)，两整数可截在 \([0,N^3]\)，恒真或恒假的情形先处理。使用
\[
 1_{F(q)\le H(r)}
 =\int_0^1 e(\alpha(F(q)-H(r)))
          \sum_{0\le j\le N^3}e(\alpha j)\,d\alpha .
\]
每个比较只损失 \(O(L)\) 的核绝对积分，单边系数的绝对值不变。\(c=0\) 时直接取 \(u=1\)，不需要前缀限制。

由 (4)、(5) 与第 3 节的冻结，所有 \(F_J\) 的可变系数在 \(m\) 列上，由常数乘 \(\tau(a)\tau(m)\) 控制。所有 \(\lambda(k)\) 的可变系数已分在 \(q,r\) 两列上。\(n\) 列要求每个指定的大素数格各取一枚素数，乘积重数为 1，平方自由，满足 [交叉项稿第 3 节](C-complete-pan-cross.zh.md) 的真素数情形。具体地，任选一个格作素数 \(p\) 的区间，其长度尺度至少 \(N^{.01}\)，其余格的乘积只要求平方自由和系数有界。因各格互不相交，(4) 中涉及其他素数的次序不会限制该 \(p\)。

故每个 (6) 合格盒均可用交叉项稿第 2、3 节的进程估计，得到任意对数幂节省。这里允许 \(V\le N^{.514+o(1)}\)，无需另设 \(V\le N^{.494}\)。有限个比较的积分、全部 \(p_i,z_i\) 格及其余二进段共损失 \(L^{O_{\eta,\xi,B_1}(1)}\)，在 \(B_1\) 确定后加大节省支付。\(a\) 的成本仍为 \(\sum_{a\mid N}\tau(a)^{O(1)}/a\)。因此所有满足 (6) 的盒在 (2) 的中心化意义下可以一并删除。

## 5　剩余集合与原始和

具体取 \(\mathcal R\) 为 \(\neg\mathcal P\)、\(a\mid y,\ a\le A_0,\ (k,N)=1\) 的有序对中，满足第 2、3 节规定的 \(t\le N^{\delta/4}\)、无重复大素数、各侧大素数位于互异格、\(w\) 平方自由，且第 4 节没有一对 \(S,T\) 满足 (6) 的那些对。对边界薄带可直接用原权留在此集合内，差别已由第 3 节估计。由前四节得 (2)。

若实际 \(n'\mid y,\ q'\mid d\) 满足 \(3\delta\le\log(n'/q')/L\le.009-3\delta\)，写 \(n'=s p_S,\ q'=u' z_T\)，其中 \(s\mid t,\ u'\mid aw\)，因 \(a\le A_0<N^\xi\)。有 \(S\ne\varnothing\)，因为 \(s\le N^{\delta/4}\)。于是
\[
 3\delta-\delta/4-o(1)\le d_0
 \le .009-3\delta+t_0+o(1)
\]
（\(a=N^{o(1)},\ w<2W\)）。故满足 (6)，矛盾。这证明 (3)。特别地，若 \(\mathcal C\) 成立，取 \(q'=d\)，则
\[
 .0005\le\log(n'/d)/L\le .0085+o(1),
\]
严格落在上述范围内，故 \(\mathcal R\) 上 \(\neg\mathcal C\)。

若只估计 \(\neg\mathcal P\cap\mathcal C\)，第 2 节同样可按每个 \(y\) 消去主项，第 3 节已允许冻结该附加条件，第 4 节所有非忽略盒均满足 (6)，所以这个原始和任意对数幂小。加上第 2 节的短标记和与交集，得到 (1)。

## 6　余下的符号及实际缺口

例如选 \(y\) 由两枚真素数组成，指数趋于 \(.497,.503\)，总乘积在 \(I\)，\(a=1\)。当 \(J=[1,N]\) 时 \(F_J(y)=\psi(y)>0\)。模数 \(d=k\) 可以在长度指数 \(.504\) 的以下两种分解尺度上满足 (3)。

* 两个真素数指数 \(.180,.324\)。由 (5)，\(\lambda(k)\to 4\cdot .180\cdot .324/.504>0\)。
* 三个真素数指数 \(.165,.168,.171\)。此时 \(\lambda(k)=\psi(k)-\sum_{i<j}\psi(z_i z_j)<0\)。确实 \(\psi(k)\le .504+o(1)\)，每个二元项至少 \(.330-o(1)\)，因为 \(4ab/(a+b)\ge 2\min(a,b)\)。

两种情况下，若 \(n'\) 是单枚 \(y\) 的素因子而 \(q'=d\)，则 \(n'/q'\) 的指数为负；若 \(q'\) 为真因子，该指数至少 \(.158-o(1)\)。其余 \(n'\) 为 1 或 \(y\)，同样不在 (3) 排除的区间。例子只说明实际素数构成及符号允许这些支撑，未断言选定的一对必满足 \(d\mid N-y\)，也未以它们推断误差和的大小。尤其 (2) 仍需对保留的正负项作定量估计。即使混合边全可删除，两个除数同时很大的部分仍待处理。
