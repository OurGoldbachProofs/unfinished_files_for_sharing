# R91 LD16 · 真移位素数对广义 von Mangoldt 权：半线指数误差与增长相图

**本文范围。** 只用一端真素，保留全部整数、全部重素；两种 \(h=2,-2\) 各自成立。固定阶的误差是上极限，不是 \(o(1)\)；增长阶虽然有绝对渐近，却不能反推出第 1 阶。这里是 [LD14](../../round90/long-divisors/linear.md) 一次权与 [LD15](crossing.md) 短距穿越的一个应用；只比较已查的公式，不声称首创或最优。

## 1. 目标及主式

记 \(I=(X,2X]\), \(L=\log X,\ell=\log L,\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)，
\([f]=(\mathfrak S X/L^2)^{-1}\sum_{n\in I} f(n)1_{n+h\in\mathbb P}\)。对整数 \(k\ge2\) 定义
\[
 \Lambda_k(n)=\sum_{d\mid n}\mu(d)\log^k(n/d),\quad
 C_k(n)=\Lambda_k(n)/\log^k n,\qquad
 M(s)=\prod_{p>2}(1-p^{-s}/(p-1))\quad(s>0).
\]
在 n 的各不同素因子 p 上置概率 \(\log_n p\)，剩余概率给空位。k 次独立抽样命中每个素因子至少一次的概率恰为 \(C_k(n)\)：按未中子集作容斥。所以 \(0\le C_k\le1\)，\(\omega(n)>k\) 时为 0，素数时为 1。没有把 \(\omega\) 当成计重的 \(\Omega\)。

**固定阶。** 有绝对常数 C，使
\[
 \boxed{\quad\sup_{k\in\mathbb Z,\ k\ge2} 2^k
            \limsup_{X\to\infty}|[C_k]-k|\le C.\quad}                 \tag{1}
\]
同样成立于把左方中 \([C_k]\) 换成
\[
 \frac1{\mathfrak S x(\log x)^{k-1}}\sum_{3\le n\le x}
      \Lambda_k(n)\Lambda(n+h) .
\]
以上极限次序不能直接倒置；如改成**相对**误差须除以 k。

**移动阶。** 对任一 \(0<\beta<3/2-\sqrt2\) 和所有 \(k\ge2\) 同时（包括 \(k\gg L\)），在原 dyad 内有
\[
 \boxed{[C_k]=\frac L{\mathfrak S}M(k/L)
       +O_\beta\big(\min(k/L,1)+k^{1-\beta}2^{-k}\big).}                \tag{2}
\]
特别对于任意 \(k=k(X)\to\infty\)，
\[
 \begin{array}{lll}
 [C_k]-k=o(1)&\Longleftrightarrow& k=o(\sqrt L),\\
 [C_k]/k\to1&\Longleftrightarrow& k=o(L).
 \end{array}                                                         \tag{3}
\]
定义
\[
 \mathfrak b=-\gamma-\log 2+\sum_{p>2}\frac{\log p}{(p-2)(p-1)}
 \in(-.412,-.409).
\]
若 \(k/\sqrt L\to t\in(0,\infty)\)，则 \([C_k]-k\to\mathfrak b t^2\)；若 \(k/L\to t\in(0,\infty)\)，则 \([C_k]/L\to M(t)/\mathfrak S<t\)。若 \(k/L\to\infty\)，则 \([C_k]/L\to1/\mathfrak S\)，即渐近全收另一端真素。上述转折是归一 \(C_k=\Lambda_k/\log^k n\) 下的陈述，**没有**对移动 k 把逐 n 的 \(\log^k n\) 随意换为 \(L^k\)。

## 2. 固定阶的指数

写 \(R_a(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+\)。逐个正部积分得精确恒等式
\[
       C_k=k(k-1)\int_0^1(1-a)^{k-2}R_a\,da .                        \tag{4}
\]
[LD14 §§2–4](../../round90/long-divisors/linear.md) 还直接给出
\[
                 [|R_a|]\ll\min(a,1-a)^{-1/2},\qquad 0<a<1.          \tag{5}
\]
说明常数：在该稿证 \(R_a\) 而未除以 a 时，不需对 a 求差。用其 (2) 的固定 \(z=1<z_1<3/(2\sqrt2)\)。素数、截断例外、小频和 \(t>L^5\) 皆用与 a 无关的上界。对中频两支，唯一用到离边界距离的是 (7) 分部一次的 \(1/|b_\sigma|\)，至多 \(1/(2\min(a,1-a))\)；(8) 中主项与导数项各只受该因子一次，(9) 开方，级数一致收敛。这是 (5)，没有将带 \(1/a\) 的末结论作无条件外推。

对每个固定 \(0<a\le1/2\)，LD14 §5 给 \([R_a]\to1\)。对 \(1/2<a\le1/2+10^{-6}\)，LD15 (1) 给
\(\limsup_X |[R_a]-1|\ll a-1/2\)；对更大的 a 用 (5)。故全右半段上极限均 \(\ll(a-1/2)(1-a)^{-1/2}\)，此处含可能很大的**绝对**常数。对 (4) 减同核常数 1 的积分 k，由 (5) 先固定 k 再取上极限，得
\[
 \begin{split}
 \limsup_X|[C_k]-k|
 &\ll k(k-1)\int_{1/2}^1(1-a)^{k-5/2}(a-1/2)\,da\\
 &=\frac{k(k-1)2^{1/2-k}}{(k-3/2)(k-1/2)}\ll2^{-k}.
 \end{split}
\]
故 (1) 成立。LD15 的 \(O(a-1/2)\) 有号控制使这里**没有 k 或 \(\log k\) 损失**；并未假定 Maynard 的 \(X_0\) 对变化的 a 一致。

转至 \(3\le n\le x\) 时，先固定 k。单 dyad 内真素的两种对数归一差相对 \(O_k(1/L)\)，因 \(C_k\ge0\) 且 (1) 给总价有界，折回只损 \(o_k(1)\)；\(\Lambda(n+h)\) 的非素幂合数共 \(O(\sqrt X L)\) 行，每行 \(O_k(L^{k+1})\)。最后按 \(x/2^j<n\le x/2^{j-1}\) 合计，权 \(2^{-j}(\log(x/2^j)/\log x)^{k-1}\) 总和趋 1；低于固定阈值的项整体可忽略。(1) 的同一常数可用。

## 3. 同时对所有 k：左侧不把一阶矩作常数近似

以下 X 充分大。取 \(A=1/2-C_0\ell/L\)，\(C_0\) 固定充分大，记 \(Q=1-A\)。将 (4) 左段 \(a\le A\) 合成每模一个权：
\[
 q_k(x)=
 \begin{cases}(1-x)^k-Q^k-kQ^{k-1}(A-x),&0\le x\le A,\\
               0,&x>A.
 \end{cases}
\]
\(0\le q_k\le1\)，\(q'_k(x)=-k((1-x)^{k-1}-Q^{k-1})\) 在有效域，且 \(x|q'_k(x)|\le1\)，对 k 再大仍成立。所以 \(|\partial_t q_k(\log_t d)|\le1/(t\log t)\) 一致。只涉及 \(d\le(2X)^A\)。按 [LD1 §2](../../round86/long-divisors/ledger.md) 所用经典 BV 及分部求和，真素端先固定 \(d\) 在共同端点 \(t+h\) 取累加，再按绝对误差总和积分，所有 k 的左段值为
\[
 \frac{L^2}{\mathfrak S X}\int_X^{2X}
       \sum_{2\nmid d}\frac{\mu(d)}{\phi(d)}
                      q_k(\log_t d)\frac{dt}{\log(t+h)}
       +O(L^{-3}).                                                     \tag{6}
\]
偶模不贡献；PNT 替换共同主项时 \(\sum_{d\le 2X}1/\phi(d)\ll L\)。这里用的 BV 只在下侧，并没有按逐模的移位重新选择余类。

令 \(U(v)=\sum_{d\le e^v,2\nmid d}\mu(d)/\phi(d)\)。由 LD1 (3) 的证明，
\(U(v)\ll_B(1+v)^{-B}\) 任意固定 B，\(\int_0^\infty U(v)dv=\mathfrak S\)；且 \(M(s)=s\int_0^\infty U(v)e^{-sv}dv\)。写 \(l=\log t,\ s=k/l\)。从 \(0^-\) 处分部（包括 d=1），(6) 内和为
\[
 s\int_0^{Al}U(v)\big((1-v/l)^{k-1}-Q^{k-1}\big)dv
   =M(s)-s\mathfrak S Q^{k-1}
      +O\big(l^{-1}\min(s,1/s)+L^{-6}\big).                          \tag{7}
\]
证：对 \(0\le x\le A\)，
\[
 |(1-x)^{k-1}-e^{-kx}|\le C (x+kx^2)e^{-kx/2}
                 \ll x e^{-kx/4},
\]
由对数差上界及中值定理。于是误差 \(\ll s l^{-1}\int|U(v)|v e^{-sv/4}dv\ll l^{-1}\min(s,1/s)\)。其余尾乘 \(sQ^{k-1}\) 或 \(s e^{-sAl}\) 一致有界。任意 s 有 \(|M(s)|+|sM'(s)|\ll\min(s,1)\)，由积分对 \(s\le1\) 用任意矩、对 \(s>1\) 用 U 有界即可。故 (6) 等于
\[
       \frac L{\mathfrak S} M(k/L)-kQ^{k-1}
                    +O\big(\min(k/L,1)\big).
\]
特别斜率端点交给右端恢复，不能再单独多计一次 k。

在 (4) 余下 \(A<a<1\) 抽出常数 1，恰还 \(k Q^{k-1}\)。对 \(A<a\le3/4\)，LD14 §5 在 A 有 \(O(L^{-1})\) 误差（离 BV 安全线仍留充分余量），再用 (1) 中 \(R_a\) 的 Hölder 界，得 \(|[R_a]-1|\ll_\beta L^{-1}+(a-A)^\beta\)。对 \(a>3/4\) 用 (5)。因此总偏移
\[
 \ll_\beta L^{-1} kQ^{k-1}+
        k^{1-\beta} Q^{k-1+\beta}+k^2 4^{-k}
 \ll_\beta \min(k/L,1)+k^{1-\beta}2^{-k}.
\]
中项由 Beta 积分或 \((1-t)^{k-2}\le e^{-(k-2)t}\) 给出，\(k=2\) 直接估；末不等式在 \(k\le10\ell\) 用 \((2Q)^k=O(1)\)，其上用 \(Q\le.51\)。得 (2)。

## 4. 二阶项及严格转折

对实 \(s>0\) 写
\[
 M(s)=\frac{G(s)}{\zeta(1+s)},\qquad
 G(s)=(1-2^{-1-s})^{-1}
       \prod_{p>2}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}} .
\]
G 在零附近解析（素数项偏离 1 为 \(O(p^{-2-\Re s})\)），且 \(G(0)=\mathfrak S\)。故
\[
        M(s)=\mathfrak S s(1+\mathfrak b s+O(s^2)).
\]
还需要排除中间 s 意外相等。令 \(D=\sum_{p>2}\log p/((p-2)(p-1))<.861\)，见下方脚本。对所有 \(s\ge0\) 有
\[
 \frac{G'(s)}{G(s)}
 =-\frac{\log2}{2^{1+s}-1}
  +\sum_{p>2}\frac{p^s\log p}{((p-1)p^s-1)(p^{1+s}-1)}
 \le 3^{-s}(D-.9\log2)<.25 .
\]
这里 \(3^s\ge (2^s)^{3/2}\)，而 \(t^{3/2}/(2t-1)\) 在 \(t\ge1\) 上最小为 \((3/2)^{3/2}/2>.9\)。当 \(0<s\le1\)，凸函数 \(t^{-1-s}\) 的梯形上和给 \(\zeta(1+s)\ge s^{-1}+1/2\)，同时 \(\log(1+s/2)\ge s/3\)，故 \(M(s)<\mathfrak S s\)。当 \(s\ge1\) 用 \(M(s)\le1<\mathfrak S\)，后一严格号由 \(\prod_{j=2}^\infty(1-j^{-2})=1/2\) 及素数积只取真子集。又 \(M(s)\to1\) 当 \(s\to\infty\)。

代回 (2)，若 \(k\to\infty,\ k=o(L)\)，
\[
     [C_k]-k=\mathfrak b\,k^2/L+
            O_\beta(k^3/L^2+k/L+k^{1-\beta}2^{-k}).
\]
若 \(k/\sqrt L\) 不趋零，从其离零的一支再取 \(k/L\to t\in[0,\infty]\)；\(t=0\) 用 \(\mathfrak b<0\)，\(t>0\) 用严格不等式或饱和，绝对偏移均不趋零。相对版同理。得 (3)。

## 5. 来源边界及复验

* [Bombieri, *On twin almost primes*, Acta Arith. 28 (1975), pp.177–193](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/28/2/100668/on-twin-almost-primes)，[可读版 §5](https://matwbn.icm.edu.pl/ksiazki/aa/aa28/aa2828.pdf#page=15) 中原计算 \(k^2\beta+2^{-k}\beta^{-2}\) 选择 \(\beta=k^{-2/3}2^{-k/3}\)。该文有同卷 pp.457–461 勘误，故不把 OCR 的 (1.4) 当作原始精确排版或勘误后最强版本。本文推导不依赖该文。
* [Friedlander–Iwaniec (1978), pp.720–724，例1、定理2及 Remarks II](https://www.numdam.org/item/ASNSP_1978_4_5_4_719_0.pdf#page=5) 有更广的一般序列和多卷积，例 1 仅一个 \(\Lambda_k\) 的标量特化取 \(\theta<1/2\)，显示误差有 \((1-\theta)^{k/4}\) 乘 k 的固定幂，移动阶另有 \(\log X>k^{ck}\) 限制。这里只处理上述真样本，不推广至一般序列。[Ford (2005), pp.1664–1665](https://ford126.web.illinois.edu/wwwpapers/asymsieve.pdf#page=2) 说明单靠给定固定分布级的一般筛公理，不能自动得到每个固定阶的等价式。本文不把这种反例当作真移位反例。
* 有限验算：同目录 py -3 -B coupon_check.py，验证有理标记上的命中解释、(4) 的截断、左右斜率价抵消、两方向含重素样本以及 \(\mathfrak b\) 和 D 的有理夹逼。不从有限样本推断真误差常数或双素下界。
