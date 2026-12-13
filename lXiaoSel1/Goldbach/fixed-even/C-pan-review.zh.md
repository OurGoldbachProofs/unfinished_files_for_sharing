# C　大除数有符号分解和逐模负部的独立复核

核对 [C-complete-pan.zh.md](C-complete-pan.zh.md) 冻结稿，SHA-256 为 `1B6D5A02FE1ABD3678ED6ADC76F8813F663A026A63050F83ED537FFA8B7AC47B`。引用的[乘积 BV](C-conditioned-rows.zh.md) 对应 `483C9003100629EC1A466629B92702013FF0E6AE8E3415F92B591946C27591DE`。只核稿件自己的推导。潘文提供拆分思路，不承担这里任何一个新权的估计。

**结论。** 两条化归、固定截点的条件推论、沿 \(2^k\) 的逐模负部排除均成立。原稿式 (2) 仍然是未证的有符号下界。下文用独立的整数筛回算最后一步，可把负部除以 \(U\) 的下界提高到常数倍 \(\log\log N\)。正部有同样的下界，两者之差只知 \(O(U)\)。

## 1　权与单模数

沿用原稿的 \(T_0=N^{1/10}, L=\log N, Q=\sqrt N/L^B, I=[N/4,3N/4], H=N/2, U=H\mathfrak S_N/L^2\)。固定 \(0<\eta<1/10\)。坐标用 \(\log p/\log a\)，逐个 \(a\) 归一。截点是 \(p\ge a^\eta\)。两、三阶均取平方自由整数，按素因子升序，无额外阶乘。三阶 \(0\le(1-2w)_+\le u\) 使 \(6uv\le c_3\le8uv\le8/9\)，二阶 \(0<c_2\le1\)。由此 \(\lambda=\mu*\psi\) 有 \(|\lambda|\le\tau\)，且 \(1*\lambda=\psi\) 逐整数精确成立。卷积中 \(m\) 与 \(a\) 可以有公因子。

令 \(F(Z)=\sum_{a\le Z}\psi(a)/a\)。按乘积 BV 稿第 2、3 节的上下矩形夹逼，区间可取 \([T_0,Z]\) 上每个二进段与两端的交段。每因子至少 \(N^{\eta/10}\)，排序、截点与乘积边界上的薄带计数均有任意固定对数幂节省。每段用 \(1+L^{-K}\) 的乘法网格，上下权之差为 \(O_\eta(L^{-K})\) 倍相应尺度。先取 \(K\) 后取素数定理的节省，覆盖 \(O(L)\) 段。主项的连续微元是
\[
 \frac{\log a}{aL}\,C_\eta\,\frac{da}{\log a}\,d\nu.
\]
所以 \(F(Z)=s_\eta\log_+(Z/T_0)/L+O_{D,\eta}(L^{-D})\) 直到 \(Z=N\)，且 \(M=(s_\eta+o(1))H/L\)。仅中央区间上可用 \((\log a)/L=1+O(1/L)\) 回算原权。若在卷积的全部区间这样替换，微元中的 \(\log a\) 无法约去。同一上下夹逼用于 \(I\) 上的乘积 BV，先取足够的对数幂节省，再确定固定 \(B\)。每模误差 \(\ll N/\varphi(d)\) 和 Cauchy 可支付 \(\tau(d)\)，无须把单项 \(o(1)\) 在带符号系数前直接求和。

置 \(W(Z)=\sum_{m\le Z/T_0}\mu(m)F(Z/m)/m\)，在 \(Z<T_0\) 时为零。主项中的和
\[
 \sum_{m\le z}\frac{\mu(m)}m\log(z/m)
 =\int_1^z\left(\sum_{m\le t}\frac{\mu(m)}m\right)\frac{dt}t
\]
在 \(z\ge1\) 一致有界且趋于 \(1\)，用 Möbius 形式 PNT 和 \((1/\zeta)'(1)=1\)。累计误差 \(O(L^{1-D})\)。故 \(W\ll_\eta 1/L\)，并在 \(N^{1/5}\le Z\le N\) 一致为 \((s_\eta+o(1))/L\)。

对 \(\sum_{d\le Z,(d,N)=1}\lambda(d)/\varphi(d)\)，以 \(a\varphi(m)\) 换掉 \(\varphi(am)\) 的相对误差只涉及 \(p\mid a,p\nmid m\)，至多 \(O(N^{-\eta/10})\)。去掉 \((a,N)=1\) 按 \(p\mid N,p\ge N^{\eta/10}\) 求和，每项节省 \(1/p\)，均只损失对数幂。余下 \(m\) 的局部因子除以 \(1-X/p\) 后，常数项为 1，\(i\ge1\) 的系数为
\[
 h_N(p^i)=
 \begin{cases}
 p^{-i},&p\mid N,\\
 -p^{-i}/(p-1),&p\nmid N .
 \end{cases}
\]
代 \(X=1\) 给 \(p/(p-1)\) 或 \(1-(p-1)^{-2}\)。对偶数 \(N\) 乘积即 \(\mathfrak S_N\)，绝对系数和 \(\ll\mathfrak S_N\)，绝对对数矩 \(\ll\mathfrak S_N(1+\log L)\)。后一式把 \(p\mid N\) 按 \(p\le L\) 和 \(p>L\) 分开即可。于是 \(\sum_k h_N(k)W(Z/k)\) 在 \(k>N^{1/5}\) 上为 \(o(\mathfrak S_N/L)\)，其余因 \(Q/N^{1/5}\ge N^{1/5}\) 可取一致主项。这给出原稿式 (4)，尤其适用于两个不同的端点 \(Q,3N/4\)。

## 2　双模数与余项的符号

直接在长 \(H\) 的中央区间上数 \(x\equiv0\bmod d,\ x\equiv N\bmod e\)。个数为 \(H(d,e)1_{(d,e)\mid N}/(de)+O(1)\)。没有额外的全局单位条件。截点处累积舍入误差 \(O(Q^2L^2)=o(U)\)，取 \(B>2\) 且足以满足乘积 BV。若先插入 \(1_{(x,N)=1}\) 再逐项容斥，就不能沿用这条舍入估计。

把 \(d=am,e=bn\) 代入，最大公因子核由 \((am,bn)\) 改为 \((m,n)\) 时，变化处必有 \(p\mid a,p\mid bn\) 或对称事件，且 \(p\ge N^{\eta/10}\)。分别控制变化前后的核，允许一个为零。

- 原核非零须 \(p\mid N\)。用 \(\sum_{g\mid N,\ g\mid d,e}\varphi(g)\) 上界原核。约束 \(p\mid d\) 后，两倒数和给 \((1+\log Q)^2(g,p)/(g^2p)\)。因 \(\varphi(g)(g,p)/g^2\le1\)，再付除数重数的 \(N^{o(1)}\)，每枚 \(p\) 的成本 \(\ll N^{o(1)}/p\)。
- 换后核同法只对 \(m,n\) 用 \(g\mid N\)。\(p\mid a\) 节省 \(1/p\)。如果 \(p\nmid N\)，则 \(p\nmid g\)，\(p\mid b\) 或 \(p\mid n\) 还能节省 \(1/p\)。这时对全部大素数求和用 \(\sum_{t\ge N^{\eta/10}}t^{-2}\ll N^{-\eta/10}\)。

因此除以 \(H\) 后总成本 \(N^{-\eta/10+o(1)}\)。换后 \(m,n\) 的局部因子为 \(1-X/p-Y/p+1_{p\mid N}XY/p\)，其中 \(XY\) 项正号来自两个 Möbius 负号。提出 \((1-X/p)(1-Y/p)\) 后，剩余混合系数为 \((1_{p\mid N}/p-1/p^2)p^{2-i-j}\)，\(i,j\ge1\)。局部总和与上一节相同，绝对和与按 \(\log(jk)\) 加权的绝对矩也有同阶估计。把两个卷积变量均限制到 \(N^{1/5}\) 即得
\[
 [A,A]=(s_\eta^2+o(1))U.
\]
这里出现一次奇异级数。

乘积 BV 和原稿式 (4) 同时给 \([A,\psi]=(s_\eta^2+o(1))U\)。在 \([A,\psi]\) 与 \([R,\psi]\) 中若 \(d\mid x,(d,N)>1,\psi(y)>0\)，某枚 \(p\mid N\) 满足 \(p\mid y,\ p\ge(N/4)^\eta\)，总贡献 \(\ll N^{1-\eta+o(1)}\)，已含 \(\sum_{d\mid x}\tau(d)\)。同估计容许在实际 \(C_\eta\) 配对中恢复互素条件。两侧粗数的配对为 \(O_\eta(U)\)，故 \([\psi,\psi]/U=D_N+o(1)\)。对称性给
\[
 [R,R]=[\psi,\psi]-2[A,\psi]+[A,A]=[R,\psi]+o(U).
\]
再按 \(Q<d\le3N/4\) 展开 \([R,\psi]\)。中心区间关于 \(N/2\) 对称，\(y\equiv N\bmod d\) 恰好对应 \(d\mid x\)。减去 \(M/\varphi(d)\) 带来的总改变量为 \(M\) 乘原稿式 (4) 两端之差，等于 \(o(U)\)。两条有符号恒等式由此成立。

## 3　沿 \(2^k\) 的独立整数筛

记 \(V_\pm=\sum_{Q<d\le3N/4,(d,N)=1}(\pm\lambda(d)E(d))_+\)。对 \(N=2^k\) 有
\[
 \boxed{\displaystyle
 \liminf_{k\to\infty}\frac{V_-}{U\log\log N}
 \ \ge\ \frac{s_\eta(2-4\eta)}{\mathfrak S_2}>0.}
\]
同式适用于 \(V_+\)。这里的 \(\mathfrak S_2\) 是 \(\mathfrak S_N\) 在这条序列上的常值。

只取 \(N/L\le d\le3N/4\) 的 \(\eta\) 粗平方自由半素数。充分大时它们全为奇数，\(d>Q,T_0\)，且 \(\lambda(d)=\psi(d)>0\)，因为真因子均不支撑 \(\psi\)。若 \(E(d)\ne-M/\varphi(d)\)，必有 \(y=N-jd\in I,\ \psi(y)>0\)，其中 \(1\le j\le L,\ N/(4j)\le d\le3N/(4j)\)。以下证明这些例外的倒数和为 \(O_\eta(1/L)\)，允许跨 \(j\) 重复计数。

取 \(z=N^{\eta/8}\)。固定 \(j\)，对所有 \(p<z,\ p\nmid2j\)，上述 \(d\) 必避开 \(d(N-jd)\equiv0\bmod p\) 的两个不同根。写 \(\mathcal D\) 为只用这些素数的平方自由数 \(r<z\)，含 \(1\)。令 \(g(p)=2/p,\ h(p)=g(p)/(1-g(p))\)，乘法延拓到这些素数生成的平方自由数。记
\[
 G=\sum_{r\in\mathcal D}h(r),\qquad
 b_q=\frac{\mu(q)}{g(q)G}\sum_{\substack{r\in\mathcal D\\q\mid r}}h(r).
\]
有 \(b_1=1\)，且 \(|b_q|\le1\)，因为
\(G\ge\prod_{p\mid q}(1+h(p))\sum_{u<z/q,\ (u,q)=1,\ u\in\mathcal D}h(u)\)。
以 \((\sum_{q\in\mathcal D,\ q\mid d(N-jd)} b_q)^2\) 上界指示函数。CRT 主项系数为
\[
 \sum_{q,t\in\mathcal D} b_qb_t g([q,t])
 =\sum_{r\in\mathcal D}h(r)^{-1}
 \left(\sum_{\substack{q\in\mathcal D\\r\mid q}}g(q)b_q\right)^2=1/G.
\]
首个等号用 \(1/g((q,t))=\sum_{r\mid(q,t)}1/h(r)\)，内部和由反演等于 \(\mu(r)h(r)/G\)。整数舍入误差至多常数倍 \(\sum_{q,t<z}\tau(q)\tau(t)\ll z^2(1+\log z)^2\)。

取 \(w=z^{1/10}\)，只用 \(p\le w,\ p\nmid2j\) 的无截断乘积。按权 \(h\) 归一后 \(\log r\) 的期望至多 \(2\sum_{p\le w}\log p/p\le4\log w\)，最后一步由 \(\sum_{p\le w}\lfloor w/p\rfloor\log p\le w\log w\) 得到。因此至少一半乘积质量在 \(r<z\)。又 \((1-2/p)^{-1}\ge(1-1/p)^{-2}\)，故
\[
 G\gg\left(\frac{\varphi(2j)}{2j}\sum_{m\le w}\frac1m\right)^2
 \gg_\eta L^2(\varphi(j)/j)^2 .
\]
相应区间内例外计数至多
\[
 O_\eta\left(\frac{N}{jL^2}(j/\varphi(j))^2+z^2(1+\log z)^2\right).
\]
固定 \(j\) 时也给出了原稿的 \(O_{j,\eta}(N/L^2)\)。乘以 \(4j/N\) 再求和到 \(L\)，使用
\(\sum_{j\le L}(j/\varphi(j))^2\le L\prod_p(1+((1-1/p)^{-2}-1)/p)\ll L\)，即得例外倒数和 \(O_\eta(1/L)\)。

对其余每个 \(d\)，负部贡献精确为 \(M\psi(d)/\varphi(d)\)。用 \(1/\varphi(d)\ge1/d\)，第 1 节主项的二阶版本，及 \(\int_\eta^{1/2}4\,du=2-4\eta\)，得到
\[
 V_-\ge M\left(\frac{(2-4\eta)\log(3L/4)}L-O_\eta(1/L)\right).
\]
代入 \(M/U=(s_\eta+o(1))L/\mathfrak S_2\) 完成下界。由第 2 节 \(V_+-V_-=(D_N-s_\eta^2+o(1))U=O_\eta(U)\)，正部也满足同样下界。该论证没有对双大除数式 \([R,R]\) 的逐个整数乘积作任何符号判断。

## 4　条件下界的用途

当 \(\eta=2^{-44}\)，有 \(s>3,\ 0\le s-s_\eta\le(4+8\log2)\eta\)，从而 \(.0006s^2-.005-(s^2-s_\eta^2)>0\)。若原稿式 (2) 对所有充分大偶数成立，原稿式 (1) 仍留固定正余量，足以进入[第三标记判据](C-complete-richert-three.zh.md)。固定截点边界为零质量，恢复与 \(N\) 互素条件的损失已在第 2 节处理。此处的排除只针对逐模抛掉正项或逐模取绝对值后估成 \(O(U)\) 的办法。先合并不同模数再估计仍然有可能，现有计算没有证明式 (2)。
