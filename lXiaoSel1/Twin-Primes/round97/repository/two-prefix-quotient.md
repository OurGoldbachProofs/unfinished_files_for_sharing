# R97r-AN · 两个首素再合，原 AK 远族统一价 O(log T/L)

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者核）。** 原 [AK](paired-quotient.md) 29151F7F 的整套可配记录，原 \(f,R,C^*,Y=e^{L^\kappa},D=\sqrt X e^{L^\beta},X<n\le2X\)，方自由粗 n、固定 \(h=\pm2\) 各自、真 \(P(n+h)\)、\(H=\mathfrak S_2X/L^2\)。这里 \(\kappa,\beta<1\) 固定；令 \(Y<T\le X^{1/4}\) 可随 X 变，\(g_T=\log T/L\)。**同 AK 支撑，不与 AI/AJ/AK 合计**。用第二小真素把其中一些两件组合成四件，绝对值再向外移一次；不声称 AK 每个两件绝对价本身达到新式。

\[
 \boxed{\ \left|\frac1H\sum_{\mathrm{AK\ matched\ original\ records}} C^*(q)P(qm+h)\right|
                                \ll_f g_T .\ }                   \tag{1}
\]
对固定 \(T=e^{L^\chi}\) 去 AK 的 \(\log L\) 损；更重要 \(T=X^{1/\log L}\) 时 \(O(1/\log L)=o(1)\) ，不另用平滑数截尾或改变原门。余样本仍正好为 AK §3 的三支，尤其真实未配顶端 \(p\mid q,\ p\nmid m,\ T/p<m\le T\) 一项不动。

## 1. 同一真 n 上的两见证

若 \(p=P^-(n)\le T\)，n 必合。两素 \(n=p r\) 时 \(r\ge X/p\gg X^{3/4}\)，故 AK 只有 \(m=1,p\)；素 q=r 的权可补 0，两件真非负量恰 \(2G(\log_X p)^2\ll_f(\log p/L)^2\)。固定 p 对真 \(r,\ pr+h\) 的两根上筛 \(\ll X/(pL^2)\)，Mertens 给 \(O(Hg_T^2)\)。

以下 n 至少三素，第二小真素记 \(\rho\)，最大真素 r 与 p,\(\rho\) 都不同。AK 的 \(m_0\mid n/p,\ m_0\le T/p\) 按是否有 \(\rho\) 写为 \(a\) 或 \(\rho a\)，\(a\mid n/(p\rho)\)。若 \(a\le T/(p\rho)\)，两种都在：四个原商 \(m=a,pa,\rho a,p\rho a\) 均属同一 n。令 \(B=n/(p\rho a)\)，全 q≥ \(X/T>D\)；B 真素的零权可补。整四件的有号和恰为
\[
             \mu(p\rho B)\sum_{u\mid B}R(p\rho u)^2.
\]
若 \(T/(p\rho)<a\le T/p\)，只保 \(m=a,pa\)，另一种 \(m_0=\rho a\) 超门。以 \(B=n/(p\rho a)\)，这两件之和恰为
\[
             \mu(p\rho B)\sum_{u\mid\rho B}R(pu)^2 .
\]
这是 AK 的**内重分组**，符号按实际 q 基数，不写成未知 n 奇偶；p、\(\rho\) 都只依赖 n，所有项同一个 \(P(n+h)\)。m=1 若 \(p\rho\le T\) 在四件内，否则在后一个两件内，无遗漏。

## 2. 两根费、倾斜与四件价

沿 [AJ §2](prefix-quotient.md)：r 实际属于 a 或 B 中一边，固定其余乘积 \(C=n/r\)；筛真 \(r,Cr+h\)，按 \(r\in(X^{v/2},X^v]\) 给 \(X/(C(vL)^2)\)。\(C>X^{1-v}\) 尽可插 \(C^{1/(vL)}e^{1-1/v}\) 到普通正调和包，各因子 \(\le X^v\)，每个 Euler 倾斜的比为 \(O(1)\) 且 \(\sum_v v^{-2}e^{1-1/v}<\infty\)。最大 r **无需 \(>T\)**；分清它是哪一边后仍在真正 r 轴上完成。若 r 落在 B，B 的 Fourier 因子最多 5；在 a 时核不含 r。

四件价由 Fourier 后有 \(M_t(p)M_t(\rho)\)。余两边所有素 \(>\rho\)，a 一边 \(\le T\)，B 一边至多 X（剥 r 后同样），其 Euler 调和分别 \(\ll\log T/\log\rho,\ (L/\log\rho)(2+|t|)^C\)；去整积只在真根计数之后。于是（略去可积的固定频率因子）
\[
 \sum_{\rho\le T}\sum_{p<\rho}
 \frac{M_t(p)M_t(\rho)}{p\rho}\frac{L\log T}{(\log\rho)^2}
 \ll t^4\frac{\log T}{L^3}
           \sum_{\rho\le T}\frac1\rho\sum_{p<\rho}\frac{(\log p)^2}{p}
 \ll t^4 g_T^3 .
\]
所有 p,\(\rho\) 皆真素且实际本有大于 Y；上包可放宽。真 \(H\) 归一后的整四件已付。

## 3. 仅剩两件的薄商窗，按 r 所在的腿取调和

此时 a 的实际窗是 \((U/\rho,U]\)，\(U=T/p\)，所有 a 与 B 的素均 \(>\rho\)，\(\rho\) 自身核因子 \(1+M_t(\rho)\le5\)。

* **r 在 B。** a 保同一薄窗，粗倒数价 \(O(1)\)。若 \(U\le\rho^2\)，直接 Euler（含 a=1）；否则其下端 \(\ge\sqrt U\)，插 \(\sum_{p'\mid a}\log p'/(\tfrac12\log U)\ge1\)，余乘积固定后，被标 \(p'\) 的 log 窗仍至多 \(\log\rho\)。其 \(\sum\log p'/p'\ll1+\log\rho\)，余 Euler \(\ll\log U/\log\rho\)，抵消。倾斜时逐标的 \(p'^{1/(vL)}\le e\)，其余 Euler 同样只增固定常数。B' 另一腿至多 \((L/\log\rho)(2+|t|)^C\)。
* **r 在 a。** 不能在删 r 后还说 \(a/r\) 处于原薄窗。写 \(a=r a'\)。由原同一 \(n=p\rho a B\) 与 \(T/(p\rho)<a\le T/p\) 真推出
\[
                       X/(T\rho)< B<2X/T .
\]
此时 \(\rho<r\le a\le T/p\)，故 B 下端 \(\ge X/T^2\ge\sqrt X\)，B 有可用的 \(\log B\ge L/2\)。薄窗转到 B（ratio \(2\rho\)），用上一条的 log 标记，分母这次是 \(L/2\)，而其余乘积 Euler 是 \((L/\log\rho)(2+|t|)^C\)，仍报 \(O((2+|t|)^C)\)。B 的标因子 \(1+M_t(p')\le5\) 无害。a' 则至多 \(\log T/\log\rho\le L/\log\rho\)；先作真两根上包再放宽，不要求 r 独立于 a。

所以这批两件的价（省略 Schwartz 可积幂）至多
\[
 \sum_{Y<p\le T}\frac{M_t(p)}p\sum_{\rho>p}\frac1\rho\frac{L}{\log\rho}
 \ll \frac{t^2}L\sum_{p\le T}\frac{\log p}{p}
 \ll t^2 g_T ,
\]
用真素 \(\sum_{\rho>p}1/(\rho\log\rho)\ll1/\log p\)。三支均经同一真实上筛，\(\nu(t)\) Schwartz 积分、g_T≤1/4 得 (1)。已合 AK 只能扣一次；既不能由此估单独 m=1，也没有给未配顶端、另侧同真余商或孪生充分门新的上界。
