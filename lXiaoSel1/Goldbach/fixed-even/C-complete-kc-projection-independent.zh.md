RIGOROUS_PARTIAL_RESULT

# C　投影、因子极限与公开命题接口独立复核

**PASS。** 依项目采用的 Dirichlet GRH 及逐列稿的 KC 双线性输入，接受投影稿 (1)–(7)、Dickman 比例和消费稿对全段 Liouville、Möbius 消去的归约。下文独立核算局部权、重复分解、边界质量及奇数 \(N\)。消费稿中“固定正下界比较”应理解为在所选列上 \(M_z\ge cK_z\)，其中 \(c>0\) 绝对，允许 \(K_z=0\)。两稿没有推出逐点真素数配对。第 6 节给出无标记层对总变差的定量下界。

| 冻结来源 | SHA-256 |
|---|---|
| [投影稿](C-complete-kc-projection.zh.md) | `AA6E92C5B364817546DA0A53C91B7DF23FE462DFB02E5EBE7D42B73B3D2BB4EA` |
| [消费稿](C-complete-kc-consumer.zh.md) | `73C8C9ACC0ECDB3563E3D457BF24E8A6E7DCEC16B5EC19D235D2E9FB89BD253D` |
| 复核分工 | `7CC629F9BCD431B3B7C733F7E0344399108A2E60BC9D33FC2EEA549525687977` |
| [逐列独审](C-complete-kc-columns-independent.zh.md) | `C54DF926BF80A78C7A3DE2B5D378AC4BC355DC602DF93A376922398836B58327` |
| [素模独审](C-complete-kc-prime-moduli-independent.zh.md) | `7FC8B511C3E2CB5EACFFF73F9F57E75A43CD13D4D993A6761C9415553F4AA39B` |
| Liouville 声明第 66 行 | `46EDDE145BFE48E8FDB6AB359AFF37A0F5445703B7E410BD048DABB865B75747` |
| Möbius 声明第 1597 行 | `2C29A0C542A9E2AE46582A9AF4C37C047919E7FC8A21ECB5FFA3A8876CF3B77C` |
| Li 的平移素数声明第 139 行 | `72DABCA13A262B39B79DB98BD1F12BA0A391FDEB968391D322784E0583C6CF81` |

## 1　列权与重复分解

先设 \(N\) 为充分大偶数，\(I=[N/4,3N/4]\cap\mathbb Z,\ H=\#I,\ L=\log N\)。写 \(P(m)=L1_{\mathbb P}(N-m)1_{(m,N)=1}\)，\(Q(m)=1_{(m,N)=1}\mathfrak S_{Nm}\)，有限集上的质量用 \(P(E),Q(E)\) 表示。选 \(0<\alpha<\beta<1/2\)，在 \([L^\alpha,L^\beta]\) 内取 \(\log p\) 的连续完整二倍带，排除 \(p\mid N\)。记其并为 \(\mathcal B\)。用 \(n_i(m)\) 计带内含重数个数，\(\omega_i(m)\) 计不同素数个数。投影 \(\pi\) 保存全部 \(n_i\) 和带外整数。先固定 KC 节省指数 30，再取 \(k\ge k_0\) 固定，\(G\) 遍历间隔至少 3 的 \(k\) 个带下标。

令 \(R=\sum_G\prod_{i\in G}n_i,\ D=\sum_G\prod_{i\in G}\omega_i\)。\(m=bz\) 中 \(b\) 是某组每带一枚素数的乘积，故实际分解数为 \(D\)。对每个 \(G\)，\(\pi(bz)\) 由 \(G,z\) 唯一确定，记 \(\pi_G(z)\)。取 \(0\le f\le1\)，在求和范围外可补零。因 \(R(\pi_G(z))\ge1\)，\(f(\pi_G(z))/R(\pi_G(z))\) 是合法末列权，与具体 \(b\) 无关。逐列上界乘 \(L\) 后求和，左侧为
\[
 \sum_{R>0} f(\pi(m))P(m)D(m)/R(\pi(m)).
\]
右侧局部权由 \(\mathfrak S_{Nz}\le\mathfrak S_{Nbz}\) 向上换成模型权。此时 \(D/R\le1\)。除带内平方外 \(D=R\)，例外整数至多 \(N\sum_{p>e^{L^\alpha}}p^{-2}\ll Ne^{-L^\alpha}\)，每项 \(P\le L,\ Q\ll\log L\)。故可补回左侧缺量。组数 \(O_k((\log L)^k)\)，绝对误差 \(O_\epsilon(NL^{-7}(\log L)^k)\ll_\epsilon NL^{-6}\)，恰得 (1)。这个估计只作用于 \(\mathcal R=\{R>0\}\)。

## 2　从整除模型到总变差

写 \(\rho=\varphi(N)/N\)。设 \(d\le N^{1-\xi},\ (d,N)=1\)，\(\xi>0\) 固定。置 \(U_d=N/d,\ m=du\)。模型按 \(r\mid u,\ (r,Nd)=1\) 的平方自由 \(r\) 展开，乘数为 \(g(r)=\prod_{p\mid r}1/(p-2)\)。对 \(r\le\sqrt{U_d}\) 在 \(u\) 上反演，主项 \(\rho H/(dr)\)，端点误差 \(O(\tau(N))\)。\(\sum_{r\le X}g(r)\) 仅增长固定对数幂，且 \(\sum g(r)/\sqrt r<\infty\)，故大 \(r\) 的实际和及主项尾 \(\ll U_d^{3/4}\)。合计
\[
 \sum_{m\in I,\ d\mid m}Q(m)
 =\frac Hd\,\rho\mathfrak S_{Nd}
 \prod_{p\nmid Nd}\left(1+\frac1{p(p-2)}\right)
 +O((N^{o(1)}+U_d^{3/4})\log L).
\]
对 \(p\nmid Nd\) 因子抵消，\(p\mid N\) 由 \(\rho\) 抵消，\(p\mid d\) 留 \(p/(p-1)\)。得到 \(H/\varphi(d)\)，相对误差为任意 \(O_{\xi,B}(L^{-B})\)，包含素数幂模数。这也处理 \(H\) 取整数点数与实长度的差。

真素数侧用真实 \(\log(N-m)\) 权，对 \(\mathcal C\subseteq\mathcal B\) 的避开事件作相邻奇偶阶 Bonferroni。阶数 \(s\sim C_B\log L\)，所涉模数及个数均 \(\le\exp(O_B(L^\beta\log L))=N^{o(1)}\)。每模是一个单位余类，由项目全特征前缀估计给 \(H/\varphi(d)+O(\sqrt N L^2)\)，含去除素数幂、端点及 \(N-m\mid N\) 的损失。模型用上段的幂次误差，均可直接累加。因 \(\sum_{p\in\mathcal C}1/(p-1)=O(\log L)\)，指数级数尾给任意对数幂小量。两边主项均为 \(H P_0(\mathcal C)\)，其中 \(P_0(\mathcal C)=\prod_{p\in\mathcal C}(1-1/(p-1))\)。换回 \(L\) 权，只对实际非负事件损失相对 \(O(1/L)\)，无需逐个带符号容斥项换权。

满带数 \(M=\lfloor(\beta-\alpha)\log L/\log2\rfloor\)，所以 \(P_0(\mathcal B)\asymp 2^{-M}\asymp L^{\alpha-\beta}\)。去掉 \(p\mid N\) 改变相对量 \(O(Le^{-L^\alpha})\)，删固定个整带仅改变常数。若 \(R=0\)，贪心选最小非空带并覆盖该带和之后两带，至多用 \(k-1\) 次。覆盖形式 \(O_k((\log L)^{k-1})\) 种。由避开事件估计得
\[
 P(I\setminus\mathcal R)+Q(I\setminus\mathcal R)
 \ll_k H L^{\alpha-\beta}(\log L)^{k-1}=o(H).
\]
空集合给 \(P(I),Q(I)\sim H\)。投影后在 \(\mathcal R\) 内用正偏差点的指标调用 (1)，正偏差和 \(\le\epsilon Q(I)+o_\epsilon(H)\)。补上其余点，用两总质量之差校准，先 \(N\to\infty\) 再 \(\epsilon\downarrow0\)，投影两测度的绝对差和 \(o(H)\)。这正是 (2) 的复权上确界。带内平方总成本仍可忽略，因而可附加 \(\mu\) 和平方自由指标。

## 3　符号与固定小素数的联合分布

对每个固定素数 \(p\nmid N\)，(4) 给 \(v_p\ge j\) 的模型比例 \(1/\varphi(p^j)+o(1)\)，\(j\ge1\) 固定。因此精确重数的主概率是
\[
 w_{p,N}(0)=\frac{p-2}{p-1},\qquad w_{p,N}(j)=p^{-j}\quad(j\ge1).
\]
若 \(p\mid N\) 则全部质量在 0。多个固定素数的精确重数事件 \(E\) 用各自的相邻整除差展开，主概率为这些因子的乘积 \(w_N(E)\)。固定小素数终在带外，可经 (2) 转回真素数。若 \(p\mid N\) 的状态改变，主概率也随 \(N\) 改变。

独立重算 (7)。对平方自由 \(d\)，写 \(m=du\)，提取 \(\chi(d)\mathfrak S_{Nd}\)，余项为 \((\chi*g)(u)\)，由下表逐素数卷积得到。\(j\ge1\)，\(g(1)=1\)。

| 条件 | \(\chi=\lambda\) 时 \(g(p^j)\) | \(\chi=\mu\) 时 \(g(p^j)\) |
|---|---|---|
| \(p\mid N\) | \(1_{j=1}\) | \(1\) |
| \(p\mid d\) | \(0\) | \(1\) |
| \(p\nmid Nd\) | \(-1_{j=1}/(p-2)\) | \(-1/(p-2)\) |

当 \(\chi=\mu\) 时必须阻止 \(u\) 再含 \(p\mid d\)，因此第二行的两列不同。非平方自由 \(d\) 对 \(\mu\) 恒零，对 \(\lambda\) 同一公式有效。由 Euler 乘积，\(\sum|g(a)|/a\ll\log L\)，\(\sum |g(a)|/\sqrt a\le\exp(O(\sqrt L))\)。第二式中 \(p\nmid Nd\) 的因子为 \(1+O(p^{-3/2})\)，其余至多 \(O(L)\) 个不同素数，\(\sum_{p\mid Nd}p^{-1/2}\ll\sqrt L\)。\(a>\sqrt{U_d}\) 的卷积尾因而 \(\ll U_d^{3/4}\exp(O(\sqrt L))\)，\(a\le\sqrt{U_d}\) 则只需 \(\sum_{n\le X}\chi(n)\ll_B X/\log^B X\) 在 \(X\gg\sqrt{U_d}\) 的版本。提高 \(B\) 吸收 \(\log L\) 损失即给 (7)。

为独立验证零相位估计，这里直接从项目 GRH 所含的黎曼假设推导，无需使用外部指数和引文。先有 \(1/\zeta(\sigma+it)\ll(1+|t|)^C\) 在 \(3/4\le\sigma\le2\) 一致。确实 \(\sigma=1\) 上非零性可由 \(3+4\cos y+\cos(2y)\ge0\) 得 \(\zeta(\sigma)^3|\zeta(\sigma+it)|^4|\zeta(\sigma+2it)|\ge1\) 对 \(\sigma>1\) 成立，再令 \(\sigma\downarrow1\) 排除 \(t\ne0\) 的零点。\(s=1\) 处倒数可去。对 \(|t|\ge3\)，以 \(2+it\) 为心、半径 \(11/8\) 的圆盘可取解析 \(\log\zeta\)，中心由绝对收敛的 Euler 级数有界，实部由 \(\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-s-1}dx\) 至多 \(O(\log(2+|t|))\)。Borel–Carathéodory 在半径 \(5/4\) 的内盘给上述多项式界。

取整数 \(j>C+2\)。对
\[
 F_j(X)=\sum_{n\le X}\mu(n)(X-n)^j/j!
 =\frac1{2\pi i}\int_{(2)}
 \frac{X^{s+j}\,ds}{s(s+1)\cdots(s+j)\zeta(s)}
\]
移线至 \(3/4\)，得 \(F_j(X)\ll X^{j+3/4}\)。取 \(T=X/\log^{B+1}X\)，作步长 \(T\) 的 \(j\) 阶前差分再除以 \(T^j\)。\(n\le X\) 的权恰为 1，过渡区 \(X<n\le X+jT\) 权为 \(O_j(1)\)。故 \(\sum_{n\le X}\mu(n)\ll X^{3/4}\log^{j(B+1)}X+O_j(T+1)\ll_B X/\log^B X\)。最后用 \(\lambda(n)=\sum_{a^2\mid n}\mu(n/a^2)\)，在 \(a=X^{1/4}\) 分开，大 \(a\) 成本 \(O(X^{3/4})\)，小 \(a\) 沿用刚证的估计。

## 4　从阶乘测度到完整向量

设 \(t_q=\log q/L\)。模型归一化先除以 \(H\)，对 \(r\) 个互异有序素因子以 \(\prod t_{q_i}\) 加权，记测度为 \(\nu_{N,r}\)。在 \(t_i>0,\ \sum t_i<1\) 的任意紧内域，\(q_i\ge N^c,\ d=\prod_i q_i\le N^{1-c}\)。第 2 节给出乘积主测度，每轴为 \(\sum_q\frac{\log q}{L(q-1)}\delta_{t_q}\)。Mertens 的对数加权和给各轴 Lebesgue 极限。删 \(q\mid N\) 仅损 \(O(LN^{-c})\)，删除重复坐标的费用由单点最大质量乘有界总质量控制。故内域极限为 \(dt_1\cdots dt_r\)。同一推导先插入第 3 节的 \(1_E\)，只多因子 \(w_N(E)\)，因为小模数与这批大素因子互素。再插入 \(\lambda\) 或 \(\mu\) 后，由 (7) 的 \(H/d\) 尺度和每轴 \(\sum t_q/q\ll1\)，内域极限为零。

对无符号、无附加事件的测度，\(r=0\) 质量趋 1。每组有序选择后可用的新素因子质量不超过 \(1-\sum t_i\)。若 \(r\) 阶已在闭单纯形上弱收敛，则
\[
 \limsup_N\|\nu_{N,r+1}\|\le
 \int_{\sum t_i\le1}(1-\sum t_i)\,d\mathbf t=1/(r+1)!.
\]
右边已被下一阶紧内域穷尽，正性给出无边界质量。对所有附加权由绝对值支配即可，允许 \(w_N(E)\) 随 \(N\) 变化。

把不同素因子赋质量 \(t_q\)，另设终止质量 \(1-\sum_{q\mid m}t_q\)。按剩余质量比例无放回抽取，\(r\) 次都成功的测度为
\[
 \frac{H}{Q(I)}\prod_{i=1}^r(1-t_1-\cdots-t_{i-1})^{-1}\,d\nu_{N,r}.
\]
只在紧内域先取极限。令 \(t_i=u_i(1-\sum_{j<i}t_j)\)，三角 Jacobian 恰消去密度中的所有分母，得到独立均匀变量，总质量为 1。由于原来的成功率至多为 1，终止概率及奇异边界都趋零。不能仅凭上一段的弱收敛就对无界分母直接取极限。

将成功抽出的 \(r\) 个质量递减重排并补零，逐坐标不超过真实含重数、以 \(\log m\) 归一的递减向量。因此其 \(\ell^1\) 距离**恰为** \(1-\sum_{i=1}^r t_i\)。失败时近似向量取零。总期望距离趋于 \(2^{-r}\)，极限均匀折棍模型的未取质量期望同样为 \(2^{-r}\)。用有界 Lipschitz 测试先固定 \(r\) 后令 \(r\to\infty\)，得到模型的完整向量 \(\ell^1\) 弱收敛至 \({\rm PD}(1)\)。各带符号测度受正测度支配，同样结论对连续有界测试由紧性延拓。

转回真素数时，先只取前 \(r\) 个最大坐标。删掉带内因子并以 \(L\) 归一后，每个坐标变化至多 \(L^{\beta-1}+O(1/L)\)。保留的向量、\(1_E\) 和 \(\lambda\) 都由投影确定，\(\mu\) 除带内平方外也确定。用 (2) 得真素数侧有限维结论，删去 \(N-m\mid N\) 的条件仅改动 \(O(L)\) 个素数。完整向量再用 \(1-\sum_{i\le r}v_i\) 的期望趋于极限的相应尾量，最后令 \(r\to\infty\)。这一步没有假设许多小坐标的逐个误差可以直接相加。

综上，对均匀抽样的真素数 \(x\in I,\ m=N-x\)，任意固定的上述小素数事件及有界连续测试 \(\Phi\)，有
\[
 \mathbb E[1_E\Phi(\mathbf v(m))]
   =w_N(E)\mathbb E_{{\rm PD}(1)}\Phi+o(1),\qquad
 \mathbb E[1_E\chi(m)\Phi(\mathbf v(m))]=o(1)
 \quad(\chi=\lambda,\mu).
\]
故加上 \(\Omega\) 的任一奇偶选择，主项各为一半。没有把 \(\mu\) 视作总取 \(\pm1\)。第一阶强度在 \([t,1]\) 除以坐标，\(t\ge1/2\) 时至多一枚，得 \(\log(1/t)\)。对 \(u>1\) 按均匀折棍的第一块积分，\(F(u)=\int_0^{1/u} F(u(1-t))dt\)，即 \(uF(u)=\int_{u-1}^u F(v)dv\)，\(u\le1\) 时为 1。原始每块均无正原子，固定阈值处可用连续逼近，得到 Dickman 比例和奇偶平分。

## 5　奇数 \(N\) 与全段接口

改取固定 \(0<\xi<1/4\)，\(I_\xi=[\xi N,(1-\xi)N]\cap\mathbb Z\)。逐列独审的初始倍长段乘积 \(\ge\xi N/4\)，内格 \(mn\le(1-\xi)N\)，可用 \(\eta=\xi/8\)。\(\log m=L+O_\xi(1)\) 对反射数成立，所有边界只改固定常数。若 \(N\) 奇，内部 \(x\) 素则 \(m=N-x\) 偶。标记是奇数，故把列权限制于偶 \(z\)，模型在奇 \(m\) 上直接定义为零。

逐列稿允许分母含 2。低分母中 \(c_2(z)=1\) 对偶 \(z\) 成立，故局部项为 2。平方展开中 \(c_2^2=1\)，共同素数 2 保留频率的项系数为零，三个选择之和为 \(-2\)，仍吻合 \(-p/(p-1)^2\)。第一轴粗数的 Bonferroni 截断包含 2，也与 \(x\) 奇一致。高分母中标记与 2 互素，折叠无改动。每个被取列满足 \(\mathfrak S_{Nz}\gg1\)，空列始终贡献零。

对奇 \(d\) 以 \(m=2du\) 代入第 2 节，长度减半正好抵消局部因子 2，主项仍为 \(H/\varphi(d)\)。若 \(2\mid d\) 则直接用 \(m=du\)，因子 2 已在 \(d/\varphi(d)\) 中。全段消去只需 \(d=1\) 的符号估计。此时 \(m=2u\)，\(\lambda(2u)=-\lambda(u)\)，\(\mu(2u)=-1_{2\nmid u}\mu(u)\)。直接把表中 \(d\) 换为 2 即得，两个符号都提出负号，但只有 Möbius 要求 \(u\) 奇。故两种奇偶中心的内部和均为 \(o_\xi(N/L)\)。外部两段由素数定理共至多 \((2\xi+o_\xi(1))N/L\) 项。先 \(N\to\infty\) 再 \(\xi\downarrow0\)，得到
\[
 \sum_{p<N,\ p\ {\rm prime}}\chi(N-p)=o(\#\{p<N:p\ {\rm prime}\})\qquad(\chi=\lambda,\mu).
\]
两份本地声明确实取所有充分大自然数和 `Finset.range N`，因此不含 \(p=N\)。本复推给出项目 GRH 条件下的结论部分，未把顶层无零前提与 GRH 等同，也未反向用这两条消去式推 KC。Li 的本地声明检测的是 \(p-1\) 的大因子，变量与 \(N-p\) 不同。

## 6　无标记层的定量限制

回到偶数 \(N\)，记 \(U=\{m:\forall p\in\mathcal B,\ p\nmid m\}\cap I\)，\(P_0=P_0(\mathcal B)\)。此时 \(\pi(m)=(m,\mathbf0)\) 在全投影中只有一个原像。由第 2 节 \(P(U),Q(U)\sim HP_0\)，且 \(P\) 在 \(U\) 上非零的点数 \(\sim HP_0/L\)。模型每点 \(Q(m)\ll\log L\)。所以
\[
 \sum_{m\in U}\min(P(m),Q(m))=o(HP_0),\qquad
 \sum_{m\in U}|P(m)-Q(m)|=(2+o(1))HP_0.
\]
这按原稿 (2) 的上确界约定，不含概率论常用的 \(1/2\)。即使只考虑无标记层，总绝对误差也不能达到 \(o(H\mathfrak S_N/L)\)。

设 \(U_p,U_c\) 是其中素数、合数层。内部真素数 \(m\) 必在 \(U_p\)。由 \(\mathfrak S_{Nm}=\mathfrak S_N(1+O(1/N))\) 对 \(m\nmid N\) 的素数成立，\(Q(U_p)\sim H\mathfrak S_N/L\)。另一方面 \(P(U)-Q(U)=O(HP_0/L)+O_B(HL^{-B})=o(H\mathfrak S_N/L)\)。于是
\[
 P(U_p)=(1+o(1))H\mathfrak S_N/L-\big(P(U_c)-Q(U_c)\big).
\]
要从这个恒等式得到固定比例下界，只须将括号内的单侧有号超额压到 \((1-c)H\mathfrak S_N/L\)，\(c>0\) 固定。换成相对于 \(Q(U_c)\) 的精度即消费稿给出的 \(\mathfrak S_N/(LP_0)\) 并留余隙。(1) 在 \(U\) 上没有入口，(2) 的绝对误差也不能承担该任务。

素模稿另有格点限制。把 \(q\) 推到 \(I\) 内的素数时，\(y_q=H/((q-1)L)<1/2\)，任何非负整数 \(n\) 都有 \(|n-y_q|\ge y_q\)。故这种逐模绝对平均即使只对素模也不能在此范围取得小于总主量的误差。现有 \(q\in(Z,2Z]\) 的结论要求商 \(a\ge A/8\to\infty\)，没有 \(a=1\)。上述两条限制都只判定所审接口，不排斥其他有号计数方法。

**有限复算。** 用有理数检查 \(N=30,42,74,105,165,221\)，在 \(1\le u\le124\) 和 \(d_0=1,3,5,7,11,15,21,35\) 的互素情形取 \(d=d_0\) 或奇中心的 \(2d_0\)，两符号卷积共 6,448 组均相符。以八组互斥小素数集合模拟带，\(k=2,\ m\le4096\)，993 次可选分解均给同一组相应投影，有 240 个整数实际分解数严格小于 \(R\)。再对 \(2\le m\le700\) 以 \(\lfloor\log_2p\rfloor/(1+\lfloor\log_2m\rfloor)\) 作有理测试质量，逐一枚举有序无放回选择，2,149 组阶乘质量不等式及继续、终止概率恒等式均相符。此处只检验组合重数和概率递推，未模拟渐近阈值。本次未运行 Lean、写入平台或作首创判断。
