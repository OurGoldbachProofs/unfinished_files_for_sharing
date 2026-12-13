# C　硬截断的混合项化为有限个普通整数因子的进程问题

沿用 [双大除数稿](C-complete-pan.zh.md) 的 \(I,L,Q,\lambda,\eta\)，对单个充分大偶数 \(N\) 取
\[
 \theta=.505,\quad \rho=.01,\qquad
 Z=\exp(L^{.01}),\quad R=N^\rho,\quad A_0=\exp((\log L)^3).
\]
任取区间 \(J_d\subset (Q,N^\theta]\)、\(J\subset[1,N]\)，端点开闭任意。记
\[
 K(x)=\sum_{d\mid x,\ d\in J_d}\lambda(d),\quad
 F_J(y)=\sum_{e\mid y,\ e\in J}\lambda(e),\quad
 [K,F_J]=\sum_{x+y=N,\ x,y\in I}K(x)F_J(y).
\]

**已推得的范围。** 对任意固定 \(A>0\)，该混合项在 \(O_{A,\eta}(NL^{-A})\) 误差内可只留第 1 节给出的普通整数因子盒的有符号和。任何一个因子处在 \([Z,R]\) 时，不论它的权是常数、对数或 Möbius，相关盒的总贡献均可删除。剩余的 Möbius 因子都小于 \(Z\)，再逐一固定。普通整数因子最多两个的盒可以全部删除。全文处理原有硬截断，不调用固定光滑剖面极限。

## 1　尚缺的普通整数估计

写 \(a\mid N,\ a\le A_0,\ X=N/a,\ 1\le r\le Z^{801}\)，其中 \(r\) 为整数。取整数区间 \(I_i\subset [B_i,2B_i]\)，满足
\[
 3\le h\le 99,\quad N^{.009}\le B_i\le N^{.506},\qquad
 B_i B_j\le N^{.758}\ (i\ne j),\qquad
 X/8\le r\prod_i B_i\le 2X .
\]
只需考虑全部整数元组都使 \(X/4\le r\prod_i b_i\le 3X/4\) 的盒。记
\[
 \Delta_k=\sum_{b_i\in I_i}
 \left(1_{\{r\prod b_i\equiv X\bmod k\}}
      -\frac{1_{(\prod b_i,k)=1}}{\varphi(k)}\right).
\]
**未证充分条件**是对上述参数一致、每个固定 \(A'>0\) 都有
\[
 \sum_{\substack{Q/a< k\le N^\theta/a\\(k,rX)=1}}\tau(k)|\Delta_k|
     \ll_{A'} \frac{X}{r L^{A'}}. \tag{1}
\]
本文会说明，原式所需的是带 \(\lambda(ak)\) 的和，(1) 作了额外的绝对值强化。若 (1) 成立，则任意上述 \(J_d,J\) 都有 \([K,F_J]\ll_{A,\eta}NL^{-A}\)。特别令 \(J=(N^\theta,N]\) 并配合 [中央方块稿](C-complete-pan-bc.zh.md)，得
\[
 D_N=s_\eta^2+U^{-1}[R_\theta,R_\theta]+o(1),\qquad
 R_\theta(y)=\sum_{e\mid y,\ e>N^\theta}\lambda(e).
\]
因此即使 (1) 全证，双长边的真实相关仍须下界。

## 2　硬截断与乘积分解

用 \(y=u b\ell,\ e=ub\)，权为 \(\mu(u)\psi(b)1_{ub\in J}\)。对 \(\psi\) 中的两种阶数 \(m=2,3\)，写 \(b=r_1\cdots r_m\)，严格递增的 \(r_i\ge b^\eta,\ b\ge N^{.1}\)。在这些实对数坐标上计算原权 \(C\)，将每个素数指标替换为 \(\Lambda(r_i)/\log r_i\)，其中 \(\Lambda\) 为 von Mangoldt 函数。误差来自至少一个 \(r_i\) 是高次素数幂。因
\[
 \sum_{\substack{N^{\eta/10}\le p^j\le N\\j\ge2}}p^{-j}
 \ll L\,N^{-\eta/20},
\]
由任意 \(T\) 以内至少二次幂的数目 \(\ll\sqrt T\log(2T)\) 作二进求和即得，真计数总损失 \(N^{1-\eta/20+o(1)}\)。这里每个 \(x,y\) 只需用固定次幂的除数函数计重。

以下用 Dirichlet 卷积。置 \(A_R=\mu 1_{[1,R]}\)，\(\mathbf 1(n)=1\)，\(\delta\) 为卷积单位。由于 \(\delta-A_R*\mathbf 1\) 支撑在 \(n>R\)，其 100 重卷积在 \(n\le N\) 为零。展开二项式，分别卷积 \(\mu,\Lambda\)，得该范围内精确的 Heath–Brown 型恒等式
\[
 \begin{aligned}
 \mu&=\sum_{j=1}^{100}(-1)^{j-1}\binom{100}{j} A_R^{*j}*\mathbf 1^{*(j-1)},\\
 \Lambda&=\sum_{j=1}^{100}(-1)^{j-1}\binom{100}{j} A_R^{*j}*\mathbf 1^{*(j-1)}*\log.
 \end{aligned}
\]
对 \(\mu(u)\) 和每个 \(\Lambda(r_i)\) 分别展开，连同 \(\ell\)，每项有
\(q\le199+3\cdot200+1=800\) 个整数因子 \(n_i\)。外部系数绝对和至多 \(2\cdot 2^{400}\)，与 \(N\) 无关。每个 \(r_i\) 下仅有一个对数因子，故相应 \(\log n/\log r_i\) 在支撑内至多 1。每个 \(y\) 的分解数 \(\le\tau(y)^{800}\) 已足够。以下所有固定阶矩使用
\(\sum_{n\le t}\tau(n)^j\ll_j t(1+\log t)^{O_j(1)}\)，由 \(\tau^j\le\tau_{2^j}\) 即得。

先定充分大的 \(B_1\)，取 \(\varepsilon=L^{-B_1}\)。各因子在 \([1,Z),[Z,R],(R,N]\) 内分别切为公比 \(1+\varepsilon\) 的区间，所有非空笛卡尔盒至多 \(L^{O(800(B_1+1))}\)。保留完全满足支撑条件的盒，固定盒内一点的对数比和 \(C\log b/L\)，保留所有 Möbius 符号。因 \(\log r_i\ge\eta L/10\)，\(C\) 在归一化坐标上连续分段光滑，变化 \(\ll_\eta\varepsilon\)，累计损失 \(O_\eta(N\varepsilon L^{O(1)})\)。

对同时含允许元组和不允许元组的盒，允许部分至少有一个边界在相对 \(O_\eta(\varepsilon)\) 薄带内。对 \(y\in I,\ ub\in J,\ b\ge N^{.1}\) 的端点，相关子乘积 \(v\) 皆至少 \(N^{.1}\)。这样的 \(v\) 有 \(\sum 1/v\ll_\eta\varepsilon\)，其倍数至多 \(O_\eta(N\varepsilon)\) 枚。对排序或 \(r_i\ge b^\eta\)，固定其他 \(r_j\)，令 \(c=\prod_{j\ne i}r_j\)。相应 \(r_i\) 距 \(r_j\) 或 \(c^{\eta/(1-\eta)}\) 至多相对 \(O_\eta(\varepsilon)\)，又 \(r_i\ge N^{\eta/10}\)，故同样的调和和估计成立。这样的 \(cr_i\) 的倍数至多 \(O_\eta(N\varepsilon L^2)\) 枚，已将其余至多两个 \(r_j\) 作调和求和。于是按 \(y\) 合并，用 \(\tau(x)^2\tau(y)^{800}\) 和 Cauchy，所有边界在真计数中至多 \(N\varepsilon^{1/2}L^{O(1)}\)。这一步在任何进程中心化前完成，未对每个坏盒另付误差。

## 3　消去主项与公共因子

设 \(a=(d,N),\ k=d/a,\ X=N/a\)，则 \((k,X)=1\)。取 \(\sigma=1/\log L\)。对固定 \(j\)，
\[
 \prod_{p\mid N}\sum_{i\ge0}(i+1)^jp^{-i(1-\sigma)}
 \ll_j L^{O_j(1)},\qquad
 \sum_{a\mid N,\ a>A_0}\frac{\tau(a)^j}{a}\ll_{j,A'}L^{-A'} .
\]
首式按 \(p\le L\) 与 \(p>L\) 拆开，前者用 \(p^\sigma\le e\)，后者至多 \(L/\log L\) 枚。次式用 \(A_0^{-\sigma}=\exp(-(\log L)^2)\)。在真计数上 \(a\mid y\)，大 \(a\) 的点由此估计和除数矩可丢弃。

在余下 \(a\le A_0<N^{\eta/20}\) 中把 \(d\mid x\) 换成
\[
 1_{a\mid y}\left(1_{\{y/a\equiv X\bmod k\}}
             -1_{(y/a,k)=1}/\varphi(k)\right). \tag{2}
\]
此处减去的总量本身是任意对数幂小。的确，对固定 \(y\)，由 \(\lambda(ak)=\mu(a)1_{(a,k)=1}\lambda(k)\)，所减系数为
\[
 \sum_{\substack{a\mid(N,y)\\a\le A_0}}\mu(a)
 \sum_{\substack{ak\in J_d\\(k,Ny)=1}}\lambda(k)/\varphi(k)
 \ll_{A',\eta}\tau(y)L^{-A'} .
\]
这里用 [标记稿第 1 节](C-complete-pan-mark.zh.md) 的一致单模数和，\(Ny\le N^2\)，两端截点均至少 \(N^{.45}\)，故主项恰抵消。权的总重数已由第 2 节固定阶矩控制。

为将 (2) 中 \(a\mid y\) 分给任意个因子，作有限除数偏序反演
\[
 1_{a\mid\prod n_i}
 =\sum_{t_i\mid a}c_{\mathbf t}\prod_i1_{t_i\mid n_i},\qquad
 c_{\mathbf t}=\sum_{w_i\mid t_i}1_{a\mid\prod w_i}\prod_i\mu(t_i/w_i).
\]
这是对各 \((a,n_i)\) 逐次作 Möbius 反演。故
\(\sum_{\mathbf t}|c_{\mathbf t}|\le\tau(a)^{2q}\)，且非零项必有 \(a\mid\prod t_i\)。代入
\[
 n_i=t_i v_i,\qquad r_0=(\prod_i t_i)/a\le A_0^{800}=Z^{o(1)},\qquad
 y/a=r_0\prod_i v_i .
\]
每个变量仍在独立整数区间，Möbius 权精确成为 \(\mu(t_i)\mu(v_i)1_{(v_i,t_i)=1}\)。模数系数 \(|\lambda(ak)|\le\tau(a)\tau(k)\)。

## 4　任意一个短因子均可删除

若存在 \(Z\le n_i\le R\)，取第一个。设 \(n=v_i\) 的区间左尺度为 \(V\)，\(m=r_0\prod_{j\ne i}v_j\) 左尺度 \(M\)。可按实际非空因子区间的最小整数取尺度。把 \(k\) 切成二进段 \(k\asymp D\)。于是
\[
 MV\asymp X,\quad Z^{1/2}\le V\le N^{.01},\qquad
 D\gg Q/a,\quad D\le N^\theta/a,\quad
 DV\ll X^{17/33}N^{-.0001},\quad D/M\ll N^{-.4}.
\]
只须对每段每盒，令 \(|\gamma_k|\le\tau(k)1_{(k,X)=1}\)，\(|\alpha_m|\le\tau(m)^{800}\)，
\(\beta_n=1\) 或 \(\mu(n)1_{(n,t_i)=1}\)，证明
\[
 \sum_{m,n,k}\alpha_m\beta_n\gamma_k
 \left(1_{\{mn\equiv X\bmod k\}}-1_{(mn,k)=1}/\varphi(k)\right)
 \ll_{A'}X L^{-A'} . \tag{3}
\]
系数 \(\alpha_m\) 已吸收 \(r_0\mid m\) 的条件和其余所有分解，不需对 \(r_0\) 次数另计。盒内最大最小 \(m\) 比至多 \((1+\varepsilon)^{800}<1.01\)，用 Cauchy 后可对 \(m\) 主控以支撑于 \([.95,1.05]\)、在 \([1,1.01]\) 上至少 1 的固定非负光滑窗 \(W(m/M)\)。所有用于平方的 \(mn<X\)，含 \(n\mid X\) 的点也没有 \(mn=X\)。

具体地，应用 [短整数稿 (6)–(8)](C-complete-pan-long.zh.md) 与 [次幂稿第 3–4 节](C-complete-pan-subpower.zh.md) 的平方计算。下列核对说明适用性，特别是 \(\beta_n\) 的符号。

* 当 \(\beta_n=1\)，把 \(n\) 的平方满部分 \(w=\prod_{p^i\parallel n,\ i\ge2}p^i\) 限为 \(w\le L^{B_2}\)，并按 \(w\) 分开。较大 \(w\) 的 \(n\) 至多 \(O(V/L^{B_2/2})\) 枚，由平方满数为 \(u^2v^3\) 及调和尾得出。由次幂稿 (3) 和 \(\tau(m)\) 的固定阶矩，实际加权成本 \(\ll X L^{-B_2/4+O(1)}\)，均值也满足同界。若 \(\beta_n\) 含 Möbius 则自动只有 \(w=1\)。
* Cauchy 的长端平方范数至多 \(M L^{O(1)}\)。在另一端的平方中，记 \(g=(k_1,k_2)\)，\(h_0=(n_1,n_2)\)，\(G=L^{B_3}\)。归一化除以 \(MV^2\) 后，互素反演的取整误差 \(\ll (D/M)N^{o(1)}\)。相等 \(n_1=n_2\) 的真计数及其原始零频成本 \(\ll L^{O(1)}/V\)。不相等而 \(g>G\) 或 \(h_0>G\) 的相容三元组数 \(\ll MV^2/G\)。前者用 \(g\mid n_1-n_2\) 且 \(m\) 模 \(g\) 只有一个可能余类，后者直接数短变量对。每组三元组的模数权至多 \(\prod_{j=1}^2\tau(|mn_j-X|)^2\)，其平方和 \(\ll MV^2 L^{O(1)}\)，由次幂稿 (3) 取八次矩和 Cauchy 即得。故真计数成本 \(\ll G^{-1/2}L^{O(1)}\)。原始零频的大 \(h_0\) 部分在 \(g\le G\) 上，固定短变量对，对模数权求和只付调和对数幂。原始零频及中心化后合计零频的大 \(g\) 部分均由 [标记稿第 2 节](C-complete-pan-mark.zh.md) 的
\[
 \ll L^2\sum_{G<g\le 2D}\tau(g)^2
 \left(g^{-2}+(Vg)^{-1}+(g\varphi(g))^{-1}\right)
\]
控制。

* 对 \(g\le G\) 的合计零频，原始权连同两交叉项及均值积，括号为 \(1_{n_1\equiv n_2\bmod g}-1/\varphi(g)\)，外乘 \(M\widehat W(0)g/(k_1k_2)\)，要求 \((n_j,k_j)=1\)。无符号、固定 \(w\) 的每单位类偏差 \(\ll\sqrt V\,\tau(w k_j)\)，由平方自由展开和互素反演给出。用 \(\sum_{g\mid k,\ k\asymp D}\tau(k)^j\ll_j(D/g)\tau(g)^j L^{O_j(1)}\)，累计仍有任意对数幂余量。
* 有符号时，所需估计是 \(\mu(n)1_{(n,T)=1}\) 在任意模 \(g\le G\) 的单位类、任意该短区间上的和 \(\ll_{A''}V L^{-A''}\)，其中 \(T=t_i k_j\le N^2\)。使用
\[
 \mu\,1_{(\cdot,T)=1}=\mu*1_{\{\operatorname{rad}(\cdot)\mid T\}},\qquad
 \sum_{\operatorname{rad}(z)\mid T} z^{-1+1/\log L}\ll L^{O(1)}
\]
（第二式同第 3 节）。\(z>\sqrt V\) 的项由 Rankin 法任意对数小。对 \(z\le\sqrt V\) 且 \((z,g)=1\)，用 Möbius 函数的经典 Siegel–Walfisz 估计，因 \(\log(V/z)\gg L^{.01}\)，模 \(g\) 至多为 \(\log(V/z)\) 的固定幂。取足够大的节省后乘 \(V/z\) 作调和累计；不互素的 \(z\) 无贡献。这给出所需估计，常数可不有效。
* 剩余 \(g,h_0\le G\)、\(n_1\ne n_2\) 的非零频，两个 \(n_j\) 有相同平方满部分，所以 \(p_j=n_j/h_0\) 满足 \((h_0,p_1p_2)=1\)。短整数稿 (8) 的相位修正和三线性分组完全适用，\(\beta_{h_0 p_j}\) 各自附于该侧，模数权的除数幂也由 \(N^{o(1)}\) 吸收。归一化后的界为
\[
 \ll G^8 N^{o(1)}
 \left(X^{-17/20}(DV)^{33/20}+X^{-1}(DV)^{15/8}\right),
\]
有固定幂节省。此步沿用 [中央方块稿 (3)](C-complete-pan-bc.zh.md) 的 Bettin–Chandee 输入，不需要对固定窗引入变动导数。

先选 \(B_2\) 再选 \(B_3\)，使开方后仍足以支付所有 \(w\) 并保证 (3)。所有上述误差中的固定阶矩指数不依赖 \(B_2,B_3\)。恢复 \(\tau(a)\) 和反演系数后，\(a\) 求和只付 \(\sum_{a\mid N}\tau(a)^{1601}/a\ll L^{O(1)}\)，可用 (3) 的任意额外对数节省支付。

## 5　固定小因子，删除一槽与两槽可完成的盒

还留的 \(n_i\) 或小于 \(Z\)，或大于 \(R\)。前者逐一固定，记 \(r=r_0\prod_{n_i<Z}v_i\le Z^{801}\)。后者没有 Möbius 权，对数权已在第 2 节固定，故重命名所余 \(v_i=b_i\)，取 \(B_i\) 为其整数区间左端，有 \(B_i\ge N^{.009}\)。因原始乘积 \(y\le3N/4\)，大于 \(R\) 的因子至多 99 个。又 \(r=X^{o(1)}\)，故至少一个。每个盒在去掉外部常系数后正好给
\[
 \sum_{\substack{ak\in J_d\\(k,rX)=1}}\lambda(ak)\Delta_k .
\]
若 \((k,r)>1,\ (k,X)=1\)，则 (2) 中两项均为零，所以这里确可附加 \((k,r)=1\)。

若 \(B_i>N^{.506}\)，固定其余变量。其他因子有非单位则两项同为零，否则这一变量的真计数为 \(\# I_i/k+O(1)\)，均值为 \(\# I_i/k+O(\tau(k)/\varphi(k))\)。连同 \(\tau(k)\) 权求和，(1) 左端
\(\ll (X/r)N^{\theta-.506+o(1)}\)。

若 \(B_i B_j>N^{.758}\)，固定其余变量，化成单位 \(c\bmod k\) 与两个任意整数区间 \(I',I''\) 的
\[
 \sum_{u\in I',v\in I''}\left(1_{uv\equiv c\bmod k}
               -\frac{1_{(uv,k)=1}}{\varphi(k)}\right).
\]
此式一致为 \(O(k^{1/2+o(1)})\)，即使区间很短或超过整周期也成立。确实，在模 \(k\) 上按频率 \(z,w\) 展开，中心化后的完全和为
\(S(z,cw;k)-c_k(z)c_k(w)/\varphi(k)\)，这里 \(S\) 为普通 Kloosterman 和，\(c_k\) 为 Ramanujan 和。当一个频率为零时恰好消失。否则其绝对值
\[
 \ll k^{1/2+o(1)}(z,w,k)^{1/2}.
\]
第一项用经典 Weil 界。具体可对照本机公开仓快照
素模命题
和 素数幂命题 的末定理。按素数幂作 CRT，频率乘局部单位，局部界 \((j+1)p^{j/2}(z,w,p^j)^{1/2}\) 的乘积正给 \(\tau(k)k^{1/2}(z,w,k)^{1/2}\)，素模双零频率局部用平凡界。第二项由 \(|c_k(z)|\le(z,k)\) 和 \((z,k)(w,k)\le k(z,w,k)\) 得到。本次用的是纸面数学输入，未编译该快照。对 \(0<|z|,|w|\le k/2\)，区间的归一化 Fourier 系数各自 \(\ll 1/|z|,\ 1/|w|\)。故只损失
\[
 \sum_{z,w}\frac{(z,w,k)^{1/2}}{|zw|}
 \ll (1+\log k)^2\sum_{d\mid k}d^{-3/2}
 \ll (1+\log k)^2 .
\]
这证明了所述一致界。乘其余区间的整数点数，再对 \(k\le N^\theta/a\) 求和，(1) 左端
\(\ll (X/r)N^{3\theta/2-.758+o(1)}\)，而 \(3\theta/2=.7575\)。上述两种情形皆有固定幂节省。若只有一个或两个大因子，因 \(X/r=N^{1-o(1)}\)，必在已处理情形。

对固定 \(\mathbf t\)，小因子所有取值总成本只需
\[
 \sum_{\rm small}\frac1r\le (1+\log N)^{800}.
\]
外乘 \(\tau(a)\) 与反演系数，按第 4 节最后的调和估计累计，再按第 2 节的盒数累计。先取 \(B_1\) 控制边界，再取 \(A'\) 充分大，证得第 1 节的化归，全部次数都与 \(N\) 无关。

## 6　一个剩余构型

取 \(J=(N^\theta,N]\)、\(a=u=\ell=1\)、\(b=r_1r_2\)。两次 \(\Lambda\) 展开各取 \(j=2\)，其中四个 \(A_R\) 因子全取 1。各组的普通整数和对数因子的尺度指数依次取
\[
 (.245,.249),\qquad (.252,.254).
\]
取常数倍使 \(y\) 接近 \(N/2\)。两组乘积指数为 .494 与 .506，符合排序与 \(b^\eta\) 的约束。该项各变量对数皆非零，没有任何短槽，最长一槽 .254，最长两槽之和 .506。第 4、5 节均不对它给出所需估计。这里指分解中确有该种盒，未断言重组不同展开项后系数仍无抵消。第 1 节的绝对值条件可能比最终所需更强。
