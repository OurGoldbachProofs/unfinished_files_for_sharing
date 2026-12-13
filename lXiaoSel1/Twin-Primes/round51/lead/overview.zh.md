# R51｜普通奇数乘数的双向计数：扩大尺度，允许两侧指定剩余类

**本地纸面候选结论。** [主稿](wide.md)（SHA-256 前八位 8F019605）经三份非作者审读，仍基于对 [Hughes v1](https://arxiv.org/html/2612.15815v1) 的证明改写，不是直接引用原文定理，也不是独立同行评议或机器验证。**没有证明孪生素数。**

## 核心变化

记 \(L=\log Z,\ell=\log L\)。[上一轮](../../round50/lead/overview.zh.md) 只处理 \(\exp(L^{.01})\le D\le\exp(L^{.03})\)。现在只要求
\[
 \log D/\ell\to\infty,\qquad \log D\le C\sqrt{L\ell}.
\]
C 是任意预先固定的正数；下端允许比任一固定对数幂都大，但超出速度任意慢。比如 \(\exp(\sqrt{\log Z})\) 在内，固定的 \((\log Z)^{1000}\) 不在内。

在 \((D,2D]\) 任一长至少 \(D/L^b\) 的区间中，可再给乘数 d 指定一个与奇性相容的模 \(m\le L^\tau\) 的剩余类。这个类中的奇数 d 除了比例趋零的例外以外，**每个 d 同时**对 \(h=2,-2\)、模 \(Q\le L^\tau\) 的全部合法类 r 及长至少 \(Z/L^\beta\) 的全部子区间 \((U,V]\subset (Z,2Z]\) 满足
\[
 \#\{q\text{ 为素数}:q\equiv r\bmod Q,\ U<dq\le V,\ dq+h\text{ 为素数}\}
 =(1+O(L^{-A}))\frac{\mathfrak S(dQ)}{\varphi(Q)}
 \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+h)}.
\]
这里 \((r,Q)=(dr+h,Q)=1\)；\(\mathfrak S(n)=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,\ p\mid n}(p-1)/(p-2)\)。\(b,\beta,\tau,A\ge0\) 都预先固定。误差精度只针对通过的行，不是例外比例的速率。两个方向允许不同 q；不能指定 d，尤其不能代入 1。被计数的 \(dq\) 本身是合数。

## 核查入口

- [wide §§2–4](wide.md)：按素因子大小使用长短不同的标签列表，冻结一部分遗漏标签，以 [R48 共用斜率网](../../round48/lead/slope-net.md) 控制路径开销。局部化代价依赖 C，但每个固定 C 只需固定对数精度。
- [下端因子覆盖](../correlation/factor-range.md) 与 [乘数剩余类](../correlation/progression-cover.md)：用分段筛处理增长很慢的下端，条件化处理非单位类。wide §5 传入的小素部额度为 \(c=1/(2M_0)\)，不是 [R50 有限覆盖](../../round50/correlation/finite-cover.md) 中单次试验的区间比。
- [wide §5](wide.md)：局部修正 \(\mathfrak S(dQ)/\varphi(Q)\) 含两侧所有相关奇素因子；模型主项用素数进程平均定理恢复。一个共同例外集足以处理所有 q 侧的测试。

旁支：[近半尺度的乘数与伙伴](../correlation/harmonic-growth.md) 及 [上端增量](../correlation/harmonic-endpoint.md)。对任意固定 \(0<c'<1/2\)，可在 \(Z^{c'}<a<Z^{1-c'}\) 选出许多平方自由乘数，正负两方向各有大量真素数伙伴。选出族的倒数和与 \(\sqrt{L\ell}\) 之比可趋于无穷；这里先固定 C 再取极限，并不给出额外速度。
