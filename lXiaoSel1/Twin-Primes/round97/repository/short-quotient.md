# R97r-AI · 原远项的短商整族，含 m=1

**RIGOROUS_PARTIAL_RESULT（纸证；未换门、未跑 Lean）。** 仍是 [R97y](../lead/deconvolve.md) / [R97z.2](../lead/bilateral.md) 的原 \(f,R,C^*\)，\(X<n\le2X\)、原 \(Y=e^{L^\kappa}\)（原 \(\kappa<1/3\)，以下其实只需 \(\kappa<1\)）、\(\mu^2(n)=1\)、真 \(P(n+h)\)、固定 \(h=\pm2\) 各自、\(H=\mathfrak S_2 X/L^2\)。这里不用近根级别或 Hughes，不再从已付的近根带扣同一批记录。是保 **m=1** 的远子族消去，不是说所有 m=1 消失。

## 1. 同一真实整数上的完整短商，原门都保留

固定 \(\kappa<\chi<1\)，\(T=e^{L^\chi}\)。对原方自由 n 写
\[
 A=A_T(n)=\prod_{\substack{p\mid n\\p\le T}}p,\qquad B=n/A .
\]
注意 A 是实际小部、**含全部 <=T 的素**，不只挑一段；因 n 方自由无重指数问题。只取 \(1<A\le T\)，统计同一 n 的所有原记录 \(n=qm,\ m\le T\)。这时 \(m\le T\) 当且仅当 \(m\mid A\)，从而
\[
                   (q,m)=(Bd,A/d),\qquad d\mid A .
\]
\(q\ge n/T>X/T>D\) 对任何原定的 \(D=\sqrt X e^{L^\beta}\) 和固定 \(\beta<1\) 皆成立。\(d=A\) 正是 **原 m=1 的合数 q=n**，从未丢。若 B 为真素，唯一的非合 q 是 \(d=1,\ q=B\)；它也 \(>X/T>X^{.48}\)，故 \(C^*(B)=0\) 精确，可无害补回作代数。\(B=1\) 与 \(A\le T<X\) 矛盾。所有记录仍同一个 n 及同一个真 \(P(n+h)\)。

原定义 \(C^*(q)=\mu(q)(\sum_{u\mid q}R(u)^2-2)\)，按 \(u=bt,\ b\mid B,\ t\mid d\)：
\[
 \boxed{\quad
 \sum_{d\mid A} C^*(Bd)=\mu(BA)\sum_{b\mid B}R(bA)^2,\qquad A>1.
 \quad}                                                         \tag{1}
\]
确实 \(\sum_{d\mid A}\mu(d)=0\)，全族的 \(-2\) 去掉；对每个 \(t\mid A\)，\(\sum_{t\mid d\mid A}\mu(d)=1_{t=A}\mu(A)\)。这是**先收同一 n 的原符号**；没有对 m=1 自身强行取绝对或用另一 n 抵一笔。无仿射假设、无需避 f 的结点。

## 2. 真两根筛与普通 Euler：不需“无中层”或固定大素指数

任取固定整数 \(j\ge1\)，在上述完整子族并加 \(\omega(A)\ge j\)，有
\[
 \boxed{\quad
 \frac1H\sum_{\substack{X<n\le2X,\ {\rm original\ rough,\ squarefree}\\
                        1<A_T(n)\le T,\ \omega(A_T(n))\ge j}}
   P(n+h)\left|\sum_{\substack{qm=n,\ m\le T\\q>D,\ q\ {\rm composite}}} C^*(q)\right|
      \ll_{j,f,\kappa,\chi}
               (\log L)^2\,L^{-(2j-1)(1-\chi)}
      =o(1).
 \quad}                                                         \tag{2}
\]
绝对值只放在**已经合并的一整个原短商族**外。结论也覆盖 B 有中等因子甚至仅一枚素的行。

先处理最大素小的 n。取 \(Z=X^{1/(C_0\log L)}\) 其中 \(C_0\) 固定且随 j 先取得足够大（例如 \(1000+10j\)），则 \(T<Z\) 对足够大 X。设 \(a=1/\log Z\)：
\[
 \#\{n\le2X:P^+(n)\le Z\}
 \le (2X)^{1-a}\prod_{p\le Z}(1-p^{-1+a})^{-1}
 \ll X L^{-C_0+O(1)}.
\]
因 \(p^a\le e\)、高次局部一致可和，乘积的 log \(\ll\sum_{p\le Z}1/p+1=O(\log L)\)。这一步只数整数支持。全族绝对权最多 \(O_f(\tau_2(n)^4)\)，用 Cauchy 和固定 \(\tau_2^8\) 矩即任取本式所需 log 省（可增大 \(C_0\)）；未声称实际平滑数上真素分布。

余下取唯一 \(r=P^+(n)>Z>T\)，写 \(B=rB'\)。固定 \(C=AB'\) 后若有行，则 \(N=X/C>Z/2\)。在 \(N<r\le2N\) 上保两条真素 \(r,\ Cr+h\)。对奇 \(p\nmid C\) 为两异根，\(p\mid C\) 为一根，p=2 一根；后者局部校正
\(\prod_{p\mid C,p>2}(p-1)/(p-2)\le \exp(O(L/Y))\) **一致**。故标准两线性式初等上筛（同 [R97m §2](../lead/moment.md)），取筛深 \(N^{1/1024}\)，给
\[
            \#\{r\sim N:\ r,\ Cr+h\ {\rm prime}\}
                \ll \frac{X}{C(\log N)^2}
                \ll_{C_0}\frac{X(\log L)^2}{CL^2}.
\]
这里 \(r\) 只需 \(>Z=X^{o(1)}\)，无固定 \(\delta\) 要求。选择最大素后才放宽 r 的上筛支持；没有在每条真实整数上叠多个选择。

沿 [R97y (5)](../lead/deconvolve.md) 令 \(d\nu(t)=|\widehat f(t)|dt\)、\(M_t(p)=\min(4,4\pi^2t^2(\log_Xp)^2)\)。由平方自由 Fourier 乘积及 Cauchy，再在 \(b\mid B\) 合并，可逐点界
\[
 \sum_{b\mid B}R(bA)^2
 \ll_f \int \prod_{p\mid A}M_t(p)
                  \prod_{p\mid B}(1+M_t(p))\,d\nu(t).
\]
最大的真 r 因子至多 5，可在固定 \(A,B'\) 的计数之前移出。此后才在正调和上包中放宽 \(A\le T\)、整积、B' 的因子个数等条件。沿原 Fourier 估计
\(\sum_{p\le2X} M_t(p)/p\ll \log(2+|t|)\)，同时
\(\sum_{Y<p\le T}M_t(p)/p\ll t^2L^{2\chi-2}\)
（log 加权 Mertens）。于是
\[
 \begin{split}
 \sum_{\substack{A\ {\rm sf},\ \omega(A)\ge j\\p\mid A\Rightarrow Y<p\le T}}
      \frac{\prod_{p\mid A}M_t(p)}A
 &\ll_j L^{-2j(1-\chi)}\,|t|^{2j}(2+|t|)^{C},\\
 \sum_{\substack{B'\ {\rm sf}\\p\mid B'\Rightarrow T<p\le2X}}
       \frac{\prod_{p\mid B'}(1+M_t(p))}{B'}
 &\ll L^{1-\chi}(2+|t|)^C .
 \end{split}
\]
首式是非负 Euler 尾 \(\sum_{k\ge j} S^k/k!\le (S^j/j!)e^S\)，素域理解为所有 \(p\mid A\) 都在 \((Y,T]\)。另式直接 \(\sum_{T<p\le2X}1/p=(1-\chi)\log L+O(1)\)。对 Schwartz 的 \(\nu\) 积分得 (2)。这不是先把 true n 的小素当独立；独立性只用于支付**真上筛以后**的无约束普通倒数总包。

## 3. 净账的 A=1 留项与首个真未知

\(A=1\) 时原短商只有 \(m=1\)，若 n 是合数就必须保留 \(C^*(n)P(n+h)\)。例如 \(n=p r\) 真两素时 \(r>\sqrt X\)，逐点
\[
                        C^*(n)=2(1-f(\log_X p))^2\ge0 .
\]
所以 (2) 不拿掉这个原正半素层；它还在原 M 的上包账中。不给它再领“全族抵消”。\(m>T\) 的原记录完全不动。

\(A>T\) 时 \(m\le T\) 只取 \(A\) 的部分除数。设 \(J_T(u)=\sum_{m\mid u,m\le T}\mu(m)\)，则精确剩
\[
 \mu(BA)\left\{\sum_{b\mid B}\sum_{t\mid A}R(bt)^2J_T(A/t)-2J_T(A)\right\}. \tag{3}
\]
不能把 \(J_T\) 在临界区当作 \(1_{u=1}\)。比如 A 恰 3 枚真小素，都在 \((T^{1/2},T]\)，则允许 m 恰为 1 或其中**一枚**；不允许两枚积。固定 B=pr，\(v_p\in(.23,.24]\)，r 为另一枚大素，n 保持 \(X<n\le2X\)（r 指数近 \(1-v_p\)）。以 \(R(be)=O_f(L^{\chi-1})\) 对 \(e>1\) 用一枚微素配对，最多 5 枚素，得这四项原和
\[
            2C^*(B)+O_f(L^{2\chi-2}),\qquad C^*(B)=2G(v_p)^2>c_f>0
\]
（B 的第二枚 \(>.48\)）。两枚同带 A 则给 \(-C^*(B)+O_f(L^{2\chi-2})\)。这些是**真整数形状若命中原真素轴时**的逐点价格，不是已证真命中下界。各小素带的谐质量 \(\asymp1\)，真两根上包只给 \(O(H)\)，不能再把其中三枚正族称 \(o(H)\)。若要把 (2) 推到不完整段，第一缺口是对**真固定 \(h\)**、宏素真核和 \(J_T\) 的有号联合价（或同原支撑下真正强于旧上筛的有向上包）；只知道无号小部、把剩余正负族分开，或者重用半点截止，均不补 (3)。
