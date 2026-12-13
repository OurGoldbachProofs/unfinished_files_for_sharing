# C　单位商与大素模转移的独立纸审

**裁定**　按[原稿](C-complete-kc-parity.zh.md)列出的输入和检验范围，(1)–(8) 成立。两列非负权通过这些检验，却可把 \(m\) 为素数的质量全消掉。因此这是一组有效的**分布结论不充分**的反例。若要求权恰等于 \((\log x)1_{\mathbb P}(x)\)，或要求其支撑包含在真素数 \(x\) 上，反例没有这样的前提。它没有否定指定偶数的两素数表示。末段用于排除模型的「严格小于」应写成归一化后有固定正缺口，详见第六节。

## 一　核对范围与量词

| 固定对象 | SHA-256 |
|---|---|
| [原稿](C-complete-kc-parity.zh.md) | 8857A452073E034327BA52010535D55696B4ADA4B11D1875150251E373B45089 |
| 本次分工 | 13D85700660FFC9F0097AE6C4C86923D8C8AED00F227E0402CFD693269D00592 |
| [Vaughan 逐列稿](C-complete-kc-vaughan.zh.md) | 7B2404D1C61F4E333EBB7C9E2C556BC176991EBAA3285EA92BA355B9E34A4F90 |
| [整数除数和、局部因子](C-complete-kc-columns.zh.md) | E167E3CD715F0F4F2983833052707D30AC737712D7E12152E355532B310A4759 |
| [逐列独审](C-complete-kc-columns-independent.zh.md) | C54DF926BF80A78C7A3DE2B5D378AC4BC355DC602DF93A376922398836B58327 |
| [空带稿](C-complete-kc-empty.zh.md) | 7B0795D1AF37971A1DB9FCE70A8AF7915F8BE9DEA2E5197F63483B6A6DC08AAE |
| 项目全特征前缀第 14 行 | 262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4 |

本次复核为纸面推导，未作 Lean 编译。\(N\) 逐个经过充分大偶数，不在 \(N\) 上平均。所有常数允许依赖事前固定的精度及带参数。写
\[
L=\log N,\quad \ell=\log L,\quad y=e^{\ell^2},\quad Y=e^{\sqrt L},
\quad I=[N/4,3N/4],\quad H=N/2,\quad x=N-m .
\]
对每个 \(N\) 构造固定的 \(W,W_1\)，选精度只改变证明参数。\(J\) 的 \(|J|\) 取实长度，端点开闭造成的取整误差由原界吸收。

| 检验 | 成立的范围 | 不能外推的部分 |
|---|---|---|
| 标记列 | 任意预定精度，随后固定合格带数 \(k\)、起始带下限和 \(0<\alpha<\beta<1/2\)。对每个 \(J\) 一致地控制列绝对误差之和 | 没有把 \(\sup_J\) 放进列和，也没有单列相对下界 |
| (1) | \(d\le\sqrt N e^{-\ell^4}\)，每模最坏单位类、最坏区间，再求绝对和 | 包含每个固定 \(N^{1/2-\epsilon}\) 范围。短于 \(\sqrt N L^{-B}\) 的任一固定 \(B\) 版本 |
| (2) | 固定 \(\gamma>0\)，\(d\le N/e^{L^\gamma}\)，\((d,N)=1\)，指定 \(x\equiv N\bmod d\) | 过渡段只给对 \(H/\varphi(d)\) 的 \(o(1)\) 相对误差。短区间不以 \(\lvert J\rvert/\varphi(d)\) 作相对分母。未取任意单位类 |
| (3) | 每个固定 \(A,K>0\) 下对 \(1\le a\le L^K,\ (a,N)=1\) 一致 | \(a=1\) 恰是两列不一致的位置。\(a>1\) 的信息不能补它 |
| (4) | 固定 \(1\le a<b<\infty\) 的段及全体素数的正负部总量 | 正负部作用于每个 \(E_q\) 的整和。未控制先对每个 \(m\) 取正负部的和 |

在[大模数](C-complete-kc-moduli.zh.md)及[大素模](C-complete-kc-prime-moduli.zh.md)稿的 \(N/A<d\le2N/A\) 上，\(X=N/d\ge A/2\)。在下端 \(A=e^{L^\gamma}\) 时应用 (2) 宜取任一较小固定 \(0<\gamma'<\gamma\)。此时逐模误差 \(o(X)\) 一致。合计对数权后分别为 \(o((\varphi(N)/N)N)\)、\(o(N/\log(N/A))\)，使用相应的互素模数计数与素数定理即可。

## 二　底权、标记与小商

令 \(C_N=g/V_0\)。逐素数拆开即得
\[
C_N=\prod_{p\le y}(1-1/p)^{-1}
     \prod_{\substack{p>y\\p\mid N}}(1-1/p)^{-1}
     \asymp\ell^2 .
\]
\((m,N)=1\) 与 \((x,N)=1\) 等价。因此 \(W=C_N\) 乘以 \(x\) 避开所有 \(p\le y\) 与所有 \(p\mid N\) 的指标。\(W_1=W(1+\lambda(m)1_{P^-(m)>Y})\) 只取 \(0,W,2W\)。素数 \(m\in I\) 必大于 \(Y\)，故 \(W_1(m)=0\) 精确成立。反之每个标记乘积有一枚小于 \(Y\) 的素因子，因为 \(2L^\beta<\sqrt L\) 最终成立。故 \(\Delta(az)=0\) 对所用全部列逐项成立。

截断阶 \(j=\lceil C\ell\rceil\) 的下一阶绝对尾由 \(\Sigma^{j+1}/(j+1)!\) 控制，\(\Sigma=\sum_{2<p\le y}1/(p-1)=O(\log\ell)\)。若计入素数 2，单列处理或将 \(\Sigma\) 加 1 都可。所有截断模数 \(h\le e^{O_C(\ell^3)}\)，取整成本对 \(X\ge e^{L^\gamma}\) 可省任意固定对数幂。任意单位类 \(x=r\bmod d\) 中只有 \((h,d)=1\) 才可有 \(h\mid x\)。大于 \(y\) 的 \(N\) 因子删去至多 \(O(\ell^2 L(X/y+1))\)。主密度为
\[
C_N\prod_{\substack{p\le y\\ p\nmid d}}(1-1/p)
=\frac d{\varphi(d)}(1+O(L/y)).
\]
这证明 \(W\) 的 (2)，且可对任意单位类。多取两个对数幂后按 \(d\) 求和得到 \(W\) 的 (1)。

标记中 \(a,z\) 均与 \(N\) 互素，只需筛 \(p\le y,\ p\nmid N\)。逐个 \(x\) 的出现次数至多 \(\tau(N-x)\)。对下一阶二项系数 \(B_j(x)\)，其总和有任意对数幂节省，且 \(B_j(x)\le\tau(x)\)。故
\[
\sum_{x\in I}\tau(N-x) B_j(x)
 \le \left(\sum B_j(x)\right)^{1/2}
       \left(\sum\tau(N-x)^2\tau(x)\right)^{1/2}.
\]
第二因子平方至多 \(NL^{O(1)}\)。Ramanujan 展开后，对平方自由 \((t,N)=1\)，低分母系数为
\[
C_N\sum_{\substack{h:\ t\mid h\\\omega(h)\le j}}\frac{\mu(h)}h
=C_NV_0\,\frac{\mu(t)}{\varphi(t)}+O_E(L^{-E})
=g\frac{\mu(t)}{\varphi(t)}+O_E(L^{-E}),
\]
其中 \(h\) 只取筛内平方自由数。先定 \(R=L^{D_0}\)，再取 \(E,C\)，保证 \(j-\omega(t)\) 在 \(t\le R\) 上仍足够大。一般系数绝对值至多 \(C_NO(L)/t\)，支撑 \(e^{O_C(\ell^3)}\) 在逐列稿 (4) 的容许范围内。用该式及其 (5) 得 \(K_z(J)\mathfrak S_{Nz}\)。只用整数除数平均，未将真素数的 Vaughan 双线性结论反过来假设给所造权。

式 (5) 的参数 \(u\) 不必小，但须 \((u,N)=1\)。对 \(p>Y\)，若筛素数 \(r\mid u,\ r\nmid N\)，则 \(N-up\) 不可能被 \(r\) 整除。对 \(r\nmid Nu\) 只有单位类 \(p=N\bar u\bmod r\) 被禁。CRT 后每个 \(h\) 对应一个单位类，均值为 \(1/\varphi(h)\)。项目 GRH 误差逐项合计至多 \(e^{O_C(\ell^3)}\sqrt Z L^{O(1)}\)，因 \(Z\ge Y\) 可吸收。主系数在 \(r\le y,\ r\mid Nu\) 处为 \(r/(r-1)\)，在其余小素数处为 \(1-(r-1)^{-2}\)，含 \(r=2\) 的前者。补尾相对误差 \(O(L/y)\)。删 \(p\mid N\) 的代价至多 \(O(L\ell^2)\)。所以 (5) 成立，误差以最高端 \(Z\) 计，未声称任意短区间相对渐近。

取 \(u=a,\ J'=I/a\) 并除以 \(H\) 得 (3)。每个 \(2\le a\le L^K\) 都含 \(Y\) 以下的素因子，\(a=1\) 则直接落在被消掉的素数行。删去的单位商是 \(\mathfrak S_N+o(1)\)，没有多余的 \(L\) 或 \(1/2\) 因子。

## 三　独立检查 (6) 与分布水平

令 \(b(n)=\lambda(n)1_{(n,N)=1}1_{P^-(n)>Y}\)，\(b(1)=1\)。完全乘法保证 \(b(kv)=b(k)b(v)\)，含重复素因子也成立。对 \(c\bmod s\) 令 \(k=(s,c),\,d=s/k\)，则 \(v\equiv c/k\bmod d\) 为单位类，\(c=0\) 时 \(d=1\) 也合法。放宽对 \(k\) 的最大值为和，尺度 \(Z=X/k\ge\sqrt X\)，\(d\le\sqrt Z L^{-D}\)。这一步只损一个 \(L\)。

**主特征。** \(b(v)1_{(v,d)=1}=\lambda*h(v)\)，这里 \(*\) 表示卷积，\(h\) 是仅含 \(p\le Y\) 或 \(p\mid Nd\) 的平方自由数指标。Euler 局部因子 \((1+p^{-s})^{-1}(1+p^{-s})=1\) 验证删素数方向。由 \(\lambda=1_{\square}*\mu\) 及普通 Möbius 前缀的任意对数幂节省，先切平方根变量于 \(z^{1/4}\)，得相同的 Liouville 前缀界。该输入可沿用 [Vaughan 稿 §2](C-complete-kc-vaughan.zh.md) 所引 Davenport，或在项目假设下用[前次独审 §1](C-complete-kc-vaughan-independent.zh.md)。

在 \(h\) 变量不超过 \(\sqrt Z\) 时，用 \(\log Z\gg\sqrt L\) 换算节省。另一段由
\[
\sum h(u)u^{-1+1/\sqrt L}\ll L^{C_0},
\qquad Z^{-1/(2\sqrt L)}\le L^{-B/4}
\]
控制，因为 \(p\le Y\) 有 \(p^{1/\sqrt L}\le e\)，大于 \(Y\) 的额外素数只有 \(O(L)\) 个且每项 \(\le e/Y\)。取 \(B\) 大于所需节省连同 \(C_0\) 的四倍并预留求和损失。主特征带 \(1/\varphi(d)\)，求和只损 \(O(L)\)。

**非主特征。** 对任一区间先估 \(b(v)\log v\) 再分部求和。完全乘法给
\[
b(v)\log v=\sum_{rw=v}b(r)\Lambda(r)b(w).
\]
在 \(w=1\) 部分，\(v\asymp Z\gg Y\)，去掉高次幂及 \(p\mid N\) 后只剩负素数对数权。用 [Vaughan 讲义第 3 页的 Bombieri–Vinogradov 定理](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3)，其最大单位类和最大前缀可同时使用。对数变量从 \(\log Z\gg\sqrt L\) 换回 \(L\)，指数先加倍。若保留项目 GRH，直接用全特征前缀与正交即可。每模 \(O(\sqrt Z L^2)\) 乘 \(\sqrt Z L^{-D}\) 后足够。两种方法均需扣去主特征均值，而非把主项当作非主误差。

在 \(w>1\) 部分，两轴都大于 \(Y\)。矩形公比 \(1+L^{-M}\)，跨越任一移动端点的所有乘积只在总长度 \(O(ZL^{-M})\) 的边缘内。每个整数的绝对卷积权至多 \(\log v\)。因此各模合计的边缘成本
\[
\ll ZL^{2-M}+\sqrt Z L^{O(1)}
\]
对端点一致，无须再乘矩形个数。内部至多 \(O(L^{2M+2})\) 个矩形，可全部按绝对上界相加。

写 \(d=jt\)，\(t>1\) 为导子，保留两段系数中的 \((r,j)=(w,j)=1\)。即使 \((j,t)>1\)，仍有 \(1/\varphi(jt)\le1/(\varphi(j)\varphi(t))\)。在 \(t\le L^{D_1}\) 时对第一列先用非主前缀。其素数部分在 \(r>Y\) 为负，边端截到 \(Y\) 即可。高次幂及 \(p\mid Nj\) 的绝对成本均由 \(O(\sqrt R L^2+L^2)\) 包住。选 \(D_1\) 后，\(R\ge Y/2\) 足以支付任意固定幂损失。

对 \(t\asymp T>L^{D_1}\)，依[乘积集合稿 §2](C-conditioned-rows.zh.md)的本原特征大筛，对固定 \(j\) 和矩形 \(r\asymp R,\ w\asymp W',\ RW'\asymp Z\) 得
\[
\frac{L^{O(1)}}{T}\sqrt{(R+T^2)(W'+T^2)RW'}
\ll L^{O(1)}(Z/T+Z/\sqrt R+Z/\sqrt{W'}+T\sqrt Z).
\]
第一和末项分别由 \(D_1,D\) 控制，中间两项由粗数条件控制。先取 \(M\)，后取 \(D_1,D\)，支付所有矩形、倍长段和 \(\sum_j1/\varphi(j)\) 的代价。上述论证给去掉 \(\tau^2\) 的 (6)。记每模最大和为 \(S_s\)，则 \(S_s\ll X/s\)，
\[
(\sum_s\tau(s)^2 S_s)^2\le(\sum_s S_s)(\sum_s\tau(s)^4 S_s)
\ll (\sum_s S_s)\,X L^{16}.
\]
故先取大于 \(2A+16\) 的节省即可，\(B,D\) 允许随该精度增大。

**回代。** 对 (1) 截断后 \(s=[d,h]\le\sqrt N\exp(-\ell^4+O_C(\ell^3))\)，每个 \(s\) 的有序来源不超过 \(\tau(s)^2\)。\(m=N-x\) 所在类可为非单位，正是上面 \(k\) 分解的用途。下一阶余项用 \(|b|\le1\) 对单位 \(x\) 类直接计数。对 (2)，若 \(b(d)=0\) 则有号项为零，否则令 \(m=dv\)，筛条件变成 \(v=N\bar d\bmod h\)，此处 \((d,h)=1\)。\(X\ge e^{B\sqrt L\ell}\) 可用 (6)。\(X\le Y\) 时因 (2) 的下限，\(1<v<Y\)。中间段用粗数上界 \(\#\{v\le X:P^-(v)>Y\}\ll X/\log Y\) 得原误差。这里不能把一个模数的过渡段误差升格为任意对数幂。

## 四　单位商流向与两个符号

令 \(t=\log X/\sqrt L,\ X=N/q\)。\(E_q\) 只计 \(m/q>1\)，因此在 \(X\le Y\) 时为零，包含 \(q=m\) 的素数点已被剔除。\(Y<X<4Y\) 的 \(\log q\) 加权绝对和至多 \(O(N\ell^2/\sqrt L)\)。\(X\ge e^{B_5\sqrt L\ell}\) 用 (2) 给 \(O(N L^{-4})\)。余段 \(4Y\le X\le e^{B_5\sqrt L\ell}\) 中 \(q>Y\)，故 \(\lambda(qv)=-\lambda(v)\)。

**先加 \(\log v\)。** 对 \(v\) 有 \(j+1\) 个素因子含重数，若不同因子重数为 \(e_p\)，则有序展开中标记最后一个因子的对数，再除以 \(j!\)，所得绝对权为 \((\log v)/\prod e_p!\)。无平方因子时精确。有重复时差至多 \(\log v\)，数目至多 \(X\sum_{n>Y}n^{-2}\ll X/Y\)。符号为 \((-1)^j\)，故零阶项为正。这里的平方误差和 \(W\) 的平台高度合计正是 \(O(X\ell^2 L/Y)\)。

对前 \(j\) 枚的积 \(u\)，仅当内区间非空时才用 (5)，此时 \(qu\le N/Y\)。保留 \((u,N)=1\)，并用 \(q\nmid N\) 得 \((qu,N)=1\)。\(\mathfrak S_{Nqu}/\mathfrak S_N=1+O(L/Y)\)。内区间最高端至多 \(3X/(4u)\)，错误合计多付
\(\exp(\sum_{Y<p\le X}1/p)\ll t\)，可通过事前增加 (5) 的精度吸收。补回 \(p_i\mid N\) 只在积分主项进行，倒数和至多 \(O(L/Y)\)。变元 \(z=up\) 给 \(dz/u\)，获得 (8)。

**连续极限。** 对 \(s=\log p/\sqrt L\)，从 \(Y\) 到任意 \(e^{s\sqrt L}\) 的素数倒数和为 \(\log s+O(1/\sqrt L)\)。端点严格或非严格只差至多 \(1/Y\)。在每个坐标固定其余变量后，限制是前缀，故望远镜替换的误差和为
\[
\sum_{j\ge1}\frac{O(j)}{j!\sqrt L}
       (\log t+O(1/\sqrt L))^{j-1}=O(t/\sqrt L).
\]
令 \(I_j(w)=\int_{s_i>1,\sum s_i<w}\prod ds_i/s_i\)，\(I_0=1\)。对每个有限 \(w\) 只有有限个非零项。缩放单纯形 \(s_i=wv_i\) 后逐个下端求导，\(wI'_j(w)=jI_{j-1}(w-1)\) 于 \(w>1\)，边界整数点也可按连续延拓理解。故 \(\sum_j(-1)^j I_j(w)/j!=\rho(w)\)，因为起值为 1，递推方程为 \(w\rho'(w)=-\rho(w-1)\)。积分恒等式 \(w\rho(w)=\int_{w-1}^{w}\rho(s)\,ds\) 排除首个零，进一步得 \(0<\rho\le1\)、单调、Lipschitz 和 \(\rho(w)\to0\)。

在 \(z\in[X/4,3X/4]\)，\(w=\log z/\sqrt L-1=t-1+O(1/\sqrt L)\) 且 \(w\ge0\)。加权主项是 \((X/2)\mathfrak S_N\rho(t-1)\)。用 \(|\log v-\log X|\le\log4\) 和粗数个数，改为 \(\log X\) 的成本至多 \(O(X\ell^2/\sqrt L)\)。除以 \(\log X\)，因 \(t\le B_5\ell,\ X/2=H/q,\ \mathfrak S_N\gg1\)，得 (7)。统一误差是括号内的**加性误差**。当 \(t\) 随 \(N\) 增大，不能据此逐模断言 \(E_q\) 非负。

**正负部。** 在主段令 \(M_q=H\mathfrak S_N\rho(t_q-1)/(q\log X)\)，段外置零。上述结果给出
\[
\frac1{H\mathfrak S_N}\sum_q(\log q)|E_q-M_q|
\ll \frac{\ell^2(1+\log(B_5\ell))}{\sqrt L}+o(1)=o(1).
\]
利用 \(\sum_{q\le z}(\log q)/q=\log z+O(1)\)，乘 \(q\) 的单调函数 \(\rho(t_q-1)/\log(N/q)=O(1/\sqrt L)\) 分部求和。排除 \(q\mid N\) 的费用可忽略。因 \(d\log q=-\sqrt L\,dt\)，任意固定子段的归一化主项趋于
\[
\int_a^b\rho(t-1)\,\frac{dt}{t}=\rho(a)-\rho(b).
\]
全段两端趋近 \(1,\infty\)，极限为 1。由于 \(M_q\ge0\)，有 \((E_q)_-\le|E_q-M_q|\) 及 \(\lvert(E_q)_+-M_q\rvert\le |E_q-M_q|\)。这同时证明 (4) 的两条单侧结论。特别在 \(1\le t\le2\) 上为 \(\log2\)。这里从未令 \((\sum_m\Delta(m))_+=\sum_m(\Delta(m))_+\)。

另用 \(\sum_{q^j\mid m}\log q=\log m\) 检验总量。由 (1) 的 \(d=1\) 与分部求和，带 \(\log m\) 的有号总和 \(o(N)\)。高次幂在 \(\Delta\) 支撑上仅来自 \(q>Y\)，成本 \(O(N\ell^2 L/Y)\)。\(m=q\) 贡献由 (3) 为 \(-H\mathfrak S_N+o(N)\)。因此非单位商净值确为 \(H\mathfrak S_N+o(N)\)。该恒等式只校验净值，位置与负部还需要上面的绝对和估计。

## 五　哪些部分可摆脱项目 GRH

这是对输入强度的补充审查。原稿在所述条件下已经成立。若标记只取 \(\lambda_1\ge L^\alpha\) 的原始区间，模型的这些分布性质可以用无条件的经典估计取得。所用最大前缀和模数范围见 [R. C. Vaughan 讲义第 2–3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=2)的特征版 Siegel–Walfisz 和 Bombieri–Vinogradov。

1. (5) 中对每个平方自由 \(h\) 至多一个单位类，下一阶估计亦然。因 \(Z\ge Y,\ \log Z\ge\sqrt L\)，有 \(e^{O_C(\ell^3)}\le\sqrt Z/(\log Z)^D\) 对每个固定 \(D\) 最终成立。用 Bombieri–Vinogradov 对 \(h\) **整批**求绝对和，两端点分别估计，无需每模 GRH。素数幂费用 \(e^{O_C(\ell^3)}\sqrt Z L^2\) 亦足够小。
2. (6) 的小导子 \(t\le L^{D_1}\) 在 \(R\ge Y/2\) 满足 \(t\le(\log R)^{2D_1+1}\)，用非主特征 Siegel–Walfisz 可省任意 \(L\) 的幂。大导子、主特征和 \(w=1\) 仍用原稿的大筛、Davenport 和 Bombieri–Vinogradov。
3. 标记列的低分母平均在首枚素数端点 \(P\ge e^{L^\alpha}\) 处理。\(r\le L^{D_0}\le(\log P)^{D_0/\alpha}\)，所以 Siegel–Walfisz 再分部求和足以支付所需幂次。删 \(p\mid N\) 只损 \(O(L)\)。高分母的整数 Gram 估计与局部因子补尾不调用 KC 双线性结论。

若允许 \(\lambda_1=B\log L\)，首枚可仅为 \(L^B\) 量级。这时上述第三步不能把 \((\log P)^{-E}\) 换成任意 \(L^{-A}\)，低模范围也可能超出 Siegel–Walfisz。这个更强标记版本仍按原稿保留项目假设。这里只谈**所造权**的检验，没有把真素数的 KC / Vaughan 结论改成无条件定理。

## 六　空带条件、反例边界与修辞修正

固定 \(0<\gamma<1/2\)。对[空带稿](C-complete-kc-empty.zh.md)的任意 \(\mathcal E\)，截断阶 \(O_D(\ell)\) 产生的 \(d\le\exp(O_D(\ell L^\gamma))\) 均与 \(N\) 互素，且 \(N/d\gg e^{B_A\sqrt L\,\ell}\)。可用 (2) 中任意对数幂精度。误差逐项带 \(N/d\)，对 \(d\) 求和只损 \(\prod_{p\in\mathcal E}(1+1/p)\ll L^{O(1)}\)。主项乘积是 \(P_0=\prod_{p\in\mathcal E}(1-1/(p-1))\)，下一阶有阶乘尾。故两列在 \(U\) 的总量均为 \(HP_0+O_D(H L^{-D})\)，且 \(\sum|\Delta|\ll N\ell^2/\sqrt L=o(HP_0)\)。更换为不交的较高标记带后，丰富层由列平均处理，其余沿用空带稿第 2 节的有限覆盖。

**还能模拟总变差的数值。** 原稿第 230 行正确区分了真素数支撑。数值上甚至能得到该稿 (3) 的最大总变差。事实上
\[
\#(U\cap\operatorname{supp}W)=W(U)/C_N\ll HP_0/\ell^2,
\qquad \operatorname{supp}W_1\subseteq\operatorname{supp}W .
\]
模型 \(Q_N\) 的逐点质量 \(\mathfrak S_{Nm}\ll\ell\)。故对 \(F=W,W_1\) 都有 \(\sum_U\min(F,dQ_N)\ll HP_0/\ell=o(HP_0)\)。结合两侧总量得
\[
\sum_{m\in U}|F(m)-dQ_N(m)|=(2+o(1))HP_0.
\]
因此仅增加这个数值条件也不能排除模型。上述推导没有让 \(x\) 的素性变成真命题。

**建议改写末段。** 令 \(P_N^*(m)=1_{\mathbb P}(N-m)\log(N-m)\)，\(E_q^*\) 依原定义以 \(P_N^*-W\) 替换 \(\Delta\)。若想用某固定 \(1<a<b<\infty\) 子段排除模型，需要例如
\[
\limsup_{N\to\infty,\ 2\mid N}
\frac{\sum_{a\le t_q\le b}(\log q)(E_q^*)_+}{H\mathfrak S_N}
<\rho(a)-\rho(b).
\]
若只要求每个大 \(N\) 严格小于右端，仍可能从下方趋于同一极限。即使有上述固定缺口，它只排除本次补偿机制。要推出每个指定偶数的素数表示，还需排除其他段或其他结构的补偿。把非单位商总成本重新写成原来缺失的素数和再假设其有严格缺口，未降低母题难度。
