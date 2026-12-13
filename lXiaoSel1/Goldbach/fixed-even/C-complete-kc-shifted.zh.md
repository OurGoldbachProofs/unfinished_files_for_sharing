# C　去掉因子标记后，平移列的单次检验和两列相关

采用项目 Dirichlet GRH，以下为纸面推论。这里没有把 [KC 标记计数](C-complete-kc-marked.zh.md) 中的因子数取成零。把标记改成斜率，真素数可以出现。这个方法在一次线性检验上可取得幂次节省，但两列内积保留了原来的整个误差。本文给出可用的范围和正交变换后的精确损失。

## 1　设置与结论

令 \(N\) 经过全部充分大偶数，\(L=\log N,\ I=[N/4,3N/4],\ H=|I\cap\mathbb Z|\)。固定 \(0<\varepsilon<1/4\)，取任意整数
\[
 e^{L^\varepsilon}\le A\le N^{1/2-\varepsilon},\qquad
 \varnothing\ne\mathcal D\subset [A,2A)\cap\mathbb Z,\qquad Z=N/A.
\]
置 \(e(t)=\exp(2\pi i t)\)，
\[
 P(n)=1_I(n)1_{\mathbb P}(n)\log n,\qquad
 R(n)=1_I(n)\sum_{k\le A}\frac{\mu(k)c_k(n)}{\varphi(k)},
 \qquad f=P-R,\qquad \widetilde g(n)=g(N-n),
\]
其中 \(P\) 在非素数处直接置零，\(c_k(n)=\sum_{t\bmod k}^{*}e(tn/k)\)。记
\[
 \mathfrak S_N=2\prod_{p>2}\big(1-(p-1)^{-2}\big)
             \prod_{p>2,\ p\mid N}\frac{p-1}{p-2},\qquad
 G_N=\frac{\sum_{p+q=N,\ p,q\in I}\log p\log q}{H\mathfrak S_N}.
\]
取固定非负 \(w\in C_c^\infty((1/2,5/2))\)，在 \([1,2]\) 上至少为 1。
令 \(W=\sum_{z\in\mathbb Z}w(z/Z)\asymp Z\)，行指标为整数 \(0\le h\le6N,\ z\in\mathbb Z\)，列指标为 \(a\in\mathcal D\)。定义
\[
 U_{(h,z),a}=\sqrt{w(z/Z)}f(h-az),\qquad
 V_{(h,z),a}=\sqrt{w(z/Z)}\widetilde f(h-az).
\]
写 \(m=H^{-1}\langle f,f\rangle,\ c=H^{-1}\langle f,\widetilde f\rangle\)，内积对所有整数求和。则
\[
 \boxed{\displaystyle
 \left\|\frac{[U\ V]^*[U\ V]}{WH}
     -\begin{pmatrix}m\,\mathrm{Id}&c\,\mathrm{Id}\\
                      c\,\mathrm{Id}&m\,\mathrm{Id}\end{pmatrix}
 \right\|_{\rm op}\ll_{\varepsilon,w} A^2N^{-1+o(1)}.}                \tag{1}
\]
标量有
\[
 m=L-\log A+O(1),\qquad c=\mathfrak S_N(G_N-1)+O_\varepsilon(e^{-c_\varepsilon L^\varepsilon}) \tag{2}
\]
其中 \(c_\varepsilon>0\)。式 (1) 的四块同时成立，含每一组依赖于 \(N\) 和真素数的系数。

## 2　Dirichlet GRH 给出的短频率估计

使用 [KC 稿第 1 节](C-complete-kc-marked.zh.md) 同一项目输入。主仓快照 8d11e31 的 twistedPrefix 覆盖主特征与非主特征，SHA-256 为 262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4。该前缀估计直接给下面 \(v=0\) 的情形。这里要改善大扭率的依赖，另从同一 GRH 前提推导，不把已有的线性扭率损失当作对数损失。

对 \(d\le A\) 的任意特征 \(\chi\)，以 \(\delta_\chi\) 表示主特征指标。对 \(|t|\le N^3\)，有
\[
 \sum_{p\in I}(\log p)\chi(p)(p/N)^{it}
 =\delta_\chi\int_I (x/N)^{it}\,dx+O(\sqrt N L^5).                 \tag{3}
\]
证明如下。\(D(s)=(s-1)^{\delta_\chi}L(s,\chi)\) 在 \(\Re s>1/2\) 全纯无零。对 \(1/2<\Re s\le4,\ |\Im s|\le 3N^6\)，有 \(|D(s)|\ll N^{O(1)}\)。对非主特征这由周期和消去后分部求和得出，对主特征可在系数中减去周期均值 \(\varphi(d)/d\)，再用 \(\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-s-1}dx\)。在 \(2+i\tau\) 取对数分支，Euler 乘积给中心值 \(O(L)\)。半径 \(3/2-1/(4L)\) 圆盘内 \(\Re\log D\ll L\)，Borel–Carathéodory 在半径 \(3/2-1/(2L)\) 给 \(|\log D|\ll L^2\)，Cauchy 导数估计得
\[
 |D'/D(\sigma+i\tau)|\ll L^3,\qquad 1/2+1/L\le\sigma\le 1+1/L,\quad|\tau|\le2N^6.
\]
对 \(-L'/L(s-it,\chi)N^{-it}\) 用截断 Perron，取 \(T=N^6\)，两个界截在与 \(I\) 内整点一致的半整数。起始线 \(1+1/L\) 的截断误差由
\(\sum_n(\log n)(X/n)^{1+1/L}\min(1,1/(T|\log(X/n)|))\ll NL^2/T\)
控制，近端按 \(|n-X|\) 求调和和。移至 \(1/2+1/L\)，只越过主特征的 \(1+it\) 极点。新竖边为 \(O(\sqrt N L^4)\)，横边为 \(O(NL^3/T)\)。极点两端作差得到积分，换回实端点成本 \(O(1)\)。真素数幂 \(p^j,\ j\ge2\) 总成本 \(O(\sqrt N L^2)\)，故 (3) 成立。

对 \(v\in\mathbb R,\ |v|\le N\)，令 \(B=1+|v|\)。取固定光滑紧支函数 \(\rho(u)\)，在 \([\log(1/4),\log(3/4)]\) 上恒等于 1。将 \(F(u)=\rho(u)e(v e^u)\) 作 Fourier 反演，按 \(e^{itu}\) 归一。由 Plancherel，
\(\|F\|_2\ll1,\ \|F'\|_2\ll B\)，故 Cauchy 配权 \(1+(t/B)^2\) 给
\(\int|\widehat F(t)|dt\ll\sqrt B\)。四次分部积分给 \(|t|>N^3\) 的总尾 \(O(B^4N^{-9})\)。代入 (3)，得到
\[
 \sum_{p\in I}(\log p)\chi(p)e(vp/N)
 =\delta_\chi\int_I e(vx/N)dx+O(\sqrt{NB}L^5).                    \tag{4}
\]

## 3　所有余数的平方和

对任意 \(d\le A,\ |v|\le N/(2dA)\)，证明
\[
 \sum_{r\bmod d}\left|\sum_{n\equiv r(d)} f(n)e(vn/N)\right|^2
 \ll N^{1+o(1)}(1+|v|).                                          \tag{5}
\]
把 \(P\) 的各余数和减去
\(\mathbf 1_{(r,d)=1}\varphi(d)^{-1}\int_I e(vx/N)dx\)。因 \(p\in I\) 大于 \(d\)，非单位类上全为零，单位类由特征正交与 (4) 得误差平方和 \(O(NBL^{10})\)。

对 \(R\) 改用加法特征。考察 \(0\le b<d\) 时
\(\sum_n R(n)e((v/N-b/d)n)\)。设 \(b/d\) 约分为分母 \(q\mid d\) 的分数。频率重合的唯一项是 \(k=q\) 的该分数，贡献
\[
 \frac{\mu(q)}{\varphi(q)}\sum_{n\in I\cap\mathbb Z} e(vn/N).
\]
此系数恰是 \(\varphi(d)^{-1}\sum_{(r,d)=1}e(-br/d)\)，由 Ramanujan 和公式得出。把和换为积分成本 \(O(B)\)，可由按单位区间积分得到。

其余有理频率与 \(b/d\) 的圆周距离至少 \(1/(dk)\)，故加上 \(v/N\) 至多改变一半的相对距离。对每个 \(k\) 用等比和界并放宽到所有 \(t\bmod k\)，排除重合点，得到总误差
\[
 \ll\sum_{k\le A}\frac{k}{\varphi(k)}
   \left(\log(2k)+
   \begin{cases}
     \|kb/d\|_{\mathbb R/\mathbb Z}^{-1},&q\nmid k,\\
     0,&q\mid k
   \end{cases}\right)
 \ll A N^{o(1)}.
\]
末步把 \(k\) 分成长度 \(q\) 的块，每块倒数和 \(O(q\log(2q))\)，且 \(q\le A\)。加法 Parseval 后，各余数的误差平方和 \(\ll B^2+A^2 N^{o(1)}\)，这被 (5) 吸收。对 \(\widetilde f\) 同式成立，只需把 \(r,v\) 换成 \(N-r,-v\)。

## 4　标量和矩阵

由 (5) 在 \(v=0\) 的界及除数展开 \(c_k(n)=\sum_{j\mid k,\ j\mid n}\mu(k/j)j\)，
\[
 |\langle f,R\rangle|+|\langle f,\widetilde R\rangle|
 \ll N^{1/2+o(1)}\sum_{k\le A}\frac{\sum_{j\mid k}j}{\varphi(k)}
 \ll A N^{1/2+o(1)}.
\]
这里第一个余数为 \(0\bmod j\)，第二个为 \(N\bmod j\)。两份 \(R\) 也以此式展开，每对同余在 \(I\) 中的计数等于 \(H\) 倍完整周期平均加 \(O(1)\)，总代价 \(A^2 N^{o(1)}\)。完整平均改用有理频率，约分后只允许相同分母相配，故
\[
 \langle R,R\rangle=H\sum_{k\le A}\mu^2(k)/\varphi(k)+O(A^2N^{o(1)}),\qquad
 \langle R,\widetilde R\rangle
 =H\sum_{k\le A}\mu^2(k)c_k(N)/\varphi(k)^2+O(A^2N^{o(1)}).
\]
第一和为 \(\log A+O(1)\)。事实上其系数是 \(1/n\) 与乘性函数 \(g\) 的 Dirichlet 卷积，后者在 \(p,p^2\) 的值分别为 \(\pm 1/(p(p-1))\)（依次为正、负），更高次幂为零。因此 \(\sum g(n)=1,\ \sum|g(n)|\log(2n)<\infty\)。第二和补全的 Euler 乘积为 \(\mathfrak S_N\)，绝对尾取 \(\sigma=\varepsilon/2\) 得
\[
 \ll A^{-\sigma}\prod_{p\mid N}\left(1+\frac{p^\sigma}{p-1}\right)
                \prod_{p\nmid N}\left(1+\frac{p^\sigma}{(p-1)^2}\right)
 \ll_\varepsilon A^{-\sigma}\exp(O_\varepsilon(L^\sigma)).
\]
整除 \(N\) 的素数在 \(L\) 处分开估计即可。再用 (3) 在 \(t=0,d=1\) 和 \(\log p=L+O(1)\)，可得 (2)。

对任意 \(f_1,f_2\) 各取 \(f\) 或 \(\widetilde f\)。当斜率相同，平移后 \(h\) 的范围完整覆盖 \(I\)，故矩阵元素严格等于 \(W\langle f_1,f_2\rangle\)。斜率不同时置 \(\Delta=a-b,\ d=|\Delta|\)。变元 \(x=h-az,\ n=h-bz\) 后，元素为
\[
 \sum_{x\equiv n(d)} f_1(x)f_2(n)
   w\!\left(\frac{n-x}{\Delta Z}\right).
\]
在 \(w(u)=\int\widehat w(\xi)e(\xi u)d\xi\) 的反演中，对 \(|\xi|\le N^\varepsilon\) 有
\(|v|=|\xi|A/d\le N/(2dA)\)。由 (5) 对两个余数向量作 Cauchy，积分后得到
\[
 \ll_w N^{1+o(1)}\int |\widehat w(\xi)|(1+|\xi|A/d)\,d\xi
 \ll_w N^{1+o(1)} A/d.
\]
其外的尾可用 \(|f|\le L+A\) 及 \(\widehat w\) 任意次衰减吸收。对每行、每列求和，\(d^{-1}\) 的和至多 \(2(1+\log A)\)。除以 \(WH\asymp N^2/A\)，即得 (1)。

## 5　单次检验的实际节省与两列相关的反演

对任意固定于整组行的复系数 \(\gamma=(\gamma_a)_{a\in\mathcal D}\)，得到
\[
 \frac1N\sum_{h=0}^{6N}\sup_{|b_z|\le1}
 \left|\sum_{Z\le z\le 2Z}b_z\sum_{a\in\mathcal D}\gamma_a f(h-az)\right|
 \ll Z\sqrt L\,\|\gamma\|_2.                                   \tag{6}
\]
这里 \(b_z\) 可随 \(h\) 变化。对每个 \(h\) 取绝对值之和，再对 \((h,z)\) 用 Cauchy 和 (1) 即可。当 \(|\gamma_a|\le1\) 且斜率取满，右端是 \(O(N\sqrt{L/A})\)。这是平均起点的真素数线性检验，允许 \(z\) 硬截断。它没有断言任一起点的同界，也没有把 (1) 的光滑矩阵换成硬截断。

检测原来的真素数对时，第二份线性组合依赖 \(h,z\)，并且与第一份有共同斜率。对任意单位向量 \(\gamma,\eta\)，(1) 给
\[
 (WH)^{-1}\langle U\gamma,V\eta\rangle
 =c\langle\gamma,\eta\rangle+O_{\varepsilon,w}(A^2N^{-1+o(1)}).
\]
两向量正交时得到幂小，但已经删光了同斜率的目标。两向量相同时每个方向都恢复同一个 \(c\)。将 \(U^*V/(WH)\) 左右分别乘任意酉矩阵，所有奇异值仍为 \(|c|+O(A^2N^{-1+o(1)})\)。更一般地用矩阵 \(T\) 取迹得到 \(c\,\mathrm{tr}(T)\) 加上误差 \(O(A^2N^{-1+o(1)}\|T\|_*)\)，其中 \(\|T\|_*\) 为奇异值和。归一 \(\mathrm{tr}(T)=1\) 时 \(\|T\|_*\ge1\)，不能借正交坐标数来减小原误差。斜率列按 \(+\) 和 \(-\) 组合后，两块二次型分别给 \(m+c\) 与 \(m-c\)，非负性只给 \(|c|\le m\)。

若某列偶数完全没有表示，则 \(c=-\mathfrak S_N+o(1)\)，而 \(m\ge(1/2+\varepsilon)L+O(1)\)，\(\mathfrak S_N\ll\log L\)（分 \(p\le L\) 与 \(p>L\)，前者用 Mertens 乘积）。这个缺失值与二次型非负性相容。反过来，对相同单位向量建立归一交叉内积实部高于 \(-(1-\delta)\mathfrak S_N\) 的固定裕量，将直接要求 \(G_N\ge\delta-o(1)\)。这里得到的是反演关系及 (6) 的线性节省，尚无这个二次型下界。
