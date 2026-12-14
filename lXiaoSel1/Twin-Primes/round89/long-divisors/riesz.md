# R89 LD12 · 平方截断可逐层交换，奇高层正部有数值上包

**结论及限制。** 与 [LD11](odd.md) 的硬阶跃分开使用。对平方截断，在原来的 \(P(n+h)\) 真素样本上，全部高阶的**绝对**余量可几何控制，不需要先取粗筛。取半阶时留下真二素与真三素的一个门：若它们的指定正加权和的 liminf 小于 3.5157，就有孪生正量子列。普通轴的对应值约 3.12765，**不是**所需的真上界。§6 的轮廓例说明即便取得这些全部截断的精确总量，加上各盒现有上价，也不能直接从中推得孪生。

## 1. 平方族及总式

固定 \(h=2,-2\) 各自一套。用 \(X<n\le2X\)，\(L=\log X,\ell=\log L\)，素数指示 P，
\(H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\)，
\([f]=H^{-1}\sum_n f(n)P(n+h),\ B=[P]\)。另记 \(\langle f\rangle=(L/X)\sum_n f(n)\) 为**普通**价。
取固定 \(0<\alpha\le a\le1/2\)，写
\[
 f_a(t)=(1-t/a)_+^2,\qquad F_a(n)=\sum_{d\mid n}\mu(d)f_a(\log_n d).
\]
这里无粗筛、无预删平方。令 \(\omega(n)\) 表示**不同**素数个数。我们证明
\[
 [F_a]=2/a+o(1),\quad
 \limsup_{X\to\infty}\sup_{\alpha\le a\le1/2}
 \left([1_{\omega(n)\ge K}|F_a|]+\langle 1_{\omega(n)\ge K}|F_a|\rangle\right)
 \ll_\alpha K^5(2/3)^K.                                                   \tag{1}
\]
第二式取充分大的 K。重复素数在两种归一的绝对总价中均为 \(o(1)\)。下文给每个固定素数层的精确普通积分；(1) 允许把这些层相加而不会遗失随 X 逃向无穷的量。

第一式只需通常 BV、PNT、Brun–Titchmarsh。写 \(D_0=\sqrt X/L^C\)，C 充分大。对 \(D_0<d\le\sqrt{2X}\)，真测试迫 d 奇，权至多 \(O_\alpha((\ell/L)^2)\)，Brun–Titchmarsh 给模 d 单价 \(\ll X/(\phi(d)L)\)，故归一后合价 \(O_\alpha(\ell^3/L)\)。同样可延长模型。对 \(d\le D_0\)，BV 在共同端点后分部，\(f_a(\log_y d)\) 对 y 的导数 \(\ll_\alpha 1/y\)，故只剩下
\[
 \frac1H\sum_{n}P(n+h)
 \sum_{2\nmid d}\frac{\mu(d)}{\phi(d)} f_a(\log_n d).
\]
按 [LD1 (3)](../../round86/long-divisors/ledger.md) 的奇模零阶、一次矩及相同分部的有界二次矩，在 \(d\le n^a\) 的内和为
\(2\mathfrak S_2/(a\log n)+O_\alpha(L^{-2})\)，即得所述。此处无模数超过平方根的分布输入。

## 2. 真绝对尾：第三差支付一个窗口

先除 \(v=n/\mathrm{rad}(n)>X^{\alpha/8}\) 的例外；n 有平方因子 \(b^2\) 且 \(b>X^{\alpha/16}\)，因为 \(2\lfloor e/2\rfloor\ge e-1\)。例外数 \(\ll X^{1-\alpha/16}+\sqrt X\)，按 \(|F_a|\le\tau(n)\)、Cauchy 与 \(\sum\tau^2\ll XL^3\) 代价可忽略。

固定 \(k=\omega(n)\ge\lceil24/\alpha\rceil+3\)，记最小三枚不同素 \(p_1<p_2<p_3\)，
\(x_i=\log_n p_i,\ y_i=(\log p_i)/L\)。余 \(k-3\) 枚的方自由子积写 b。按 \(p_i\) 是否入除数配成八项一组。因 \(f_a'\) 的 Lipschitz 常数 \(\le2/\alpha^2\)，其二阶差 \(\le2x_1x_2/\alpha^2\)，再差一次，整组绝对值
\(\le4 y_1 y_2/\alpha^2\)。更重要的是 \(f_a\) 在 a 两侧各为二次以下多项式，因此只在
\[
              a-x_1-x_2-x_3\le\log_n b\le a                             \tag{2}
\]
才可能非零。由于 \(x_3\le1/(k-2)\)，左端至少 \(7\alpha/8\)。在 \(\mathrm{rad}(n)\) 中除了 \(p_1p_2p_3\) 和 b 以外的子积 c，满足 \(\log_n c\ge1/2-\alpha/4\)。从 b,c 中各取最大的**不整除 v** 的素数 r,s。二者必有且分别 \(\ge X^{\alpha/(2k)}\)：被 v 占用的不同素的乘积至多 \(X^{\alpha/8}\)。

除 r,s 外，其余 \(k-5\) 枚非小三素按大小取出，各指定在 b 还是 c，至多 \(2^{k-5}\) 种。此时 v 只含已定的 \(k-2\) 枚不同素；可全付
\[
              \sum_v\frac1v\le\prod_{\text{已定 }p}(1-1/p)^{-1}\le k,
\]
末式按第 j 个素数 \(\ge j+1\) 逐个相乘。固定这些数据后，(2) 迫 r 落在一个对数长度 \(\le\log2+3\log p_3\) 的区间：b/r 已固定，且 \(X^a/(p_1p_2p_3)\le b\le(2X)^a\)。按对数单位段用素数计数上界，得到
\(\sum_r1/r\ll_\alpha k y_3\)。这里只需 Chebyshev，不需短区间素数定理。

再定 r，记 \(M=n/s\)，则 \(X/M\ge X^{\alpha/(2k)}/2\)。对普通价，用素数上界 \(\ll_\alpha k X/(ML)\) 计 s。对真价，筛 \(s,Ms+h\) 同为素数，奇 M 情形
\[
                       \ll_\alpha k^3 X/(ML^2).                           \tag{3}
\]
M 偶时第二数为偶，无贡献。证明 (3)：在 \(Z=(X/M)^{1/1024}\) 内用 [LD2 §4](../../round86/long-divisors/rough.md) 的整数两根上筛，局部密度 \(\ll(\log Z)^{-2}\prod_{p\mid M,p>2}(p-1)/(p-2)\ll k(\log Z)^{-2}\)，末步仍按递增奇素编号相乘。取整余 \(O((X/M)^{268/1024})\) 低阶；这里 \(k\ll L/\ell\) 由 \(k!\le2X\)，故 \(X/M\to\infty\) 一致，且 \((\log Z)^{-1}\ll_\alpha k/L\)。s 本身大于 Z。

合并两归一，k 层绝对价除去首段例外后至多
\[
 \ll_\alpha k^5\,2^{k-5}
 \sum_{p_1<p_2<p_3}\frac{y_1 y_2 y_3}{p_1p_2p_3}
   \frac{(\log(1/y_3)+C_0)^{k-5}}{(k-5)!}.                               \tag{4}
\]
确切地说限 \(p_3\le X\)。余 \(k-5\) 枚全部大于 \(p_3\)，从无序素集到有序求和付阶乘分母，Mertens 给括号，\(C_0\) 绝对。这里 k 的五次幂来自 v、r 和 (3)，不是每个剩余素各丢一个常数。在 \(e^{-j-1}<y_3\le e^{-j}\)，\(j\ge0\)，前三素的加权倒数和由 \(\sum_{p\le U}\log p/p\ll\log U\) 上包为 \(O(e^{-3j})\)。最后
\[
 \sum_{j\ge0} e^{-3j}\frac{(j+1+C_0)^{k-5}}{(k-5)!}
 \le e^3\int_0^\infty e^{-3t}\frac{(t+1+C_0)^{k-5}}{(k-5)!}dt
 \ll 3^{-(k-5)} .
\]
于是 (4) 逐 k 求和给出 (1) 第二式。

对固定 \(k\ge2\) 也要防小素逃逸。在 v 未超界且最小素 \(p_1\le X^\epsilon,\ \epsilon<.01\) 时，单次差给 \(|F_a|\ll_{\alpha,k} y_1\)。去掉整除 v 的素及 \(p_1\)，还有一枚 \(s\ge X^{1/(2k)}\)。按上法把 v 的倒数和与 s 的筛价付掉，得两种归一的绝对价
\[
 \ll_{\alpha,k}\sum_{p_1\le X^\epsilon}\frac{y_1}{p_1}
         (\log(1/y_1)+C_0)^{k-2}
 \ll_{\alpha,k}\epsilon(1+|\log\epsilon|^{k-2}).                          \tag{5}
\]
若所有素都大于 \(X^\epsilon\)，非平方自由仅在 \(O(X^{1-\epsilon})\) 个 n 上出现。\(k=1\) 的合数只是素数幂，直接舍去。先固定 K 付 (5)，再用 (1) 取 K 大，得平方自由替换的总价 \(o(1)\)。

## 3. 普通层生成式；真层的可用输入

对 \(\Delta_k=\{x_i>0,\sum x_i=1\}\) 及 \(d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)\)，设
\[
 D_{a,k}(x)=\sum_{S\subset[k]}(-1)^{|S|}f_a\left(\sum_{i\in S}x_i\right),
 \qquad I_{a,k}=\int D_{a,k}\,d\nu_k,\quad I_{a,1}=1 .
\]
对每个固定 k，\(\int|D_{a,k}|d\nu_k<\infty\)，由配最小坐标后的一阶差 \(O_{\alpha,k}(\min x_i)\) 即知，参 (5)。在 \(x_i\ge\epsilon\) 上先由素数定理与 Mertens 逐因子取极限，末因子用 PNT，因子排序给 \(1/k!\)；再用 (5) 去掉 \(\epsilon\)。所以
\[
 \lim_{X\to\infty}\langle 1_{\omega=k}(\pm F_a)_+\rangle
                    =\int(\pm D_{a,k})_+d\nu_k.
\]
对 \(k\ge3\) 同 [LD11 §3](odd.md) 的固定小盒转移，依赖 [R76c](../../round76/correlation/cap.md) 的真素轴上价，可得
\[
 \limsup_{X\to\infty}[1_{\omega=k}(\pm F_a)_+]
                    \le 3.243310\int(\pm D_{a,k})_+d\nu_k.              \tag{6}
\]
只须最小素轴位于 \([\epsilon,1/3+o(1)]\)，补乘系数重数 \(\le(k-1)!\)，先定 \(\epsilon,k\) 才取转移的内部参数。(6) 后可叠任意一族 k，理由是 (1) **先**独立控制了真尾，而非假设 (6) 的小盒参数对 k 一致。

对 \(|z|<1\)，普通价的精确生成函数为
\[
 G_a(z)=\sum_{k\ge1}I_{a,k}z^k
     =\frac{\sin(\pi z)}{\pi}\int_0^a\frac2a(1-t/a)
                        \left(\frac{1-t}{t}\right)^z dt.                 \tag{7}
\]
证明：给 \(d\nu_k\) 乘 \(\prod x_i^\delta\) 后令 \(\delta\downarrow0\)，可用控制收敛。定义
\[
 T(u,w)=\frac1{\Gamma(u)\Gamma(w-u)}
         \int_0^a f_a(t)t^{u-1}(1-t)^{w-u-1}\,dt.
\]
把积分中的 0 端主项 \(a^u/u\) 显出后，其余在 \((0,0)\) 附近解析，除以 Gamma 因子即为解析函数。\(T(0,w)=1/\Gamma(w)\)，\(T(w,w)=0\)（小正 w）。由子集坐标和的 Beta 积分，正则后的 \(I_{a,k}\) 是
\[
 \frac{\Gamma(\delta)^k}{k!}\sum_{j=0}^k(-1)^j\binom kj T(j\delta,k\delta).
\]
二元 Taylor 中 u 次数不足 k 者相消，极限即为 \((-1)^k[u^k]T(u,0)\)。在 \(\Re u>0\) 先对 \(T(u,0)\) 分部，配 \(\Gamma(u)\Gamma(-u)=-\pi/(u\sin\pi u)\)，再作解析延拓，得 \(T(-z,0)\) 如 (7)。常数项为 0。由 (1) 的普通价尾，绝对收敛半径至少 \(3/2\)，所以
\[
             G_a(1)=2/a,\qquad G_a(-1)=0.                               \tag{8}
\]
确实前者在 (7) 的 0 端消去简单极点，后者的积分本身有界。

## 4. 半截点各层符号与 Fourier 绝对价

现取 \(a=1/2,\ F=F_{1/2}\)，省去 D、I、G 的 a 下标。在平方自由真样本上逐点 \(x_p=\log_n p\)，有：

* 真素层 \(F=1\)；
* 二素 \(x\le y\) 时 \(F=4xy\)；
* 三素 \(x\le y\le z\) 时，\(z\ge1/2\) 有 \(F=8xy\)，否则 \(F=2-4(x^2+y^2+z^2)\)，均为正；
* \(k\ge4\) 偶数全为 0；无论奇偶，\(k\ge4,\ \max x_i\ge1/2\) 也为 0；
* \(k=5\) 全部 \(F\le0\)。

前三条展开即得；偶 k 将子集与补集配对后对完整二次多项式作 k 次差，巨素时对余 \(k-1\) 枚作二次式的全差。为证五素符号，令 \(B_x=1_{[0,x_1]}*\cdots*1_{[0,x_k]}\) 为实轴卷积。由区间起点/终点容斥或逐次积分，对 \(k\ge3\)
\[
    D_k=8 B_x^{(k-3)}(1/2).
\]
每个居中区间指示是关于中心对称的单峰函数，卷积仍然如此（按水平集拆成居中区间，交叠长度随移距不增）。所以 \(B_x\) 在 \(1/2\) 取最大，\(k=5\) 的二阶导非正。**不**从中外推七素层符号。

由 (7) 置 \(y=1-2t\) 后的积分是
\(\int_0^1 2y((1+y)/(1-y))^zdy\)。特别
\[
 I_2=2,\qquad I_3=4\log2-\pi^2/6,\qquad
 I_5=3\zeta(3)-(2\pi^2/3)\log2+\pi^4/120 .                             \tag{9}
\]
第一项也由偶层总价 2 和高偶层零得到。后两项用 \(y=\tanh v\) 后分部，二、四阶对数矩分别为 \(8\log2,72\zeta(3)\)。具体为
\(8j(2j-1)!\sum_{n\ge1}(-1)^{n-1}/n^{2j-1}\) 于 \(j=1,2\)；j=1 可直接用 \(\int_0^\infty v\,\mathrm{sech}^2v\,dv=\log 2\)，j=2 可逐项绝对积分 \(\mathrm{sech}^2v\) 的指数级数。

对奇 \(k\ge3\)，取通常角频率的 Fourier 反演，居中后每个区间特征积分为 \(2\sin(tx_i/2)/t\)。乘 \((it)^{k-3}\)，变换 \(t\to2t\)，得
\[
 D_k(x)=\frac{(-1)^{(k-3)/2}2^{k+1}}{\pi}
          \int_0^\infty\prod_{j=1}^k\sin(tx_j)\,\frac{dt}{t^3}.
\]
积分在两端绝对收敛。记 \(A(s)=\int_0^\infty e^{-su}|\sin u|\,du/u\)，则
\[
 \int |D_k|\,d\nu_k
 \le \frac{2^{k+1}}{\pi k!}\int_0^\infty s A(s)^k\,ds.                 \tag{10}
\]
确实令 \(u_j=t x_j\)，有 \(dt\,dx/(t^3\prod x_j)=(\sum u_j)^{-2}\prod du_j/u_j\)，再用 \(r^{-2}=\int_0^\infty se^{-sr}ds\) 及 Tonelli。

估 (10)：\(s\ge1\) 时 \(A(s)\le1/s\)。在 1 处不取此粗价，而由 \(\int_0^\infty e^{-u}\sin u\,du/u=\pi/4\) 在各负半波翻正，取对应左端倒数后有
\[
 A(1)\le\pi/4+\frac1{\pi(e^\pi-1)}<.8 .
\]
其中 \(\int_0^\pi e^{-u}\sin u\,du=(1+e^{-\pi})/2\)。相同逐半波求和给
\[
 -A'(s)=\frac{\coth(\pi s/2)}{1+s^2}\le\frac2{\pi s},
\]
因为 \(\coth v\le 1/v+v/3\)（将 \((1+v^2/3)\sinh v-v\cosh v\) 按正幂展开）且 \(\pi^2<12\)。在 \(0<s\le1\)，用 \(.8+\frac2\pi\log(1/s)\) 上包 A。以 \(s=e^{-t}\) 代换后，把换元平移所给的 Gamma 积分补到 0，得
\[
 \int |D_k|\,d\nu_k
 \le \frac{e^{.8\pi}}\pi(2/\pi)^k+\frac{2^{k+1}}{\pi k!(k-2)}.
\]
逐项估值在这里不损真高尾，因 (1) 已支付统一换极限的成本。故
\[
 \begin{split}
 \sum_{k\ge7,\ {\rm odd}}\int |D_k|\,d\nu_k
 &\le \frac{e^{.8\pi}}\pi\frac{(2/\pi)^7}{1-(2/\pi)^2}
      +\frac{2^8}{5\pi\,7!}\frac1{1-4/(8\cdot9)}
       <.28346,\\
 0<\sum_{k\ge7,\ {\rm odd}} I_k
 &=1-I_3-I_5<.01516 .                                                    \tag{11}
 \end{split}
\]
第二行用 (8) 和 \(I_1=1\)。因此由 (6)、(1)、(11)，
\[
 \boxed{\quad \limsup_{X\to\infty}
       [1_{\omega(n)\ge7,\ {\rm odd}\ \omega(n)}(F)_+]
       < .4843 .\quad}                                                   \tag{12}
\]
用的是 \(3.243310(.28346+.01516)/2<.4843\)，而不是把普通积分等同真素积分。

## 5. 同一真素的两三素门

令 \(V\) 为 §4 的二、三素点值之和的真价，即
\[
 V=[\,1_{\mu^2(n)=1,\ \Omega(n)\in\{2,3\}} F(n)\,].
\]
全价 4 中，真素给 B，平方重复 \(o(1)\)，k=5 整层非正，高偶层零，高奇正部按 (12) 支付。于是
\[
          \liminf_{X\to\infty} (B+V)>3.5157,\qquad
          \liminf_{X\to\infty}V<3.5157\quad\Longrightarrow\quad
                            \limsup_{X\to\infty}B>0.                      \tag{13}
\]
普通价 \(I_2+I_3=3.12765465539\ldots\)。本稿**没有**证明 (13) 中 V 的所需上界。V 覆盖各素因子全部尺度，非只粗度 .265 以上的真三素，也不是已有的分段陈权；两边不能直接加减。尤其在 \(\log_X p_i>.265\) 的三素段上 \(F\le2/3\)，若接项目已得的该段裸价，只能算入 V 的这一个切片。

## 6. 仅用这些线性式的障碍

对每个 k 的开单纯形，把普通测度 \(\nu_k\) 乘 \(1+\lambda(-1)^k\)，其中 \(-1\le\lambda\le1\)；\(k=1\) 为单位点质量同样乘系数。由 (8)，**同一套测度同时实现所有 \(0<a\le1/2\) 的总量 \(2/a\)**，也满足逐固定层的 \(3.243310\) 上价及几何尾。这些只是对固定函数的积分；\(\nu_k\) 本身在小素端不是有限测度，不能设成概率分布。取 \(\lambda=1\) 时 B 的代值为 0、V 的代值为 4。故仅凭上述线性总量和逐层上界，不能证明 (13) 所需的真上界。它不是整数反例，也未声称保留其他轮次的所有联立约束。

运行 **py -3 -B riesz_check.py**（同目录读 odd_check.py 两个函数）。\(\pi\) 用 Machin 交错截断，\(\log2\) 用 \(2\operatorname{atanh}(1/3)\)，\((3/4)\zeta(3)=\sum_{n\ge1}(-1)^{n-1}/n^3\) 用 Euler 变换的 56 项；后者来自
\(n^{-3}=\tfrac12\int_0^1 x^{n-1}(\log x)^2dx\)，按 \(1/(1+x)\) 展开，余 \(\le2^{-56}\)。脚本用有理包络复核 (9)–(13) 价格。另用 \(X=2^{20}\) 的真两向位移素数行，将每枚素数的对数改为正整数 bit 长后完全可加延拓，逐行做整数符号核验，五素负行数分别为 1418、1430。这个有限部只查代数，不拿近似对数估真分布。
