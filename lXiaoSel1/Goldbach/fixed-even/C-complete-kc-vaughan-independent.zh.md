RIGOROUS_PARTIAL_RESULT

# C　粗数 Vaughan 恒等式和真对数权列和独立复核

**PASS。** 依项目采用的 Dirichlet GRH 和主仓 KC 双线性输入，接受原稿 (1)–(7)。每个目标对数幂 \(D>0\) 必须在 \(k\) 之前固定。若改用 \(B\log L\) 的标记带下限，还须在 \(k\) 和低分母截断之后取得足够大的 \(B\)。下面不借助合数区间主项、平方上权或既有 Liouville 消去结论，直接检查每个误差来源。最后的分布精度只覆盖有足够标记的层。

| 冻结来源 | SHA-256 |
|---|---|
| [原稿](C-complete-kc-vaughan.zh.md) | `7B2404D1C61F4E333EBB7C9E2C556BC176991EBAA3285EA92BA355B9E34A4F90` |
| 分工 | `F4E101F5FF3FA27F8989127BD2531F4F40217469266E4A155748C121CB15CB3F` |
| KC 定理第 8–42 行 | `42C79BD2231E06E238F60CBD5585ED8CE0A8AB814CC6C910BBCBC1DDF5B97074` |
| KC 组装第 326 行起 | `9EA32B09FC9E9918584DD2F7DB2CFD59C31F83E69A7553D1B242F9C9F1BC29E3` |
| twistedPrefix 第 14 行 | `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4` |
| [标记独审 §1–2](C-complete-kc-marked-independent.zh.md) | `48F4E7B1CB4748369C797249A9BDEAC62EB73B3874847977453F2133B0DCABDC` |
| [逐列独审 §2](C-complete-kc-columns-independent.zh.md) | `C54DF926BF80A78C7A3DE2B5D378AC4BC355DC602DF93A376922398836B58327` |
| [小商独审 §1](C-complete-kc-small-independent.zh.md) | `7C0AA59F2604F5617407ABF38D3D54B02F993A2219F2B3A95ECA36BEAC801DFB` |
| [投影独审 §1](C-complete-kc-projection-independent.zh.md) | `39405E27FA472714F09E185E19995658BA230626535D2CF124C4366DF3332746` |

固定充分大偶数 \(N,\ L=\log N,\ I=[N/4,3N/4]\)，\(J\subset I\) 任意实子区间。设 \(0<\alpha<\beta<1/2,\ \zeta=(1+\beta)/2,\ Z=\exp(L^\zeta),\ U=N^{1/10}\)。从各带 \((e^{\lambda_i},e^{2\lambda_i}]\) 取一枚不整除 \(N\) 的素数，记所有乘积为 \(\mathcal A\)。要求 \(7\lambda_i\le\lambda_{i+1},\ \lambda_k\le L^\beta\)，且 \(\lambda_1\ge L^\alpha\) 或第 5 节的多对数下限。\(V=\sum_a1/a\sim(\log2)^k\)。令
\[
 \mathcal B_F(c;J)=\sum_{a\in\mathcal A}\sum_{\substack{z\ge1,\ (z,N)=1\\x=N-az\in J}}c(z)F(x),\qquad |c(z)|\le1 .
\]
此时 \((x,N)=1\)。目标等式的误差须同时一致于 \(J\)、带和列权。

## 1　小模全特征的 \(\mu_r\) 前缀

设 \(\mathcal P=\{p\le Z\}\cup\{p:p\mid N\}\)，\(r\) 为避开 \(\mathcal P\) 的完全乘法指标，\(\mu_r=r\mu\)。本节给出一条独立于外引 Davenport 指数和的验证。只需项目的全特征前缀
\[
 \Psi_\chi(X)=\sum_{n\le X}\Lambda(n)\chi(n)
 =\delta_\chi X+O(\sqrt X\log^2(2qX)),
\]
其中 \(\delta_\chi\) 为主特征指标，不要求本原。

写 \(L_\chi(s)\) 为 Dirichlet 函数。由周期求和 \(\sum_{n\le t}\chi(n)=\delta_\chi(\varphi(q)/q)t+O(q)\)，可把 \(L_\chi\) 延至 \(\Re s>0\)，仅主特征在 1 有单极点。由 \(\Psi_\chi\) 的估计，
\[
 -\frac{L_\chi'}{L_\chi}(s)=\delta_\chi\frac{s}{s-1}
 +s\int_1^\infty(\Psi_\chi(t)-\delta_\chi t)t^{-s-1}\,dt .
\]
右边余项在 \(\Re s>1/2\) 解析，由唯一性排除此半平面内的零点。令 \(F_\chi(s)=L_\chi(s)((s-1)/(s+1))^{\delta_\chi}\)，在 1 处作可去延拓。以 \(2+it\) 为心、半径 \(11/8\) 的圆盘上，\(F_\chi\) 解析非零，周期求和给 \(|F_\chi|\ll q(2+|t|)\)。中心由绝对收敛的 Euler 级数可选 \(|\log F_\chi|\ll1\) 的分支。Borel–Carathéodory 在半径 \(5/4\) 的内盘给 \(|\log F_\chi|\ll\log(2q(2+|t|))\)。故有绝对常数 \(C_0\)，
\[
 |1/L_\chi(\sigma+it)|\ll(q(2+|t|))^{C_0}
 \qquad(3/4\le\sigma\le2).
\]

取整数 \(b>C_0+2\)。对 \(\sum_{n\le X}\mu(n)\chi(n)(X-n)^b/b!\) 的 Mellin 积分，核为
\(X^{s+b}/(s(s+1)\cdots(s+b)L_\chi(s))\)。
从 2 移至 \(3/4\)，总量 \(\ll_b q^{C_0}X^{b+3/4}\)。作步长 \(T=X/\log^{E+1}X\) 的 \(b\) 阶前差分并除以 \(T^b\)，\(n\le X\) 的权恰为 1，其后至 \(X+bT\) 权有界，得到
\[
 \sum_{n\le X}\mu(n)\chi(n)
 \ll_{b,E}q^{C_0}X^{3/4}\log^{b(E+1)}X+T+1
 \ll_{C,E}X\log^{-E}X
\]
在 \(q\le L^C,\ X\ge\sqrt{U/2}\) 一致，因 \(\log X\gg L\)。

若 \(\mathcal S\) 是全部素因子在 \(\mathcal P\) 中的整数且含 1，则 \(\mu_r=\mu*1_{\mathcal S}\)。确实 \(p\in\mathcal P\) 时每个正次幂上的卷积为 \(1-1=0\)，其他素数处恢复 \(\mu\)。乘 \(\chi\) 后仍可逐因子拆分。取 \(\sigma=1/\log Z\)。在 \(p\le Z\) 上 \(p^\sigma\le e\)，且 \(\sigma<1/4\) 时 \(p^{-1+\sigma}\le2^{-3/4}<1\)。在 \(p>Z,\ p\mid N\) 上总和 \(\ll Le/Z\)。因此 \(\sum_{s\in\mathcal S}s^{-1+\sigma}\ll L^{C_1}\)，其中 \(C_1\) 固定。卷积中 \(s\le\sqrt y\) 的部分对普通 \(\mu\) 提高 \(E\) 吸收 \(L^{C_1}\)。其余相对成本 \(\ll L^{C_1}\exp(-(\log y)/(2L^\zeta))\)。对全部 \(y\ge U/2\) 仍比任意 \((\log y)^{-E}\) 小，因为 \(t^E e^{-t/(2L^\zeta)}\) 在 \(t\ge\log(U/2)\) 最终递减。故 (2) 在无限尾上也成立。

## 2　常数和导数的符号

对固定 \(N\)，在 \(s>1\) 上有
\[
 A(s)=\sum_d\mu_r(d)d^{-s}=\frac1{\zeta_{\rm Riemann}(s)}
          \prod_{p\in\mathcal P}(1-p^{-s})^{-1}.
\]
设 \(V_r=\prod_{p\in\mathcal P}(1-1/p)\)。倒数 zeta 在 1 的导数为 1，有限乘积的导数乘到零上，故 \(A(1)=0,\ A'(1)=V_r^{-1}\)。由 (2) 取 \(q=1\) 和指数 \(E+4\)，分部求和给 \(1\le s\le2\) 上原级数和导数在 \(U\) 以后的尾均 \(O_E(L^{-E})\)。因此可令 \(s\downarrow1\)。导数项为 \(-\mu_r(d)\log d/d\)，所以
\[
 S_0=\sum_{d\le U}\mu_r(d)/d=O_E(L^{-E}),\qquad
 S_1=\sum_{d\le U}\mu_r(d)\log d/d=-V_r^{-1}+O_E(L^{-E}).
\]
这是 (3) 的符号，随后进入 (6) 的是 \(-S_1\)。

## 3　Vaughan 分解和 KC 的唯一长乘积

因 \(r\) 完全乘法，\(\mu_r*r=1_{\{1\}},\ \Lambda_r*r=\log_r\)。由 \(\Lambda_r=\mu_r*\log_r\)，把 \(\mu_r\) 分成两段。长段中只对 \((\Lambda_r)_{\le U}\) 的部分应用 \((\mu_r)_{>U}*r=1_{\{1\}}-(\mu_r)_{\le U}*r\)，即得原稿 (4)。\((\Lambda_r)_{\le U}\) 在 \(I\) 上为零。剩余长乘积的两轴是
\[
 \alpha_m=1_{m>U}\mu_r(m),\qquad
 \beta_n=r(n)\sum_{e\mid n,\ e>U}\Lambda(e).
\]
每个矩形上将两轴外补零。此时 \(|\alpha_m|\le1,\ 0\le\beta_n\le\log n\le L\)，两者均支撑于大于 \(U\) 且与 \(N\) 互素的整数，第一轴最小素因子严格大于 \(Z\)。对子段任意再截，若非空则使用 (2) 的前缀端点均可取 \(\ge U/2\)。插入 \(m^{it}\) 多付 \(O(1+|t|)\)。对 \(q\le L^{A_0}\) 的全体特征取 \(E>2A_1+2\)，得 CondM 所需的第一轴倍长尺度 \(M L^{-A_1}\)。包括主特征和非本原特征。

KC 取 \(\theta_2=\beta,\ \iota=(1/2-\beta)/2,\ \varrho=1/2\)，轴系数幂 1，节省 \(D_*=10D+200\)。先取 \(A_0,A_1,k_0\)，固定 \(k\ge k_0\) 后才得到 \(B_0\)。HypP 对模 \(N\kappa,\ 1\le\kappa\le L^{A_0}\) 的所有非主特征用 twistedPrefix 去素数幂及 Abel，除以第一带尺度后 \(\ll L^{A_1+2}e^{-\lambda_1/2}\)。外层 hZF 在组装中仅为每带倒数和 \(\ge1/2\)，Mertens 和删点 \(O(Le^{-\lambda_1})\) 直接给出该步，沿用 Prop33、Prop34。这里没有从小模 CondM 推出大模 HypP。

令 \(s=\lceil2D+30\rceil\)。每轴的整数倍长段切相对宽度 \(O(L^{-s})\) 的半开子段。非空段的倍长基点 \(\ge U/2>N^{1/11}\)，遇 \(mn\in I\) 时两基点乘积在 \([N/16,N]\)。内格整格 \(mn\le3N/4\)，取 KC 的 \(\eta=1/32\)。每格用相同 \(c(z)1_{(z,N)=1}\)，乘回 \(V\asymp_k1\)，共 \(O(L^{2s+2})\) 格，\(2s+2-D_*\le-6D-136\)。端点格上 \(x=mn\) 距某个端点 \(O(NL^{-s})\)，取整引起的 \(O(N^{1-1/11})\) 已被吸收。其总量至多
\[
 L\sum_{\rm edge}\tau(x)\tau(N-x)
 \ll L\sqrt{(NL^{-s}+1)NL^{15}}
 \ll NL^{17/2-s/2}\le NL^{-D-13/2}.
\]
用到 \(\sum_{n\le N}\tau(n)^j\ll_j NL^{2^j-1}\)。逐素数，\(j\) 个除数在 \(p^b\) 上的指数向量可按每层高度记录哪些指数达到该高度，形成 \(2^j\) 个子集出现次数之和为 \(b\) 的单射。因此 \(\tau^j\le\tau_{2^j}\)，再用调和和即可。两种格子的误差均与 \(J\) 长度无关。

## 4　短除数与平方因子

在 \(\mathcal B\) 口径，\((x,N)=1\) 且 \(x\in I\)。素数时必有 \(x>Z\)。将真素数对数权换为 \(\Lambda_r\) 的总损失至多
\(\max_{n\le N}\tau(n)\sum_{p^j\le N,\,j\ge2}\log p=N^{1/2+o(1)}\)。
由完全乘法，短项恰为
\[
 r(x)\left(\sum_{d\le U,\,d\mid x}\mu_r(d)(\log x-\log d)
 -\sum_{d,e\le U,\,de\mid x}\mu_r(d)\Lambda_r(e)\right).
\]
第二项的非零项若 \(e=p^j,\ j\ge2\)，或 \((d,e)>1\)，则有 \(p>Z,\ p^2\mid x\)。这类 \(x\) 不超过 \(N\sum_{p>Z}p^{-2}\ll N/Z\) 个。按 \(L\tau(x)^2\tau(N-x)\) 控制全部权，Cauchy 两次得
\[
 \ll L(N/Z)^{1/2}\left(\sum_{x\in I}\tau(x)^4\tau(N-x)^2\right)^{1/2}
 \ll N Z^{-1/2} L^{1+(255+15)/4}.
\]
这才给任意指定对数幂节省。直接写 \(N^{o(1)}/Z\) 不足以得出此结论。

设 \(\mathcal P_0=\{p\le Z:p\nmid N\}\)。在当前支撑上 \(r(x)\) 只需筛此集。截断 \(f\mid x\) 的平方自由小素因子容斥至 \(\omega(f)\le j=\lceil C_j\log L\rceil\)，误差为至多 \(E(x)=\binom{\omega_0(x)}{j+1}\)，\(\omega_0\) 数 \(\mathcal P_0\) 中的不同素因子。取 \(C_j\) 充分大可使 \(\sum E(x)\le NL^{-2D-600}\)，因其至多 \(N(\sum_{p\le Z}1/p)^{j+1}/(j+1)!\)。用 \(E(x)\le\tau(x)\) 再估
\[
 L\sum E(x)\tau(x)^2\tau(N-x)
 \le L\left(\sum E\right)^{1/2}
       \left(\sum\tau(x)^5\tau(N-x)^2\right)^{1/2}
 \ll NL^{1-D-300+519/2}.
\]
其中 \(519=(1023+15)/2\)。该节省允许 \(c\) 复值。之后 \(d,e,f\) 两两互素、平方自由且与 \(N\) 互素，\(e\) 仅余素数，\(d,e\) 没有 \(\le Z\) 的素因子。对任意固定 \(C_j\)，\(U^2 Z^j=N^{1/5+o(1)}\le N^{1/4}\) 终成立。

## 5　低频、可变截点和完整参数顺序

把 \(\log x\) 放在系数外，三种除数和都以 \(1_{v\mid x}=v^{-1}\sum_{t\mid v}c_t(x)\) 展开。由 \(t\) 的素因子分配至多 \(3^{\omega(t)}\) 种，三轴倒数和每轴 \(\ll L\) 除以所分配的因子，另付 \(\log d,\log e\) 中至多一个，故系数
\[
 |b_t|\ll L^4\,3^{\omega(t)}/t\le L^5\tau(t)^5/t
\]
对充分大 \(N\) 成立。这个幂数 \(C'=5\) 与 \(k,D,C_j\) 均无关。

取目标误差 \(NL^{-D-10}\)，置 \(D_0=\lceil4D+100\rceil,\ R=L^{D_0}\)。调用逐列独审 §2 的整数除数估计，区间从 \(I\) 改为 \(J\) 只缩小线性条件给出的第一枚素数区间和 Gram 交区间。含 \(\log x\) 的一项对 \(J\) 的所有前段使用同一界，分部求和至多多付 \(O(L)\)。为排除多对数起点的隐藏依赖，以下列出具体预算。令 \(A\le\exp(2kL^\beta)=N^{o(1)}\) 为标记倍长尺度，非空段 \(A\ge L^{kB}/2\)。

| 误差来源 | 充分上界 |
|---|---|
| \(t\le R\) 的单位类替换 | \(N L^{8+7D_0-B/2}\) |
| 高分母折回 \(t\le R\) 的非平凡公因子 | \(O_k(N L^{5+6D_0-B})\) |
| 高分母 Gram 对角与非对角的完整均值行和 | \(O_k(NL^{1034-kB}+NL^{10-D_0/2})\) |
| Gram 取整行和 | \(O_k(A N^{1/2+o(1)})\) |

第一行用每个类相对于第一枚尺度的误差 \(\ll L^{2-B/2}\)，类数和 Ramanujan 和各至多 \(t\)，\(\tau(t)^5\le t^5\)，再付 \(\sum1/z\ll L\)。第二行取公因子倒数 \(\le L^{-B}\)。对角的 \(1034=10+2^{10}\) 来自平方自由 \(t\) 的 \(\tau(t)^{10}/t\) 和。非对角仍取 \(R^{-1/2}\) 尾。故在既定 \(D,\beta,k,A_1,B_0,D_0\) 后可取
\[
 B>\max\{B_0,4A_1+10,\ 2(7D_0+D+20),\ 2D+1100\}.
\]
Gram 范数 \(\ll NL^{-2D-26}\)，取平方根、乘向量范数积 \(O(\sqrt N)\) 再合并 \(O(L)\) 段后足够。原来的 \(\lambda_1\ge L^\alpha\) 对上述任何固定 \(B\) 也终成立。

对低频 \(t\le R<Z\)，\(t\mid df\) 或 \(t\mid def\) 时必有 \(t\mid f\)。设 \(g=N/\varphi(N)\)，则 \(V_0=\prod_{p\in\mathcal P_0}(1-1/p)=gV_r\) 精确成立，包括 \(p\mid N,\ p>Z\)。固定 \(E>D+D_0+20\) 后，把第 4 节 \(C_j\) 再取大到足以负担 \(\omega(t)\le D_0\log L/\log2\)，得到
\[
 \sum_{f:\,t\mid f}\mu(f)/f
 =\frac{\mu(t)}t\prod_{\substack{p\in\mathcal P_0\\p\nmid t}}(1-1/p)+O_E(L^{-E})
 =V_0\frac{\mu(t)}{\varphi(t)}+O_E(L^{-E}).
\]
补回 \(e\) 的高幂与 \(e=p\mid d\) 的倒数权误差至多
\[
 \ll L\sum_{Z<p\le U}\log p\left(\frac1{p^2}+\sum_{j\ge2}\frac1{p^j}\right)
 \ll L^2/Z .
\]
故剩余因子为
\[
 S_0\log x-S_1-S_0\sum_{e\le U}\Lambda_r(e)/e+O(L^2/Z)
 =V_r^{-1}+O_E(L^{-E}),
\]
其中第 2 节对 \(S_0,S_1\) 可提前提高精度。此处的 \(\log x\) 在每对 \(a,z\) 上取真实值，不作常数替换。

相乘得 \(g\mu(t)/\varphi(t)\) 加 \(O_E(L^{-E+2})\)。逐列低分母平均再乘 \(\mu(t)c_t(z)/\varphi(t)\)，绝对值至多 1。累计低频误差 \(\ll_k N L^{D_0-E+2}\)。主项
\[
 g\sum_{t\le R,\,(t,N)=1}\frac{\mu^2(t)c_t(z)}{\varphi(t)^2}
\]
补全为 \(\mathfrak S_{Nz}\)，绝对总尾 \(\ll gVN R^{-1/2}\)。因此对任意列权有
\[
 \sum_{(z,N)=1}c(z)\big(T_z(J)-K_z(J)\mathfrak S_{Nz}\big)
 \ll_{D,\alpha,\beta,k}NL^{-D}.
\]
选每列偏差的符号得到 (1)。同一 \(k\) 只承担其选取前已规定的节省。

## 6　投影消费

要得 (7)，上文从一开始取精度 \(D+3\)，再固定 \(k,B\)。对每组 \(G\) 取 \(c_G(z)=f(\pi_G(z))/R(\pi_G(z))\)，分母至少 1。含重数计数与实际标记分解数的差只出现在带内平方处，总损失 \(\ll NL\sum_{p\ge L^B}p^{-2}\ll NL^{1-B}\)。局部因子 \(\mathfrak S_{Nz}/\mathfrak S_{Naz}=1+O_k(L^{-B})\)，归一分解权绝对和逐点 \(\le1\)。再乘组数 \(O_k((\log L)^k)\) 后仍达到 \(NL^{-D}\)。这是双向绝对误差，但限于 \(R>0\)。真素数 \(m\in I\) 所有带计数均零，不能由本式分配其质量。

**有限复算。** 取 \(N=30,66,182,\ Z=3,5,7,11,\ U=4,11,17,49,64\)，遍历 \(1\le n\le512\)。用每个 \(\log p\) 的整数系数精确比较，6,144 次粗数卷积、61,980 个 Vaughan 系数、59,424 个短项系数均相符。长乘积有 849 个非零系数。丢去高幂和公因子后发生改变的 171 个系数全部满足 \(p>Z,\ p^2\mid n\)。另以有理数核对 12 组 \(V_0=gV_r\)、37 个低频容斥系数及 336 个短和乘积系数。有限核算不承担渐近证明。本次未编译 Lean、写入平台或判断优先性。
