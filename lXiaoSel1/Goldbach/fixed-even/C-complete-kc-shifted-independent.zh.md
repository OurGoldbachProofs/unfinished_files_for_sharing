RIGOROUS_PARTIAL_RESULT

# C　平移列与步长平均的独立复核

按项目已证 Dirichlet GRH 的口径，两稿的数学主结论均通过。两者对同一个给定偶数 \(N\) 有效，第一稿保留同斜率的未知相关量，第二稿取了偏移平均。二者均未得到该 \(N\) 的真素数对下界。

| cycle114 对象 | SHA-256 | 纸面结论 |
|---|---|---|
| [平移稿](C-complete-kc-shifted.zh.md) | `89843B247A84BC4A80E64F7C2F3C9441DC239C6269CB3B486D8648A6EE4978DA` | PASS，(1)–(6)。第 148 行的限制针对保留下来的标量 \(c\)，矩阵余项可精确消掉。 |
| [步长稿](C-complete-kc-step.zh.md) | `A5BB6B571FCC61BB6F06351584D272041EDB3CFCBE81C97551856CC80C6A976C` | PASS，(1)–(10) 及每侧 \(\gg Z\) 个好点。第 122 行若指实际绝对误差则有反例，应改为所给误差上界的尺度，见第 6 节。 |

两稿中的 \(Z\) 适用范围不同。平移稿令 \(Z=N/A\)，步长稿令 \(Z\ge1\) 独立变化。以下 \(L=\log N,\ I=[N/4,3N/4]\)，离散长度 \(H=\#(I\cap\mathbb Z)=N/2+O(1)\)，实长度恰为 \(N/2\)。

## 1　重算扭率损失

已核 twistedPrefix 第 14–17 行，SHA-256 为 `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4`。该声明为带主项的 \(\Lambda\) 前缀估计。直接 Abel 分部会付 \(1+|t|\)，大扭率处需要另证。下面用项目全特征右半平面无零声明，独立验证平移稿第 2 节，同时容许 \(d\le N\) 和任意子区间 \(J\subset I\)。

对模 \(d\) 的任意特征，令 \(\delta_\chi=1_{\chi\ {\rm principal}}\)，\(D(s)=(s-1)^{\delta_\chi} L(s,\chi)\)。主特征在 1 处的消极点值为 \(\varphi(d)/d>0\)，其余处由无零声明，故在 \(\Re s>1/2\) 全纯无零。去掉周期均值后前缀和 \(O(d)\)，分部求和及 \((s-1)\zeta(s)\) 的积分表示在 \(\Re s>1/2,\ \Re s\le4,\ |\Im s|\le3N^6\) 给 \(|D(s)|\le N^{O(1)}\)。不需要特征本原。

固定 \(|\tau|\le2N^6\)，圆心 \(2+i\tau\)。由 Euler 乘积和主特征的 \(\log(1+i\tau)\) 可选解析对数使中心值 \(O(L)\)。外、内半径分别取 \(3/2-1/(4L),3/2-1/(2L)\)。外盘 \(\Re\log D\ll L\)，Borel–Carathéodory 的半径代价 \(O(L)\)，内盘 \(|\log D|\ll L^2\)。从 \(1/2+1/L\le\sigma\le1+1/L\) 至内盘边界至少 \(1/(2L)\)，Cauchy 给 \(|D'/D(\sigma+i\tau)|\ll L^3\)。只需在各圆盘内选择对数分支。

对 \(|t|\le N^3\) 取 \(T=N^6\)，使用 \(-N^{-it}L'/L(s-it,\chi)\)。将两个截点各置于相邻半整数，保持端点的整数集合。截断 Perron 在 \(1+1/L\) 的误差为 \(O(NL^2/T)\)。对截点 \(X\asymp N\)，在 \(X/2<n<2X\) 用 \(1/|\log(X/n)|\ll N/|n-X|\)，其余用 \(\sum (\log n)n^{-1-1/L}\ll L^2\)。移至 \(1/2+1/L\)，新竖边的 \(1/s\) 积分付 \(O(L)\)，故竖边 \(O(\sqrt N L^4)\)，横边 \(O(NL^3/T)\)。对主特征只越过 \(s=1+it\)，两端留数之差为对应实区间的 \(\int (x/N)^{it}dx\)，端点恢复成本 \(O(1)\)，与 \(t\) 无关。扣除高次素数幂至多 \(O(\sqrt N L^2)\)。于是对所有这些 \(t\)，误差可统一放宽为 \(O(\sqrt N L^5)\)。

对 \(|v|\le N\)，设 \(B=1+|v|\)，\(F(u)=\rho(u)e(v e^u)\)，固定光滑截断 \(\rho\) 在 \(\log(I/N)\) 上为 1。以 \(e^{itu}\) 作反演，Cauchy 和 Plancherel 给
\[
 \|\widehat F\|_1
 \ll B^{1/2}(\|F\|_2^2+B^{-2}\|F'\|_2^2)^{1/2}\ll\sqrt B.
\]
四次分部积分后 \(|t|>N^3\) 的总尾 \(O(B^4 N^{-9})\)，即使乘 \(NL\) 仍可忽略。故真实可用的加法估计为
\[
 \sum_{p\in J}\log p\,\chi(p)e(vp/N)
 -\delta_\chi\int_J e(vx/N)\,dx
 \ll \sqrt{N(1+|v|)}\,L^5 . \tag{A}
\]
这一步解释了平方根扭率损失，并没有把区间素数扭和中的线性损失直接改成对数损失。

## 2　平移稿的余数平方和与两个标量

本节 \(d\le A\le N^{1/2-\varepsilon}\)，\(|v|\le N/(2dA)\)。\(P\) 在非单位类为零。对单位类扣 \(\int_I e(vx/N)dx/\varphi(d)\)，乘法 Parseval 将余数平方和写成全部特征误差平方和除以 \(\varphi(d)\)。由 (A) 得 \(O(NBL^{10})\)，没有多出 \(d\)。

对 \(R\) 作加法变换。设 \(0\le b<d\)，\(b/d\) 的既约分母为 \(q\)。唯一重合的既约频率是 \(k=q\) 对应的分数，含 \(b=0,q=1\)。其系数为 \(\mu(q)/\varphi(q)=c_d(-b)/\varphi(d)\)，与前述主项相同。离散和与积分相差 \(O(B)\)。非重合频率到 \(b/d\) 的距离至少 \(1/(dk)\)，加入 \(v/N\) 仍保留一半。将分母 \(k\) 的分子放宽至全体，排除可能重合点后，等比和的绝对总和至多
\[
 O\!\left(k\log(2k)+k\,1_{q\nmid k}/\|kb/d\|\right),
\]
其中 \(q\mid k\) 时第二项按零计。长度 \(q\) 的完整块倒数和 \(O(q\log(2q))\)，末块可补齐，且 \(q\le A\)。用 \(k/\varphi(k)\le\zeta(2)\sum_{j\mid k}1/j\ll L\)，故单个加法频率的误差 \(O(B+AL^2)\)。加法 Parseval 除以 \(d\) 后为 \(O(B^2+A^2L^4)\)，可被 \(O(NBL^{10})\) 吸收。反射只需换 \(r\mapsto N-r,\ v\mapsto-v\) 并乘相位。因此平移稿 (5) 可显式写成
\[
 \sum_{r\bmod d}\left|\sum_{n\equiv r(d)}g(n)e(vn/N)\right|^2
 \ll N(1+|v|)L^{10},\qquad g=f,\widetilde f. \tag{B}
\]

令 \(v=0\)，单个余数和至多 \(O(\sqrt N L^5)\)。展开 Ramanujan 和后，两个交叉误差分别取 \(0,N\bmod j\)，总量 \(O(A\sqrt N L^7)\)，因为 \(\sum_{k\le A}\sum_{j\mid k} j/\varphi(k)\ll AL^2\)。两份 \(R\) 的取整误差同理至多 \(O(A^2L^4)\)，不相容同余的完整密度和实际量均为零。相容时平均用有理频率计算，得到
\[
 \begin{aligned}
 H^{-1}\langle R,R\rangle&=\sum_{k\le A}\mu^2(k)/\varphi(k)+O(A^2L^4/N),\\
 H^{-1}\langle R,\widetilde R\rangle&=\sum_{k\le A}\mu^2(k)c_k(N)/\varphi(k)^2+O(A^2L^4/N).
 \end{aligned}
\]
第一和的系数为 \(1/n\) 与乘性 \(g\) 的卷积，\(g(p)=-g(p^2)=1/(p(p-1))\)，更高次为零。故 \(\sum g=1\)，绝对对数矩有限，主项 \(\log A+O(1)\)。第二和的局部因子在 \(p\mid N\) 时是 \(p/(p-1)\)，其余是 \(1-1/(p-1)^2\)，含 \(2\mid N\) 的因子 2。尾取 \(\sigma=\varepsilon/2\)，不整除 \(N\) 部分绝对收敛，整除部分按 \(p\le L\) 和 \(p>L\) 分开，\(\sum_{p\mid N}p^{\sigma-1}\ll_\varepsilon L^\sigma\)。尾界 \(A^{-\sigma}\exp(O_\varepsilon(L^\sigma))\ll e^{-c_\varepsilon L^\varepsilon}\)。

由 (A) 在 \(d=1,v=0\) 的特例，\(\langle P,P\rangle/H=L+O(1)\)。在 \(P=f+R\) 和反射式中分别减去两份交叉误差，得到
\[
 m=L-\log A+O(1),\qquad
 c=\mathfrak S_N(G_N-1)+O_\varepsilon(e^{-c_\varepsilon L^\varepsilon}).
\]
这里 \(G_N\) 是平移稿的中段对数权归一量。

## 3　四块 Gram 与同斜率回路

取 \(g_1,g_2\) 各为 \(f,\widetilde f\) 之一。在权支撑内 \(0<az<5N\)，故 \(x\in I\) 对应的 \(h=x+az\) 必在 \([0,6N]\)。当 \(a=b\) 时，整列内积精确等于 \(W\langle g_1,g_2\rangle\)。若 \(\Delta=a-b\ne0,\ d=|\Delta|\)，则 \(n-x=\Delta z\)，每个 \(x\equiv n\bmod d\) 产生唯一整数 \(z,h\)。不存在额外的离散 Jacobian。权为 \(w((n-x)/(\Delta Z))\)，Fourier 变量满足 \(v=N\xi/(\Delta Z)=A\xi/\Delta\)。当 \(|\xi|\le N^\varepsilon\) 时 \(2A^2|\xi|\le N\) 最终成立，故可用 (B)。余数向量上 Cauchy 后，单项绝对值
\[
 \ll NL^{10}\int|\widehat w(\xi)|(1+A|\xi|/d)\,d\xi
 \ll_w NL^{10}A/d .
\]
其外用 \(|f|\le L+A\) 和 \(\widehat w\) 任意次衰减即可。每块每行每列的 \(\sum_{b\ne a}1/|a-b|\le2(1+\log A)\)，\(WH\asymp_w N^2/A\)，于是四块同时有
\[
 \left\|\frac{[U\ V]^*[U\ V]}{WH}-
 \begin{pmatrix}m\,{\rm Id}&c\,{\rm Id}\\c\,{\rm Id}&m\,{\rm Id}\end{pmatrix}\right\|_{\rm op}
 \le \Lambda_0,\qquad \Lambda_0=C_{\varepsilon,w}A^2 L^{11}/N.
\]
这个算子界对依赖真素数的整个系数向量也有效。取 \(U\) 一块，利用 \(w\ge1\) 在 \([1,2]\)，得到硬截断上的平方和 \(\ll NZL\|\gamma\|_2^2\)。先对每个 \(h\) 取 \(b_z\) 的上确界，再对 \(O(NZ)\) 个 \((h,z)\) 用 Cauchy，除以 \(N\) 即得平移稿 (6)。\(\gamma\) 须在各行间固定。

记 \(D=\#\mathcal D,\ B_*=U^*V/(WH)=c\,{\rm Id}+E_*\)。有 \((E_*)_{aa}=0\)，\(\|E_*\|_{\rm op}\le\Lambda_0\)。正交方向间的交叉项不含 \(c\)，同一单位方向则为 \(c+O(\Lambda_0)\)。任意两侧酉变换不改变奇异值，它们都在 \(|c|\) 的 \(\Lambda_0\) 邻域内。对于矩阵 \(T\)，
\[
 {\rm tr}(TB_*)=c\,{\rm tr}(T)+{\rm tr}(TE_*),\qquad
 |{\rm tr}(TE_*)|\le\|T\|_*\Lambda_0.
\]
特别地 \(T={\rm Id}/D\) 时末项**恰为零**，结果精确为 \(c\)。\(\|T\|_*\ge1\) 在 \({\rm tr}(T)=1\) 下只限制这个通用上界的系数，不能当作实际余项的正下界。平移稿第 148 行所说不能缩小的量，应理解为同斜率的未知 \(c\)。

进一步，长度 \(2r\) 的闭合乘积 \((B_*^*B_*)^r\) 满足
\[
 \left|D^{-1}{\rm tr}((B_*^*B_*)^r)-|c|^{2r}\right|
 \le \binom{2r}2\Lambda_0^2(|c|+\Lambda_0)^{2r-2}.
\]
直接按因子展开，含单个 \(E_*\) 或 \(E_*^*\) 的迹为零，剩余项至少有两个误差因子。故增加固定次数的这种回路仍保留原相关量，而且偶次主项失去符号。若 \(G_N=0\)，则 \(c=-\mathfrak S_N+o(1)\)，与 \(m\ge(1/2+\varepsilon)L+O(1)\) 及 \(\mathfrak S_N\ll\log L\) 相容。若相同单位方向能另证实部 \(\ge-(1-\delta)\mathfrak S_N\)，将直接给 \(G_N\ge\delta-o(1)\)。现有正定性没有给出这一固定裕量。

## 4　步长平均的归一化与光滑权

以下重新取正整数 \(d\) 和实数 \(Z\ge1\)，令 \(D_0=dZ\le N/8,\ dZ^2\ge NL^{16}\)。可推出
\[
 Z\ge8L^{16},\qquad D_0\ge\sqrt N L^8,\qquad d\le N/(64L^{16})<N/4.
\]
只使用第 1 节 (A)。这里 \(d\) 可以大于 \(N^{1/2}\)，(A) 在证明中只用 \(d\le N\) 和对数增长控制，无需沿用 (B) 的频率限制。

写 \(x=p,\ y=N-q\)，\(x-y=p+q-N\)。当 \(x\equiv y\bmod d\) 时，\(z=s(x-y)/d\) 唯一，对 \(s=\pm1\) 都成立。把两边的点质量分别按 \(x,y\bmod d\) 分组，记 \(\rho_r=1_{(r,d)=1}/\varphi(d)\)。扣除两份实区间主密度 \(\rho_r,\rho_{N-r}\) 后的有号测度记为 \(E_r,F_r\)。两份主密度的贡献是
\[
 \sum_r\rho_r\rho_{N-r}\,D_0\int w(u)(N/2-D_0u)\,du
 = S_d(N)Z\int w(u)(N/2-D_0u)\,du.
\]
这里连续换元付 \(D_0\)，实长度交集正好为 \(N/2-D_0|u|\)，在支撑 \(1/2<u<5/2\) 上为正。CRT 在 \(p\mid d\) 排除 \(0,N\bmod p\)，若 \(p\mid N\) 只排除一类。提升至 \(p^a\) 乘 \(p^{a-1}\)，故局部因子恰为 \(p/(p-1)\) 或 \(p(p-2)/(p-1)^2\)。\(2\mid d\) 时给 2，\(d\) 奇时没有这个因子，此时奇 \(z\) 的真实项为零。无须假设 \((N,d)=1\)，并有 \(c_0\le S_d(N)\le d/\varphi(d)\ll L\)，\(c_0=\prod_{p>2}(1-1/(p-1)^2)>0\)。

因 \(p,q\in I\) 均大于 \(d\)，原始素数类都是单位。用乘法 Parseval 及 (A)，在任意前缀或后缀有 \(\ell^2\) 范数 \(O(\sqrt N L^5)\)。全区间上加入相位时有
\[
 \sum_r(|\mathcal E_r(v)|^2+|\mathcal F_r(v)|^2)
 \ll N(1+|v|)L^{10},\quad |v|\le N .
\]
反射的 \(F_r\) 先按 \(N-r\) 置换，再换 \(-v\) 与模 1 相位。不能要求 \(r\) 自身也是 \(F_r\) 的单位剩余类。

混合项中的连续积分函数 \(K(x)=\int_I w(s(x-y)/D_0)dy\) 满足 \(\|K\|_\infty\le D_0\|w\|_1\)，总变差 \(\le2D_0\|w\|_1\)，由两端平移差积分即可。两份混合项分部积分并用 \(\|\rho\|_2=1/\sqrt{\varphi(d)}\)，合计
\[
 \ll D_0\sqrt N L^5/\sqrt{\varphi(d)}
 \ll NZ\, L^{11/2}\sqrt{d/N}\ll NZ/L^{5/2}.
\]
双误差项反演时令 \(v=sN\xi/D_0\)。对 \(|\xi|\le D_0\) 用余数向量的 Cauchy，得到
\[
 \ll \frac{N^2 L^{10}}{D_0}
 \int(1+|\xi|)|\widehat w(\xi)|d\xi.
\]
前因子除以 \(NZ\) 后是 \(NL^{10}/(dZ^2)\le L^{-6}\)。外尾由两组测度的总变差和各为 \(O(NL)\) 控制，成本至多 \(O(N^2L^2\int_{|\xi|>D_0}|\widehat w|)\)。对固定光滑权可任意次分部积分，故合计满足步长稿 (3)。

## 5　硬窗与 \(\gg Z\) 的推导

硬区间 \(J\subset[1,2]\) 用 \(\delta=L^{-3}\) 的固定光滑非负单位质量核。先按闭包两端外扩、内缩 \(\delta\)，再卷积。核支撑严格在 \((-\delta,\delta)\) 内，故外包在原区间两端也为 1，内包在两端为零。内缩时不足长度取零。这对开闭、单点、变动端点同时有效。两包络的积分差 \(O(\delta)\)，且
\[
 |\widehat w_\pm(\xi)|\ll_j(1+|\xi|)^{-1}(1+\delta|\xi|)^{-j}.
\]
因此双误差低频部分 \(\ll NZL^{-6}/\delta=NZ/L^3\)，高频取 \(j=10\) 给 \(O(N^2L^2(\delta D_0)^{-10})=o(1)\)。主项差 \(\ll S_d(N)NZ\delta\ll NZ/L^2\)。由 \(B(M)\ge0\) 夹逼，(3) 的统一误差为 \(O(NZ/L^2)\)，空集直接成立。全窗系数为 \(N/2-3D_0/2\)，对任何长度为固定 \(\ell>0\) 的子区间，积分至少为 \(\ell N/4\)。

仅用一矩不能推出好点数。现独立验证足够的二矩。令
\[
 D(M)=\prod_{p>2,\ p\mid M}(p-1)/(p-2).
\]
对 \(M=N+s dz,\ Z\le z\le2Z\) 的偶数 \(M\)，取 \(R=N^{1/20}\)，筛除奇素数 \(p\le R\) 的 \(0,M\bmod p\)，根数 \(\rho(p)=2-1_{p\mid M}\)。所有目标对均幸存。令 \(g(p)=\rho(p)/p,\ h(p)=g(p)/(1-g(p))\)，平方自由乘法延拓，\(G=\sum_{j\le R}h(j)\) 限于筛支撑。对角反演给
\[
 |\lambda_e|=\frac{\prod_{p\mid e}(1+h(p))}{G}
       \sum_{\substack{j\le R/e\\ (j,e)=1}}h(j)\le1,
 \qquad \lambda_1=1 .
\]
展开平方得主项 \((N/2)/G\)。取整误差对每对 \(e,f\) 至多 \(\rho([e,f])\le ef\)，原稿的 \(O(R^6)\) 已足够。以概率 \(g(p)\) 独立选入 \(3\le p\le y=R^{1/12}\)，对数期望 \(\le2\sum_{p\le y}\log p/p\le4\log y\)，最后一步用 \(\sum_{p\le y}\lfloor y/p\rfloor\log p\le\log(\lfloor y\rfloor!)\)。Markov 给所选乘积 \(\le R\) 的概率至少 \(2/3\)。因此
\[
 G\ge\tfrac23\prod_{3\le p\le y}(1-g(p))^{-1}
 \gg(\log y)^2/D(M).
\]
乘以每对至多 \(L^2\) 的权，得到 \(B(M)\ll ND(M)\)。奇 \(M\) 时 \(B(M)=0\)，同界亦成立。

对每个奇 \(p\mid d\)，\(p\mid M\iff p\mid N\)。无论哪种情形，\(D(M)\) 的该局部因子除以 \(S_d(N)\) 的相应因子，恒为 \((1-1/(p-1)^2)^{-1}\)。故这部分总比值至多 \(c_0^{-1}\)。对 \(p>Z,\ p\nmid d\)，总比值 \(\ll\exp(O(L/Z))\ll1\)。余下平方展开为平方自由和，局部增量
\[
 b(p)=2/(p-2)+1/(p-2)^2\ll1/p,\qquad 2<p\le Z,\ p\nmid d .
\]
支撑中每个 \(j\) 与 \(d\) 互素，所以 \(j\mid N+s dz\) 只允许 \(z\bmod j\) 的一个剩余类。故
\[
 \sum_{Z\le z\le2Z}D(N+s dz)^2
 \ll S_d(N)^2\left(Z\prod_p(1+b(p)/p)+\prod_p(1+b(p))\right)
 \ll S_d(N)^2 Z .
\]
首积绝对有界，次积至多固定对数幂。此处即使 \(j>Z\) 也支付了格点误差 1。

对任一固定长度 \(\ell\) 的子区间，依 (3) 一矩至少 \(\ell S_d(N)NZ/8\)。剔除 \(B(M)<(\ell/32)S_d(N)N\) 的项至多损失 \(\ell S_d(N)NZ/16\)，因为候选 \(z\) 至多 \(2Z\) 个。再用上面的二矩 \(\ll S_d(N)^2N^2 Z\) 及 Cauchy 得剩余个数 \(\gg_\ell Z\)。它们都是偶数目标，每个有 \(\gg_\ell S_d(N)N/L^2\) 个有序素数对。两个符号各做一次，不要求两组 \(z\) 有交集。

## 6　不能还原指定目标的原因

\(d=1\) 需要 \(Z\ge\sqrt N L^8\)。取 \(Z=16L^{16},\ d=\lfloor N/(8Z)\rfloor\) 则 \(dZ^2\ge2NL^{16}-Z^2\ge NL^{16}\) 最终成立，此时 \(dZ\asymp N\)。这两种选择都没有指定哪一个 \(z\) 是好点。将 \(d\) 置零会同时破坏参数假设与 \(z\) 的唯一性。

**步长稿第 122 行建议更正。** 单点窗可说“现有误差上界的尺度 \(NZ/L^2\) 相比 \(N\) 发散”，不能说实际绝对误差一定这么大。取 \(d=1\)，\(Z\) 是不小于 \(\sqrt N L^8\) 的最小奇整数，\(J=\{1\}\)。参数条件最终满足，唯一格点 \(z=Z\) 对应奇数 \(M=N\pm Z\)。两素数都在 \(I\) 时不可能相加为奇数，故 \(B(M)=0\)，积分主项也为零，实际误差恰为零。这个反例仅针对误差的字面下界，(3) 与好点结论均不受影响。

**有限复算。** 对 \((N,A)=(120,4),(180,5),(210,6)\)，用有理数及素数指示代替对数权，固定 \(Z=N/A\) 并用硬窗 \([Z,2Z]\) 逐项核对平移重排，共 308 个四块元素。另对每个 \(1\le d\le30\) 枚举 CRT 类数和两侧 \(z=2,3,4\) 的离散计数，共 90 个局部因子和 180 个符号、步长组合。均相符。这些检查只验证有限恒等式，不用于证明光滑界或渐近结论。以上为本地纸面复核，未另行审计 GRH 依赖链、编译或提交。
