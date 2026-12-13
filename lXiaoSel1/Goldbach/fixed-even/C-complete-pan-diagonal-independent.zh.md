# C　两个非匹配模数族的独立复核

[冻结稿](C-complete-pan-diagonal.zh.md) SHA-256 `1D9AB784F9DBE87B82AFB18EA3086E7A0C69FF6994EEA14E86BB371C691BDC3A`。**通过。** 结论是窄盒非负计数上界及指定 Cauchy 平方估计的失效。这里 \(P/V=N^{.001}\)，在[乘积均值稿](C-complete-pan-bv.zh.md)的 \(q\le V/L^B\) 范围之外。

## 1　逐 \(D\) 与筛权累计

两族模数的素因子区间互异，均与 \(m,n\) 的素数段分离。剔除整除 \(N\) 的 \(O(L)\) 枚素数不改数量级。\(mn\in[N/2,1.0201N/2]\)，且 \(\#\mathcal Q_b\asymp P/L^b,\ \mathcal H_b\asymp MV/L^{b+2}\)。对任意 \(1\le D\le N^{.008}\)，因每枚模数素因子 \(\ge N^{.165}\)，有 \((D,q)=1\)。在普通整数 \(m=Dm'\) 上作 Poisson，令 \(u=Dn\)，零频恰为 \(Z_b/D\)。非零频整数参数为 \(N\)，两列支撑分别为 \(D\mathcal V,\mathcal Q_b\)，无需对 \(u\) 的稀疏性另取节省。按[中央盒独审第 3 节](C-pan-bc-review.zh.md)，频率尺度 \(PD/M\)，两列指数上界 \(.511,.504\) 给出
\[
 .15+.7(1.015)+.25(.511)=.98825,\qquad
 .875(1.015)+.125(.511)=.952.
\]
固定光滑窗的归一化导数界与 \(D\) 无关，故可一致取 \(O(N^{.989})\)。

对平方自由 \(d\le R=\lfloor N^{.004}\rfloor\)，反演给
\[
 \rho_d=\frac{\mu(d)d}{G\varphi(d)}
 \sum_{\substack{t\le R/d\\(t,d)=1}}\frac{\mu^2(t)}{\varphi(t)} .
\]
因此 \(\rho_1=1,\ |\rho_d|\le d/\varphi(d)\le\tau(d)\)，非平方自由处为零。由 \(\sum_{j\mid d,\ d\le R}\rho_d/d=Y_j\) 得平方主项 \(Z_b\sum_j\varphi(j)Y_j^2=Z_b/G\)。每个 \(D=[d,e]\le R^2\)，逐对误差合计
\[
 \ll N^{.989}(R\log(2R))^2=N^{.997+o(1)}.
\]
\(G\gg\log R\)，且 \(m\in\mathcal M\) 时 \(m>R\) 为素数，平方权为 1，其他点非负。所以 \(\mathcal T_b\ll\mathcal H_b\)，无下筛结论。

## 2　两个平方范围与符号

每个 \(q\) 大于 \(H(V)\) 的长度，非单位 \(m\) 无解，故 \(A_q(m)^2=A_q(m)\)。写 \(B_*=\max B_q\ll V/(PL)\)。由 \(D=1\) 的普通整数计数，
\[
 \Sigma_b=Z_b+O(N^{.989}+B_*Z_b+M\#\mathcal Q_b B_*^2)
          =(1+o(1))Z_b .
\]
因此 \(\Sigma_b/(MV^2/P)\asymp N^{.001}/L^{b+1}\to\infty\)。第一列取真素数指示，模数列取 \(\lambda(q)\)，普通整数内平方给出的 Cauchy 上界相对 \(\mathcal H_b\) 为 \(\asymp L\sqrt{P/V}\)。若内平方也只留真素数 \(m\)，则 \(\mathcal T_b<\mathcal H_b/2\) 时未加权偏差小于 \(-\mathcal H_b/2\)。若 \(\mathcal T_b\ge\mathcal H_b/2\)，每个命中点的平方至少 \(1/4\)，内平方至少 \(\mathcal H_b/8\)。后一情形用两列指示权时，Cauchy 上界与主项之比至少为常数倍的 \(\sqrt{PL/V}\)。两种平方不能混用。

二素数模数的 \(\lambda(q)>0\)，三素数模数的 \(\lambda(q)\le .504-3(.330)+o(1)<0\)。两族均有 \(|\lambda(q)|\asymp1,\ \psi(mn)\asymp1\)，故原始非负计数和相应均值插入绝对权后仍有上述上界。中心化误差还随命中与否改变符号，不能从平方很大推出实际有符号和很大。单个窄盒的上界已为 \(o(U)\)，扩至固定指数带时须另付盒数，尚未得到全局剩余和的下界。
