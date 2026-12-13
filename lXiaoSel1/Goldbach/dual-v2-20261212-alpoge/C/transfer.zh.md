# C 组　八组公告定理在指定偶数上的作用

2026-12-12，作者 Astra（C 组，a_input）。以下按题设采用公告陈述为定理，只核数学应用。文件内的证明占位不作本地形式化通过的证据。原筛的解析与数值输入依旧沿用[上一轮纸证](../../dual-v2-20261211-r2/C/synthesis.zh.md)和[独立复核](../../dual-v2-20261211-r2/reviews/C-independent.zh.md)。

**结论。** 第 7 组给出同一个表示的两项乘法阶保证。先前 \(G(83933/49374)\) 的指数保持不变。下文加强只证明每个充分大的偶数适用，**不继承原显式起点**。对 \(1+1\) 和排除指定的孤立漏点，本轮未得到证明。

## 1. 可直接检验的加强

设 \(N=g^h\) 是偶数，\(h\ge1\) 最大，故整数 \(g\ge2\) 不是完全幂。令
\[
 L=\log N,\quad C_N=\prod_{\ell>2\ {\rm prime}}\left(1-\frac1{(\ell-1)^2}\right)
       \prod_{\substack{\ell\mid N\\\ell>2\ {\rm prime}}}\frac{\ell-1}{\ell-2},
 \quad H_N=C_N N/L^2,\quad T=10^{14}.
\]
对每个充分大偶数 \(N\)，有 **多于 \(10^{-7}H_N\) 个不同的素数 \(p\)** 满足
\[
 \begin{gathered}
 p\nmid N,\qquad N=p+rq,\qquad q\ {\rm prime},\qquad
 r=1\ \text{或}\ r\ {\rm prime},\qquad r\le q^{34559/49374},\\
 \operatorname{ord}_p(2)\ge (p-1)/T,\qquad
 \operatorname{ord}_p(g)\ge (p-1)/T,\\
 \operatorname{ord}_p(N-p)=\operatorname{ord}_p(N)\ge (p-1)/(hT).
 \end{gathered}                                                     \tag{1}
\]
最后一行用 \(\operatorname{ord}_p(g^h)=\operatorname{ord}_p(g)/\gcd(h,\operatorname{ord}_p(g))\)。非完全幂时 \(h=1\)，一般 \(h\le L/\log 2\)。两底数相同时照旧取并集上界即可。乘法阶条件不能推出 \(r=1\)。

**原论证给出的支撑。** [郭等 v1 §2.4](https://arxiv.org/html/2612.04463v1#S2.SS4) 的实际外权从 \(P^-(N-p)\ge N^{100/1149}\) 的粗集合起步。[B153 外权定义](../../early/workers/unconditional-support-15/astra-physical-rows-153.md) 和 [B167 转移](../../early/workers/unconditional-support-15/astra-independent-universal-167.md) 保留同一集合。集外把该整数的外权定为零。集内除 18 后，扣掉高因子层正部和排除的半素数，逐点至多为合格 \(p\) 的指示函数。上一轮 574 格只收紧这个非负正部的上费。故可在最终右端仍限于该粗集合，原来另付的平方、低乘积及分界误差不变。这一步需要上游证明，单看 \(D_b\) 的抽象下界不足。删掉 \(p\mid N\) 及 \(p\le\sqrt N\) 至多损失 \(O(L+\sqrt N)=o(H_N)\)。因此可从 \(>(1.4\cdot10^{-7}-o(1))H_N\) 个合格 \(p\) 出发，每个都满足 \(P^-(N-p)>z=N^{1/80}\)。

## 2. 一个可随 \(N\) 变化的底数

对整数 \(a\in\{2,g\}\) 记 \(i_p(a)=(p-1)/\operatorname{ord}_p(a)\)。证明在所有 \(p\le N,\ p\nmid N,\ P^-(N-p)>z\) 中，\(i_p(a)>T\) 的个数至多
\[
 (256000/T+o(1))H_N.                                               \tag{2}
\]
下列估计对这两种 \(a\) 一致。这里只用全数域 ERH，其陈述给 \((s-1)\zeta_F(s)\) 的整延拓及右半平面零点位置。由解析延拓唯一性可用于任一所需数域。此前的 Dirichlet GRH 单独不能按同样方式覆盖非阿贝尔分裂域。Artin 全纯性和 Dedekind 商不需要另用。

### 2.1 分裂域、判别式和活动余类

令 \(K_d=\mathbb Q(\zeta_d,a^{1/d})\)，\(n_d=[K_d:\mathbb Q]\)。当 \(p\nmid ad\) 时，由 \(\mathbb F_p^\times\) 的循环性，\(d\mid i_p(a)\) 等价于 \(p\equiv1\bmod d\) 且 \(a\) 为模 \(p\) 的 \(d\) 次幂，亦即 \(p\) 在 \(K_d\) 完全分裂。若 \(d\mid i_p(a)\) 则 \(p\nmid d\) 自动成立。

写 \(\alpha=a^{1/d}>0,\ F=\mathbb Q(\zeta_d)\)。\({\rm Gal}(K_d/F)\) 由 \(\sigma\mapsto\sigma(\alpha)/\alpha\) 嵌入 \(\mu_d\)，阶数 \(r_0\mid d\)，故 \(\alpha^{r_0}=a^{1/e}\in F,\ e=d/r_0\)。若 \(a^{1/e}\) 的有理次数是 \(j\)，取域范数得到有理数的 \(e\) 次幂等于 \(a^j\)。因 \(a\) 各素因子指数的最大公因数为 1，必有 \(e\mid j\)，于是 \(j=e\)。若 \(e>2\)，它生成的实子域缺失非实共轭，与圆分域的子扩张均为 Galois 矛盾。故
\[
 n_d\ge d\varphi(d)/2 .
\]

对 \(F'=\mathbb Q(\zeta_{dm})\) 同理，\(\alpha\) 的相对极小多项式为 \(X^s-\alpha^s\)，\(s=[F'(\alpha):F']\mid d\)。幂基判别式的绝对值按每个嵌入为 \(s^s a^{s(s-1)/d}\)。用相对判别式整除幂基判别式，及圆分域根判别式至多 \(dm\)，可得
\[
 \frac{\log|\operatorname{disc}(F'(\alpha))|}{[F'(\alpha):\mathbb Q]}
 \le\log(dm)+\log d+\log a.
\]
取 \(m=1\) 还说明 \(K_d\) 只在 \(ad\) 的素因子上可能分歧。若 \((m,dN)=1\)，因 \(a\mid N\)，\(K_d\) 与 \(\mathbb Q(\zeta_m)\) 的交在所有有限素数上不分歧，由 Minkowski 判别式界，交为 \(\mathbb Q\)。故合成域的群为直积，条件“完全分裂且 \(p\equiv N\bmod m\)”是中心单元素共轭类 \((1,N\bmod m)\)。

用 [Lagarias–Odlyzko–Serre 定理，Sutherland 命题 4.1，第 32 页](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C05C4437EB4691A8728D8A41340BC1F0/S205050941500033Xa.pdf/div-class-title-computing-images-of-galois-representations-attached-to-elliptic-curves-div.pdf#page=32)。在有理数域上单元素共轭类的误差为 \(O(\sqrt N(\log|\operatorname{disc}K|/[K:\mathbb Q]+L))\)，绝对常数一致。故 \(d,m\le N,\ (m,dN)=1\) 时
\[
 \#\{p\le N:\ p\nmid N,\ d\mid i_p(a),\ p\equiv N\bmod m\}
 =\frac{\operatorname{Li}(N)}{n_d\varphi(m)}+O(\sqrt N L).             \tag{3}
\]
计数左端默认 \(p\) 素。去掉 \(p\mid N\) 与 \(p\mid d\) 至多额外 \(O(L)\) 项。高度 \(\log a\le L\) 已含在一致误差中。

### 2.2 两次用的初等上筛

令 \(M=N^{1/16}=z^5\)，\(P\) 为待筛的 \(\ell\le z\) 的素数积。设每个平方自由 \(m\mid P\) 的命中数为 \(X\beta(m)+R_m\)，\(\beta\) 乘性，\(0<\beta(\ell)<1\)。置 \(b(\ell)=\beta(\ell)/(1-\beta(\ell))\)，乘性延伸。记 \(G=\sum_{j\mid P,j\le M} b(j)\)。上筛界为
\[
 X/G+\sum_{\substack{s,t\mid P\\s,t\le M}}|R_{[s,t]}| .                \tag{4}
\]
事实上令 \(y_j=\mu(j)b(j)/G\)（仅上述 \(j\)），解 \(\sum_{s:j\mid s}\lambda_s\beta(s)=y_j\)。反演得 \(\lambda_1=1\)，且
\[
 |\lambda_s|=\frac{b(s)}{\beta(s)G}
      \sum_{\substack{u\mid P,\ u\le M/s\\(u,s)=1}}b(u)\le1,
\]
因为把每个 \(u\) 乘以 \(s\) 的各因子，均进入 \(G\)。以命中除数上 \(\lambda_s\) 之和的平方作上界。主二次型由 \(1/\beta((s,t))=\sum_{j\mid(s,t)}1/b(j)\) 化为 \(\sum_j y_j^2/b(j)=1/G\)。

以 \(b(j)\) 归一化所有 \(j\mid P\)，各素数独立选入，概率 \(\beta(\ell)\)。以下两处均有 \(\mathbb E\log j\le2\log z+O(1)\)，由 \(\sum_{\ell\le z}\log\ell/\ell=\log z+O(1)\) 得到。因 \(\log M=5\log z\)，Markov 给 \(1/G\le2\prod_{\ell\mid P}(1-\beta(\ell))\) 对充分大的 \(N\) 成立。

### 2.3 小因子合成的除数

若 \(i_p(a)>T\) 且每个素因子均 \(\le L^8\)，按重数累乘至首次超过 \(T\)，取到某个除数 \(T<d\le TL^8\le L^9\)。对各这样的整数 \(d\)，使用 (3) 并筛去 \(\ell\mid N-p\)，筛素数只取 \(\ell\le z,\ \ell\nmid dN\)，此时 \(\beta(\ell)=1/(\ell-1)\)。由 (4) 两重余项和在全部 \(d\) 上至多 \(O(L^9 M^2\sqrt N L)=o(H_N)\)。

设 \(A(d)=\prod_{\ell\mid d,\ell>2}(\ell-1)/(\ell-2)\)。把每个奇素数处的局部因子写成 \((1-1/\ell)(1-1/(\ell-1)^2)\)，用 Mertens 乘积和收敛尾积，得
\[
 \prod_{\ell\le z,\ \ell\nmid dN}(1-1/(\ell-1))
 \le 3 C_N A(d)/\log z.
\]
遗漏的 \(N,d\) 大素因子和重叠因子只会放大右侧。由 \(\operatorname{Li}(N)\le2N/L\)，(4) 对每个 \(d\) 的主项至多 \(1000\,H_N A(d)/n_d\)，这里 \(2\cdot2\cdot3\cdot80=960\)。

奇素数处 \((\ell-1)^2/(\ell(\ell-2))=(1-1/(\ell-1)^2)^{-1}\)，对所有整数 \(\ell\ge3\) 的乘积为 2，故 \(A(d)\le2d/\varphi(d)\)。展开 \((d/\varphi(d))^2=\sum_{v\mid d}u(v)\)，其中 \(u\) 支持平方自由数，乘性且 \(u(\ell)=(\ell/(\ell-1))^2-1\)。对 \(d=vk>T\) 先求和，\(\sum_{k>T/v}1/k^2\le 2v/T\)，所以
\[
 \sum_{d>T}\frac{A(d)}{n_d}\le4\sum_{d>T}\varphi(d)^{-2}
 \le\frac8T\prod_\ell(1+u(\ell)/\ell)
 \le \frac8T e^{\pi^2/3}<\frac{256}{T}.
\]
这里 \(u(\ell)/\ell\le2/(\ell-1)^2\)。由此付清 (2) 中唯一不趋零的系数。

### 2.4 三个大素因子区间

余下 \(i_p(a)\) 有素因子 \(\ell>L^8\)。

1. \(L^8<\ell\le\sqrt N/L^8\)。在 (3) 取 \(m=1,d=\ell\)。由 \(n_\ell\ge\ell(\ell-1)/2\)，主项和 \(O(N/L^9)\)，余项和 \(O(N/L^7)\)。两者均为 \(o(H_N)\)。
2. \(\sqrt N/L^8<\ell\le\sqrt N L^8\)。只用 \(p=1+\ell j\) 和 \(1\le j\le(N-1)/\ell\)。此时 \(p>z\)。同时筛 \(1+\ell j\) 与 \(N-1-\ell j\) 的小素因子。对每个素数 \(v\le z\)，禁类数 \(\nu(v)=1\) 若 \(v\mid N\)，否则为 2，因为 \(v\ne\ell\)。尤其 \(\nu(2)=1\)。由中国剩余定理，\(\beta(v)=\nu(v)/v,\ |R_m|\le 2^{\omega(m)}\)，取 \(X=(N-1)/\ell\)。对奇素数 \(v\nmid N\)，\(1-2/v=(1-1/v)^2(1-1/(v-1)^2)\)，在 \(v\mid N\) 处乘 \((v-1)/(v-2)\)。故 (4) 给每个 \(\ell\) 的上界 \(O(C_NN/(\ell L^2)+M^2N^{o(1)})\)。该区间素数倒数和 \(O((\log L)/L)\)，由倍长分段和素数计数上界可得。总计 \(o(H_N)+N^{5/8+o(1)}=o(H_N)\)。这一步同时利用补数粗度。只筛 \(p\) 会少一份对数节省。
3. \(\ell>\sqrt N L^8\)。必有 \(\operatorname{ord}_p(a)<\sqrt N/L^8\)。所计素数均整除 \(\prod_{1\le j\le\sqrt N/L^8}(a^j-1)\)。对数至多 \(O((N/L^{16})\log a)=O(N/L^{15})\)，故相异素因子个数 \(o(H_N)\)。

这证明 (2)。对 \(a=2,g\) 的损失相加至多 \((5.12\cdot10^{-9}+o(1))H_N\)，与 §1 合并即得 (1)。全部损失为指定 \(N\) 上的估计，不取偶数平均。未给这些 \(o(1)\) 的统一数值起点，故不对加强版使用上一轮的 \(E_7(14000)\)。

## 3. 八组对原目标的判定

| 组 | 核对及结论 |
|---|---|
| 1　abc 与 Szpiro | 取 \(p+(N-p)=N,\ p\nmid N\)。在已筛的无平方补项上 \({\rm rad}(p(N-p)N)=p(N-p){\rm rad}(N)\ge N-1\)。给出的 \(N\le K\,{\rm rad}^{1+\varepsilon}\) 允许同样的真素数及粗半素数，分不出 \(r=1\)。Szpiro 给曲线不变量的导子控制，缺从漏点到违例曲线的构造。 |
| 2　有效 Roth 与 子空间 | Roth 需次数至少 2 的代数目标及超二次逼近。\(p/N\) 不带这样的逼近。子空间版本还要求独立标架、乘积小量及高度超过包含系数和局部集合的阈值。把变化的 \(N\) 直接放入线性式时系数高度已达 \(\log N\)，候选点只有同阶高度。 |
| 3　有效 Mordell、Shafarevich | 需要亏格至少 2 或相应好约化资料。\(p+x=N\) 为直线，\(p+rq=N\) 可用 \(r,q\) 自由参数化，未出现亏格至少 2 的固定曲线。 |
| 4　Vojta 与 Bombieri–Lang | 高度不等式保留例外闭集，一般型结论须核对支配或子簇类型。上面两个有理参数空间不提供所需的一般型对象。未得到指定 \(N\) 的素数计数下界。 |
| 5　有效 Zilber–Pink | 公告对象包括纯及混合 Shimura 数据上的最优子簇。有限域中随 \(p\) 改变的乘法阶关系没有给出这个复代数模型。实际处理方式在 §2 的分裂域。 |
| 6　候选绝对 shtukas | 此批未给可代入的定量素数分布、迹公式或误差界，不能据此更改筛的水平。 |
| 7　ERH、Artin、Dedekind | 给出 (1) 的附加限制。分裂条件由单个素数的 Frobenius 控制，不能据此把 \(N-p\) 从双因子改成单因子。只利用全数域 ERH 已足够。 |
| 8　Skolem、多项式取值、和积 等 | 未有固定阶线性递推刻画 Goldbach 漏点。二元整数多项式稀值结论要求在全体整数对上有下界，\(x+y\) 与 \(xy\) 均不满足。对 \(s\) 个素数的集合 \(A\)，\(\#AA=s(s+1)/2\) 已满足任意固定正损失指数下的大乘积选项，不能强制 \(N\in A+A\)。 |

**漏点检验。** 即使已知某区间的漏点数 \(\ll X^{.12348}\log^C X\)，也未排除一个漏点。对该单点用三集和积结论，大于带负幂损失的下界自动成立。另一方面，(1) 的坏乘法阶集合已很稀，但好乘法阶条件在半素数上同样可能成立。原来的同一偶数奇偶差、中央粗筛的坏项以及压低 \(a\) 所需的新角区上界均未由这次转移解决。

**冻结出处。** [上轮作者稿](../../dual-v2-20261211-r2/C/synthesis.zh.md) SHA-256 前缀 BC83D644，[独审](../../dual-v2-20261211-r2/reviews/C-independent.zh.md) BE7D4D7A，全数域 ERH BABFB014，Artin 陈述 0F3662F9。
