RIGOROUS_PARTIAL_RESULT

# C　普通大模数上指定余类的独立复核

**PASS。** 接受[原稿](C-complete-kc-moduli.zh.md) (1)、相对渐近的例外集结论及对数权版本。冻结稿 SHA-256 为 `1CC25E4A6AEEB5687624A264207786E08087DB7BCD6B47B0874E9F0EBECE97D5`，复核分工 为 `65776A74259972C4CD3E412FF1A43DE883B8E22A49CA5D0EAA6C4224CB20B2A6`。按项目采用 Dirichlet GRH，并用 [逐列稿 (1)](C-complete-kc-columns.zh.md) 及[该稿独审](C-complete-kc-columns-independent.zh.md)，两者 SHA-256 分别为 `E167E3CD715F0F4F2983833052707D30AC737712D7E12152E355532B310A4759`、`C54DF926BF80A78C7A3DE2B5D378AC4BC355DC602DF93A376922398836B58327`。

令 \(N\) 经过充分大偶数，\(L=\log N,\ I=[N/4,3N/4],\ H=N/2,\ \rho=\varphi(N)/N\)。对固定 \(0<\gamma<1,\ 0<\eta<1/2\)，结论可写成
\[
 \sup_{e^{L^\gamma}\le A\le N^{1/2-\eta}}
 \frac L{\rho N}
 \sum_{\substack{N/A<q\le2N/A\\ (q,N)=1}}
 \left|\#\{p\in I\ {\rm prime}:p\equiv N\bmod q\}
     -\frac H{L\varphi(q)}\right|\longrightarrow0.
\]
允许 \(A\) 实数，随 \(N\) 选取。每个 \(N\) 只有一个公用的整数余类代表 \(N\)。平均对象为整个倍长段的互素模数，允许合数、素数幂及任意因子结构。没有逐模最大化余类或任意对数幂节省，不能据此宣称 Elliott–Halberstam。下文写 \(Z=N/A,\ \mathcal Q=(Z,2Z]\cap\{q:(q,N)=1\}\)，\(\Pi(q)\) 为上式计数。

## 1　核对谱输入

本步用到两件事。其一为任意合法带组对任意 \(0\le c(z)\le1\) 的真素数列上界，固定 \(\epsilon>0\) 后每组绝对误差 \(O_\epsilon(NL^{-8})\)，主项乘 \(1+\epsilon\)。此处不依赖逐列稿 (2) 的素数列校准。其二为对 \(a\le N^{1/2-\eta},\ (a,N)=1\)，\(I\) 的任意子区间 \(J\)，有
\[
 \sum_{\substack{p\in J\ {\rm prime}\\p\equiv N\bmod a}}\log p
 = |J|/\varphi(a)+O(\sqrt N L^2).
\]
由 twistedPrefix 的全特征 \(\Lambda\) 误差取两前缀、正交、去素数幂即得。正交中的 \(1/\varphi(a)\) 抵消特征数。其 \(hGRH\) 的实际定义只约束 \(0<\Re s<1\) 的零点。区间可以很短，此式保留绝对误差。逐列稿更早使用的非主特征扭素数和同样可由此全特征前缀估计在去主项后作 Abel 求和。

回查 KC 的 Prop33 和 Prop34，后者组合纤维等分布、坏状态删除、矩转移和矩收缩。其谱步骤调用有限 Hermitian 矩阵引理。去共同归一化后，\(R=2^m\)，即
\[
 |\langle f,Kf\rangle|^{2R}\le\|f\|^{4R-2}\|K^R f\|^2 .
\]
从 Cauchy 出发，反复用 \(\|K^r f\|^2=\langle f,K^{2r}f\rangle\) 即得。此步骤没有另加自守谱猜想。对 Major、Minor、Assembly、twistedPrefix 入口按本机快照逐行追踪直接 import 的本仓闭包分别涉及 8、38、2、2 个文件，域外为 Mathlib。此处是纸面依赖和源码接口检查，未重编或复验全部 Lean 证明。KC 外层 hZF 及内层 HypP、CondM 的不同用途见逐列独审 §1、§3。

| 上述来源 | SHA-256 |
|---|---|
| twistedPrefix | `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4` |
| GrhProgressionError | `285A0EBECE810BA737448290810446D21CEABDB12B3E75EAA91A374E41057EA5` |
| Major | `CA01BD8611C6CCF9DA9396A71C03F79B76F57F5689650C5D1DF32B4B882CBA6B` |
| Minor | `324E9677715F2D2D3860AF200BC29AC0D0CB547927F6AF9FBDB4A6799D9FCC82` |
| PairA | `4490163ABB7E18EF1A3B5E86D8582A04964ABEB473E8032C9FE53724C80BA628` |
| Common | `2925595D864363E620DBB8C0E0AE76F1D37C170BAA8507452A5E512248786EB8` |

## 2　从全体商到带标记的商

设 \(w(u)=u/\varphi(u)\)。对 \(U\subset[cW,CW]\) 任意区间，\(0<c<C\le2\) 固定，在 \(\log W\ge L^\gamma/5,\ W\le2N\) 上用包含排除估计互素数目。由 \(\omega(N)\le L/\log2\) 得 \(\sum_{p\mid N}1/p=O(\log L)\)。取相邻奇偶阶 \(s\sim C_B\log L\)，主项尾由指数级数阶乘尾控制为 \(O_B(WL^{-B})\)，取整项共 \(\exp(O_B((\log L)^2))\)，亦吸收。于是互素计数为 \(\rho|U|+O_B(WL^{-B})\)。此外按 \(p\le L\) 与 \(p>L\) 分开有 \(\rho\gg1/\log L\)。

对 \(\log W\ge L^\gamma/2\) 展开 \(w(u)=\sum_{d\mid u}\mu^2(d)/\varphi(d)\)。\(d\le\sqrt W\) 时 \(W/d\) 仍满足上一段计数范围，大 \(d\) 的实际个数和主密度均 \(\ll W/d\)。因 \(\sum_d\mu^2(d)/(\sqrt d\varphi(d))<\infty\)，尾 \(\ll W^{3/4}\)。故
\[
 \sum_{u\in U,\ (u,N)=1}w(u)=\rho C_N|U|+O_B(WL^{-B}),\quad
 C_N=\prod_{p\nmid N}(1+1/(p(p-1)))\asymp1 .
\]

选 \(0<\alpha<\beta<\min(1/2,\gamma)\) 仅依赖 \(\gamma\)，固定 \(k\) 达到逐列稿门槛。设满带数 \(M=\lfloor(\beta-\alpha)\log L/\log2\rfloor\)。把每个有序递增带下标 \(j_i\) 减去 \(2(i-1)\)，得允许组数 \(\binom{M-2(k-1)}k\)。每组标记倒数和一致为 \((\log2)^k+o(1)\)，各组乘积 \(b\) 不相交。对并集 \(\mathcal B\) 有
\[
 V=\sum_b 1/b\sim ((\beta-\alpha)\log L)^k/k!,\quad
 B_*=\max b\le e^{2kL^\beta}.
\]
对 \(m=1,b,[b,b']\)，\(A/m\ge e^{L^\gamma/2}\)，且 \(1\le w(mu)/w(u)\le w(m)=1+O_k(e^{-L^\alpha})\)。在 \(A/8\le a\le A,\ (a,N)=1\) 内，
\[
 \sum_{m\mid a} w(a)=\frac{7\rho C_N A}{8m}+O_B(AL^{-B}/m).
\]
令 \(R(a)=\sum_{b\mid a,\,b\in\mathcal B}1\)，\(S=\sum_{b,b'}1/[b,b']\)。重叠的两组标记在并集中至多 \(2k-1\) 个不同素数，每个并集至多 \(3^{2k}\) 个有序分配，故
\[
 0\le S-V^2\ll_k (1+\textstyle\sum_{p\ {\rm in\ bands}}1/p)^{2k-1}
 \ll_k(\log L)^{2k-1}.
\]
展开平方后恰为
\[
 \sum_a w(a)(R(a)/V-1)^2=
 \frac{7\rho C_N A}{8}(S/V^2-1)+O_B(AL^{-B}(S/V^2+3))
 \ll \rho A/\log L.
\]
此处没有把 \(\#\mathcal B\) 乘到误差上。

对 \(x=N-aq\in I,\ q\in\mathcal Q\)，必有 \(A/8\le a\le3A/4\)。先删 \(x\mid N\)，因 \(N-x>0\) 且 \(R(a)\le\tau(a)\)，两种计数总共损 \(N^{o(1)}\)。其余 \((a,N)=1\)。每个 \(a\) 有至多 \(O(N/(L\varphi(a)))\) 个真素数，因第 1 节误差与该界之比 \(\ll N^{-\eta}L^3\)。对任意 \(0\le c(q)\le1\)，插入 \(R(a)/V\) 的总绝对代价
\[
 \ll\frac{N}{AL}\Big(\sum_a w(a)\Big)^{1/2}
       \Big(\sum_a w(a)(R(a)/V-1)^2\Big)^{1/2}
 \ll\frac{\rho N}{L\sqrt{\log L}} .
\]
写 \(a=bu\) 即得原稿 (4)。没有要求每个真实商都含标记。

## 3　截顶、局部因子与总误差

令 \(z=uq\)。每个 \(z\) 的列权 \(C(z)=\sum_{q\mid z,\,q\in\mathcal Q}c(q)\) 只依赖 \(z\)，可按 \((z,N)=1\) 取值。逐 \(b\) 截顶到 \(L^5\)，实际成本至多
\[
 L^{-5}\sum_{z\le N/b}\tau(z)^2
 \le L^{-5}\sum_{z\le N/b}\tau_4(z)\ll N/(bL^2).
\]
最后一步按前三个因子作调和和。求和除以 \(V\) 为 \(O(N/L^2)\)。各组用 \(\min(C,L^5)/L^5\) 调逐列稿 (1)，乘回 \(L^5\) 且除以 \(V\)，总误差 \(O_\epsilon(NL^{-3})\)，因组数 \(\asymp_k V\)。两项均为 \(o(\rho N/L)\)。主项非负，放回未截顶权可作上界。

固定 \(b,q\)，置 \(W=A/b,\ U=[N/(4bq),3N/(4bq)]\subset[W/8,3W/4]\)。展开
\[
 \mathfrak S_{Nuq}=\mathfrak S_{Nq}\!
 \sum_{\substack{d\mid u,\ (d,Nq)=1\\d\ {\rm sf}}}g(d),\qquad
 g(d)=\prod_{p\mid d}1/(p-2).
\]
因 \(N\) 偶，\(d\) 仅含奇素因子。用第 2 节互素计数及 \(\sum_{d\ {\rm odd,sf}}g(d)/\sqrt d<\infty\)，在 \(\sqrt W\) 截断。由 \(\mathfrak S_{Nq}\ll\log L\)，加大计数精度即可得
\[
 \sum_{u\in U,\ (u,N)=1}\mathfrak S_{Nuq}
 =\frac{H}{bq}\rho\mathfrak S_{Nq}\prod_{p\nmid Nq}(1+1/(p(p-2)))
    +O_B(WL^{-B})
 =\frac{H}{b\varphi(q)}+O_B(WL^{-B}).
\]
若 \(p\nmid Nq\)，奇异乘积因子 \(p(p-2)/(p-1)^2\) 正好抵消。\(p\mid N\) 包括 2 时由 \(\rho\) 抵消，\(p\mid q\) 只留下 \(p/(p-1)\)。允许 \(q\) 与 \(u\) 或 \(b\) 共有素因子。总局部误差至多 \(O_B(\#\mathcal Q\cdot A L^{-B-1})=O_B(\rho N L^{-B-1})\)，因为 \(\sum_b1/b=V\)。由此对任意事后选取的 \(c\) 得原稿 (7)。

## 4　校准和结论边界

对未加权的总量，从另一方向固定 \(a\)。在删去 \(x\mid N\) 后，若 \(x\equiv N\bmod a\) 则 \(q=(N-x)/a\) 自动与 \(N\) 互素。写 \(J(t)=|I\cap[N-2tZ,N-tZ]|\)。第 1 节在所有 \(a\) 上的误差包括开闭端点共 \(O(A\sqrt N L^2)=o(\rho N/L)\)。去对数权带来相对 \(O(1/L)\)。\(J(t)/t\) 支撑于 \([A/8,3A/4]\)，分段光滑，最大值和总变差均为 \(O(N/A)\)。第 2 节加权估计给
\[
 \sum_{(a,N)=1}\frac{J(a)}{\varphi(a)}
 =\rho C_N\int_0^\infty J(t)\frac{dt}t+O_B(NL^{-B})
 =\rho C_N H\log2+O_B(NL^{-B}).
\]
因为每个 \(x\in I\) 允许的 \(t\) 端点为 \((N-x)/(2Z),(N-x)/Z\)。另以 \(1/t\) 在 \([Z,2Z]\) 分部求和，得 \(\sum_{\mathcal Q}1/\varphi(q)=\rho C_N\log2+O_B(L^{-B})\)。故 \(\Delta_q=\Pi(q)-H/(L\varphi(q))\) 满足 \(\sum_{\mathcal Q}\Delta_q=o(\rho N/L)\)。

在 (7) 取 \(c=1_{\Delta_q>0}\) 得 \(\sum|\Delta_q|\le O(\epsilon\rho N/L)+o_\epsilon(\rho N/L)\)。固定 \(\epsilon\) 先取 \(N\to\infty\) 的上极限再令 \(\epsilon\downarrow0\)，全部估计对允许的实数 \(A\) 一致。因 \(\#\mathcal Q\sim\rho Z\) 且 \(H/(L\varphi(q))\ge A/(4L)\)，平均相对误差趋零，再取其平方根为阈值即可。对数权版另付 \(O(\sum\Pi(q))=O(\rho N/L)\)。

只取素数模数时，主量尺度为 \(N/L^2\)，小于此处的 \(\rho N/L\)，仍需独立校准。即使获得这种校准，\(A\ge e^{L^\gamma}\) 强制 \(a\ge A/8\to\infty\)，故右项 \(aq\) 必合成。取 \(a=1\) 同时违反几何范围与标记插入所需的大商区间。无标记逐偶数真素数配对仍开放。

**复算。** 用有理数枚举 \(N=4200,5050,7200,14000\)，\(A=80,105,178,269\)。取 \(3,5,7,11,13,17,19,23\) 中的互素素数，分别作单标记和前 3 枚与其余各 1 枚的乘积标记。32 组中逐个核对按最小公倍数展开方差、按 \(z=uq\) 重排及按 \(a\) 校准，均相符。另核至 47 的局部因子消去共 616 次，9,150 对格点的商区间均正确。有限枚举只检验恒等式和端点，未模拟 KC 的渐近常数或作优先性判断。
