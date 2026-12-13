RIGOROUS_PARTIAL_RESULT

# C　固定素数带的真素数列估计独立复核

**PASS。** 在项目采用的 Dirichlet GRH 及下列 KC 双线性输入下，接受[原稿](C-complete-kc-columns.zh.md) (1) 和 (2) 两式，也接受 (4)、(7) 与 (9)。本次分工为非作者复核。冻结原稿 SHA-256 为 `E167E3CD715F0F4F2983833052707D30AC737712D7E12152E355532B310A4759`。结果对充分大的每一个偶数成立，仍须对整组标记求和。指定单列、指定单标记或去标记后的哥德巴赫问题均未由此解决。

## 1　所用输入和量词

令 \(I=[N/4,3N/4]\)，\(L=\log N\)，\(g=N/\varphi(N)\)。取固定 \(0<\alpha<\beta<1/2\)，有 \(L^\alpha\le\lambda_1,\ 7\lambda_i\le\lambda_{i+1},\ \lambda_k\le L^\beta\)。每带 \((e^{\lambda_i},e^{2\lambda_i}]\) 中选一枚不整除 \(N\) 的素数，记所有乘积为 \(\mathcal A\)。因此
\[
 e^{L^\alpha}<a\le e^{2kL^\beta}=N^{o(1)},\qquad
 V=\sum_{a\in\mathcal A}1/a=(\log2)^k+o(1).
\]
只在正整数 \((z,N)=1\) 上求和。\(K_z\) 数 \(x=N-az\in I\) 的标记，\(P_z\) 另要求 \(x\) 素，\(M_z=K_z\mathfrak S_{Nz}\)，\(\mathcal M(c)=\sum_z c(z)M_z\)。记 \(\mathcal B_F(c)\) 为同一口径的 \(\sum_{a,z}c(z)F(x)\)。若 \(z\) 有多个合法标记，逐个计数。

本次回读的快照及直接输入如下。沿用[标记独审 §1–5](C-complete-kc-marked-independent.zh.md)已核的扭和、固定盒分布和双原子计数，未重编 Lean。

| 直接来源 | SHA-256 |
|---|---|
| KC 声明第 8–42 行 | `42C79BD2231E06E238F60CBD5585ED8CE0A8AB814CC6C910BBCBC1DDF5B97074` |
| 组装第 326 行起 | `9EA32B09FC9E9918584DD2F7DB2CFD59C31F83E69A7553D1B242F9C9F1BC29E3` |
| twistedPrefix | `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4` |
| prime_twist_interval | `AEE1FFDE9488CC4A790A4AE32D31F61FE500265EF4752C9EE8896A2FA5A8D4D7` |
| [标记稿 §4](C-complete-kc-marked.zh.md) | `168BECB116371D9925E8CE83AF8A60912F1D2F3B58A8A4D034309F557EFE7B20` |
| 标记独审 | `48F4E7B1CB4748369C797249A9BDEAC62EB73B3874847977453F2133B0DCABDC` |
| 矩形稿 | `E6364164D93F65F78F96149996570E41C04C32396BDFC6DAFA8602BD66436362` |
| 半径稿 | `E81382B8F35BD42F1D21B7753CDE6538A8EEDCDBA88968F86EE91FF4E76AC373` |
| 本次分工 | `7ABA43E20A076906C50CD3A3F80F932CCEBBF2B1A986402FB19D37C755990BF9` |

KC 取 \(\theta_2=\beta,\ \zeta=(1+\beta)/2,\ \iota=(1/2-\beta)/2,\ \varrho=1/2,\ C=1,\ A=30\)。先取 \(A_0,A_1,k_0\)，固定 \(k\ge k_0\) 后取 \(B_0\)，最后才按实际盒取 \(\delta,\eta\)。所需 \(\lambda_1\ge B_0\log L\) 终成立。组装用外层 hZF 的一步只为各带倒数和 \(\ge1/2\)，由 Mertens 及删点 \(O(Le^{-\lambda_1})\) 补足，使用 Prop33 和 Prop34 即可。HypP 在模 \(N\kappa,\ 1\le\kappa\le L^{A_0}\) 的所有非主特征上成立，因 \(|t|\le L^{A_1}\) 时第一带各子段的扭和除以对应尺度 \(P_0\) 至多 \(O(L^{A_1+2}e^{-\lambda_1/2})\)。CondM 另含小模主特征。未将这两项假设、外层 hZF 或 KC 结论与 GRH 宣称等价。

## 2　独立检验 (4) 的两种分母

写 \(F=\sum_{r\le T} b_rc_r\)，\(c_r\) 为 Ramanujan 和。假定 \(T\le N^{1/2-\eta'}\)，\(\eta'>0\) 固定，\(r\) 平方自由且 \((r,N)=1\)，\(|b_r|\le L^C\tau(r)^C/r\)，缺项按零计。这里用任意复列权 \(|c|\le1\)。

先令 \(R=L^D\)。固定 \(z\) 与去掉第一枚标记的乘积 \(a'\)，置 \(Q=N/(za')\)。第一枚所在区间为原带与 \([Q/4,3Q/4]\) 之交，非空即 \(Q>e^{\lambda_1}\)。对 \(r\le R\)，第一枚及 \(a'\) 均与 \(r\) 互素。由 twistedPrefix、特征正交、去素数幂及分部求和，每个单位类与总数除以 \(\varphi(r)\) 之差为 \(O(\sqrt Q L^2+L)\)，包括删去整除 \(N\) 的素数。故为任意 \(B'\) 的 \(O(Q L^{-B'})\)。单位类均值由加法展开给出
\[
 \frac1{\varphi(r)}\sum_{w\bmod r}^{*} c_r(N-wz)
 =\frac{c_r(N)c_r(z)}{\varphi(r)}
 =\frac{\mu(r)c_r(z)}{\varphi(r)} .
\]
付出每个 \(r\) 的类数和 \(|c_r|\le r\)，再用 \(\sum1/a'=O_k(1)\) 和 \(\sum_{z\le N}1/z\ll L\)。固定 \(D\) 后 \(B'\) 可任意提高。

对 \(r>R\)，固定行 \(a\)，令 \(e=(r,a),\ t=r/e\)。因 \(r\) 平方自由且 \((a,N)=1\)，有 \(c_r(N-az)=\mu(e)c_t(N-az)\)。在 \((t,aN)=1\) 时系数为
\[
 B_{a,t}=\sum_{\substack{e\mid a\\R<et\le T}}\mu(e)b_{et}.
\]
其绝对值 \(\ll_k L^C\tau(t)^C/t\)，因为 \(a\) 只有 \(2^k\) 个除数。若 \(t\le R\)，还可乘 \(e^{-L^\alpha}\)。用 \(|c_t|\le t\) 及 \(\sum_zK_z\le NV\) 即吸收这部分。

将其余项在 \(A\le a<2A\) 上写成矩阵 \(U_{a,z}=1_I(N-az)\sum_{t>R}B_{a,t}c_t(N-az)\)，把 \((z,N)=1\) 放在列向量。两行 \(a,b\) 上，频率 \(j/t\) 与 \(j'/u\) 均既约。完整周期保留条件为 \(ja/t\equiv j'b/u\bmod1\)。因 \((t,a)=(u,b)=1\)，得 \(t=u,\ j'\equiv ja\bar b\bmod t\)，常相位求和为 \(c_t(N(b-a))\)。这里要求相等的是折叠后的分母，允许原先两分母不同。

交区间长 \(O(N/A)\)。展开 \(c_t(v)=\sum_{d\mid(t,v)}d\mu(t/d)\) 后每对同余式或无解、或只剩一个类，因此每个 Gram 元的取整误差
\[
 \ll\left(\sum_{t\le T} L^C\tau(t)^C \sum_{d\mid t}d/t\right)^2
 \le T^2 N^{o(1)} .
\]
对角均值由 \(\sum_{t\le T,\ {\rm sf}}\tau(t)^{2C}/t\ll L^{O_C(1)}\) 控制。非对角按 \(b\) 先求绝对和，放宽为全部整数行。由 \((t,N)=1\) 得 \(\sum_{0<|j|\le A}|c_t(Nj)|\le2A\tau(t)\)。取最大绝对行和，得
\[
 \|UU^*\|_{\rm op}\ll (N/A)L^{O_C(1)}+NL^{2C}R^{-1/2}+AT^2 N^{o(1)} .
\]
尾和用 \(\sum_{t\ge1}\tau(t)^{2C+1}/t^{3/2}<\infty\)。非空段 \(A>e^{L^\alpha}/2,\ A=N^{o(1)}\)，故 \(D>4B+4C+14\) 已足使此界 \(\ll NL^{-2B-6}\)。两向量范数积 \(\ll\sqrt{A}\sqrt{N/A}\)，再合并 \(O(L)\) 段，得到 (4) 的 \(O(NL^{-B})\)。此高分母部分未调用素数分布或 KC。

逐素数相乘，若 \(p\nmid N\) 则局部因子为 \(1+c_p(z)/(p-1)^2\)，若 \(p\mid N\) 则由 \(g\) 给出 \(p/(p-1)\)。这证明
\[
 g\sum_{(r,N)=1}\mu^2(r)c_r(z)/\varphi(r)^2=\mathfrak S_{Nz}.
\]
截断余项取绝对值后总和为 \(O(gNV R^{-1/2})\)，因 \(\sum_{z\le N/a}|c_r(z)|\le(N/a)\tau(r)\)。对低分母在每行按 \(d\mid N\) 反演，\((d,r)=1\)，\(r>1\) 均值零，端点总损失 \(\ll\#\mathcal A\cdot\tau(N)L^{O_D(1)}=N^{o(1)}\)。\(r=1\) 的密度 \(1/g\) 抵消 \(g\)，故 \(\mathcal M(1)=V|I|+o(N)\)。

## 3　(7) 的格子、真实列权和精度

写 \(J=(j_0,j_1]\Subset(0,1/2)\)，取分离内盒或素数原子 \(E'\)，要求 \((1-j_1)\inf_{E'}u_1>j_1\)。真实分解 \(x=mn\) 中，\(n\) 是唯一最小素因子，\(\log n/L\in J\)。令 \(Z=e^{L^\zeta},\ \mathcal V=\prod_{p\le Z}(1-1/p)\)。每个保留的子矩形在各自轴上截取
\[
 \alpha_m=1_{(m,N)=1}\left(1_{m\in E'}-
 \nu(E')\frac{1_{P^-(m)>Z}}{\mathcal V\log m}\right),\quad
 \beta_n=1_{n\ {\rm prime},\, n\nmid N,\,\log n/L\in J}.
\]
末列用 \(c(z)1_{(z,N)=1}\)。在真实求和口径中 \(mn\) 与 \(N\) 互素。第一轴的两项支撑均满足粗度，第二项 \(O(L^{\zeta-1})\)。CondM 检查在任意截后子段仍有效。具体地，模 \(q\le L^{A_0}\) 的主特征在第一项给 \(\nu(E')\int dt/\log t\)，粗数项由相邻奇偶阶 \(O_B(\log L)\) 截断后给同一积分。非主特征分别用一个素因子上的特征和及 \(d\mid m\) 上的周期消去。真乘积固定盒的网格、截断尾和去掉 \(p\mid N\) 的误差均可按任意 \(O_B(M L^{-B})\) 取，详见标记独审 §2–3。乘 \(m^{it}\) 损失 \(O(1+|t|)\)，取 \(B>2A_1+2\) 即可。此处若只对齐到 \(1/\log M\)，一般不能得到所需精度。

取整数倍长段 \((M_i,2M_i]\)。满足 \(mn\in I\) 的段对有 \(N/16\le M_1M_2\le3N/4\)，且 \(M_i\ge N^\delta\) 可取 \(\delta<j_0/2\)。段对数 \(O(L)\)。每轴二分，取整后第 \(j\) 层宽 \(\le M_i2^{-j}+1\)。两条单调曲线每层至多碰到 \(O(2^j)\) 个格子，含穿顶点情形。只分边界格，内部格一次保留。停在 \(2^j\asymp L^{12}\)，合计 \(O(L^{13})\) 内格。内格满足整格 \(mn\le3N/4\)，可取 \(\eta=1/32\)。KC 每格 \(O(NL^{-30})\)，乘回 \(V\) 后总误差 \(O(NL^{-17})\)。

弃格的乘积偏移 \(O(NL^{-12}+N^{1-\delta})\)。每个 \(x\) 可选的不同 \(n\) 至多 \(1/j_0\)，两种 \(m\) 权均有界。逐 \(a\) 计 \(z\)，两端总误差
\[
 \ll_J\sum_a(NL^{-12}/a+1)\ll NL^{-12}.
\]
这一步允许 \(N-x\) 有多个标记分解，不用逐点界 \(\mathcal G_c\ll1\)。

替换后先用非负性将 \(1/\log m\) 换为 \(1/(L-\log n)\)，保持相对 \(1+O(1/L)\)。然后用奇阶 \(s\) 的 Bonferroni 下界筛去 \(p\le Z,\ p\nmid N\)。模数 \(nd\) 中 \(n\) 是唯一大于 \(Z\) 的素因子，\(nd\le N^{j_1+o(1)}\)，故固定 \(r\) 对应的倒数和至多 \(\sum_{u\le N,\ r\mid u}1/u\ll L/r\)。用 \(1_{u\mid x}=u^{-1}\sum_{r\mid u}c_r(x)\) 后满足 (3)，可先取 \(B\ge12\) 和足够大 \(D\)，再取 \(s\sim C_D\log L\) 的奇数。

对 \(r\le R\) 必有 \(r\mid d\)。抽出 \(\mu(r)/r\) 后，余下阶数至 \(s-\omega(r)\)。因 \(\omega(r)\le D\log L/\log2\)，以 \(\sum_{j>s-\omega(r)}(C\log L)^j/j!\) 控制尾，选 \(C_D\) 大使误差 \(\ll L^{-2D-32}\)。完整乘积为 \(\mathcal V gr/\varphi(r)\cdot(1+O(L/Z))\)。所以低分母系数为
\[
 b_r=\frac{g\mu(r)}{L\varphi(r)}\nu(E')
 \sum_{\substack{n\in N^J\ {\rm prime}\\ n\nmid N}}
 \frac1{n(1-\log n/L)} + O(L^{-2D-30}).
\]
上式的素数和趋于 \(\int_J dt/(t(1-t))\)。该极限的误差乘整个非负 \(\mathcal M(c)/L\)，其余截断和网格误差均为 \(O(NL^{-10})\) 以内，得到 (7)。这里没有用总列的 \(o(N/L)\) 代替稀疏列所需的误差。

## 4　重算 (9) 的共因数和 (8) 的余项

令 \(Y=N^\rho,\ 0<\rho<1/4\)，\(H_C(t)=\sum_{d\le t,\,(d,C)=1}\mu^2(d)/\varphi(d)\)，\(H=H_N(Y)\)。展开 \(W=H^{-2}(\sum_{d\le Y,\,(d,N)=1}\mu(d)c_d/\varphi(d))^2\)。两分母写成 \(idf,jdf\)，四因子两两互素。共同素数中，用 \(c_p^2=(p-1)+(p-2)c_p\) 保留频率的归入 \(d\)，退到常数的归入 \(f\)。保留频率 \(r=ijd\)，而 \((f,rN)=1,\ f\le Y/\max(id,jd)\)。每个 \(f\) 出现的权为 \(\mu^2(f)/\varphi(f)\)，故
\[
 H^2 b_r=\sum_{ijd=r}\frac{\mu(i)\mu(j)\prod_{p\mid d}(p-2)}
 {\varphi(i)\varphi(j)\varphi(d)^2}
 H_{rN}(Y/\max(id,jd)).
\]
左右分母有序，三个分配已计入重数。故 \(|b_r|\le3^{\omega(r)}/(H\varphi(r))\)，\(T=Y^2\) 在 (4) 范围内。

重算[矩形稿 (5)](C-complete-kc-rank.zh.md)的卷积。剥去 \(1/n\)，余因子的素数幂系数在 \(p\mid C\) 时仅 \(-1/p\)，在 \(p\nmid C\) 时依次为 \(1/(p(p-1)),-1/(p(p-1))\)，其余为零。系数总和为 \(\varphi(C)/C\)，绝对对数矩 \(\ll\prod_{p\mid C}(1+1/p)(1+\sum_{p\mid C}\log p/p)\ll(\log L)^2\)，按 \(p\le L,\ p>L\) 分开即可。卷积调和和得
\[
 H_C(t)=\varphi(C)\log t/C+O((\log L)^2)
 \quad(t\ge1,\ \log C=O(L)).
\]
当 \(r\le R\)，\(H_{rN}(Y/\max(id,jd))=(\varphi(r)/r)H+O_D((\log L)^2)\)。每个 \(p\mid r\) 的系数和为 \(-2/(p-1)+(p-2)/(p-1)^2=-p/(p-1)^2\)，故主系数正是 \(\mu(r)/(H\varphi(r))\)。在 (4) 中余项逐列至多
\[
 \ll_D K_z(\log L)^2 H^{-2}\prod_{p\le R}(1+3/(p-1))
 \ll_D K_z(\log L)^7/L^2=o(M_z/L).
\]
用了 \(H=\rho L/g+O((\log L)^2)\)，\(g\ll\log L\) 和 \(\mathfrak S_{Nz}\gg1\)。空列两边为零。主系数给 \(\mathcal M(c)/(gH)\)，全列截尾按第 2 节处理，即得 (8)。

## 5　从平方权扣除合数

在 \((x,N)=1\) 上，未归一化的线性和按 \(c_r(x)\) 的除数展开，恰为
\(\sum_{d\mid x,\,d\le Y}\mu(d)dH_{dN}(Y/d)/\varphi(d)\)。
对平方自由、最小素因子 \(>N^\xi\) 的 \(x\)，仅有 \(O_\xi(1)\) 项。代入上一节 \(t\ge1\) 的一致式，除以 \(H\) 后各项为 \(\mu(d)(1-\log d/(\rho L))_+ +O_{\rho,\xi}((\log L)^3/L)\)，包含 \(d=Y\) 的端点。以 \(\log x\) 代 \(L\) 另损 \(O_{\rho,\xi}(1/L)\)。得到 \(W(x)=F_f^2(\mathbf u(x))+o_{\rho,\xi}(1)\)，其中 \(f(t)=(1-t/\rho)_+\)，素数上 \(W=1\) 精确成立。

[半径稿 (1)](C-complete-half.zh.md) 的平方等距在这里可直接延拓。对指数 \(e^{-zt},e^{-wt}\)，将总和由 1 放宽为 \(x>0\)，有序积分的 Laplace 变换为
\(\exp\int_0^\infty e^{-st}(1-e^{-zt})(1-e^{-wt})\,dt/t-1=zw/(s(s+z+w))\)，
对应 \(\int_0^x zw e^{-(z+w)t}dt\)。按有限阶逐点识别连续代表，再用 \(e^{-t}\) 的多项式在 \(C^1\) 中逼近，最后在 \(L^2\) 逼近折线导数并积分回去，得 \(\int F_f^2d\nu=1/\rho\)。素数原子质量为 1，其余非负积分 \(1/\rho-1\) 可由有限阶、坐标分离、有正最小坐标的互不相交紧盒下和逼近。最小坐标 \(t\) 拆出后密度为 \(dt\,d\nu(\mathbf u')/[t(1-t)]\)，无额外阶乘。实际用 \(\log n/L\) 带来的 \(O(1/L)\) 偏移由固定分离间隙和下和余量吸收。

先按 \(\epsilon\) 固定这些盒及常数 \(l_E\ge0\)，使 \(\sum_E l_Ev_E>1/\rho-1-\epsilon/2\)。由 \(1_{\mathbb P}+\sum_E l_E1_E\le W\)，(7) 与 (8) 给 (1)，其中相对 \(o(1)\) 收入 \(\epsilon/2\)，有限个绝对误差共 \(O_\epsilon(NL^{-10})\)，足够达到要求。没有使用小于任意正粗度的合数盒的均匀渐近。

## 6　两次总量校准

对全部单位列，固定 \(a\)，真素数 \(x\equiv N\bmod a\) 在 \(I\) 上由 twistedPrefix 给 \(\int_I dt/\log t\,/\,\varphi(a)+O(\sqrt N L^2)\)。删 \(x\mid N\) 每行至多 \(O(L)\) 个。因 \(\#\mathcal A=N^{o(1)}\)，\(a/\varphi(a)=1+o(1)\) 一致，
\[
 \sum_zP_z\sim\mathcal M(1)/L\sim V|I|/L.
\]
若只取素数列 \(\mathcal P\)，则 \(z\asymp N/a=N^{1-o(1)}\)，逐 \(a\) 的素数定理给 \(\sum_{\mathcal P}K_z\sim V|I|/L\)。又 \(\mathfrak S_{Nz}/\mathfrak S_N=(z-1)/(z-2)=1+o(1)\)。真值校准要用标记稿 §4 **解除分带前**的双素数原子结果。该处先对整组求和再除以 \(V\)，此处乘回，得到
\[
 \sum_{\mathcal P}P_z\sim\sum_{\mathcal P}M_z/L
 \sim V|I|\mathfrak S_N/L^2 .
\]
这个输入与本稿独立，前稿通过 \(z\) 的分布、在 \(x\) 上放平方权并扣去粗合数得到。未使用解除分带后的组合数，亦未从大母集的绝对误差推小母集的渐近。

对任一母集 \(S\)，置 \(\Delta_z=P_z-M_z/L,\ B_S=\sum_S M_z/L\)，在 (1) 中取 \(c=1_{S\cap\{\Delta_z>0\}}\)。则
\[
 \sum_S|\Delta_z|=2\sum_S(\Delta_z)_+-\sum_S\Delta_z
 \le2\epsilon B_S+O_\epsilon(NL^{-8})+o(B_S).
\]
两次 \(B_S\gg_k N/L^2\)，先 \(N\to\infty\) 再令 \(\epsilon\downarrow0\)。素数列中换回 \(K_z\mathfrak S_N/L\) 只损 \(o(B_S)\)。这证明 (2)，也允许事后选取有界复权。超过绝对误差尺度的相对结论仍须另核所在母集的质量。不能取 \(k=0\) 或抽出指定斜率。

**有限复算。** 用 Python 整数和有理数，取 \(N=14,30,42,94\)，行从 \(7,11,13,35,55,77\) 中取与 \(N\) 互素者。对平方自由且与 \(N\) 互素的 \(r,s\le22\)，直接遍历 \([r,s]\) 的完整周期，5,076 组均与折叠式相符，其中 368 组 \(r\ne s\) 仍给非零值。再取 \(Y=9,17,27,42\)，独立按两个分母的公因数展开，和 (9) 比较了 3,646 个系数，\(1\le x\le67\) 上共 1,072 次平方值比较，均相符。复算检查代数与重数，不承担渐近证明。未作 Lean 验收、公开提交或优先权判断。
