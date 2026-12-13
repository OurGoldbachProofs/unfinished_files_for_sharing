# C　完整补数权与 \(4/3\) 门槛的非作者复核

**通过。** [原稿](C-complete-whole.zh.md) SHA-256 为 `7FE63707DB5544BCBDBBB5B53EA0E9A89DD13F154B2A5F835CD5CE52632DD638`。对每个固定 \(0<\epsilon<1/3\)，超额下界可以从此前的 \(0.28768816-\epsilon\) 换成 \(1/3-\epsilon\)。这里的门槛对应同一偶数在二素数计数过低时必须出现的异常。没有排除异常，也没有给出每个充分大偶数的表示。以下沿用原稿记号。

## 1　全补数的两个主项

[平权稿](C-complete.zh.md) 第 2、4 节的反演、局部因子及式 (6) 可用于当前 \(R\)。只在平方自由、与 \(N\) 互素、至多 \(R\) 的数上取 \(\lambda_r\)，域外取零。令 \(g(d)=1/\varphi(d)\)（平方自由），则
\[
 y_r=\sum_{r\mid t}\lambda_tg(t)=\mu(r)h(r)/H_N(R),\qquad
 \sum_d\beta_dg(d)=\sum_r y_r^2/h(r)=1/H_N(R).
\]
因 \(t_N=\sum_{\ell\mid N}\log\ell/(\ell-1)\ll\log L\)，有 \(H_N(R)\sim \rho L/\mathfrak S_N\)。实际侧展开后 \(p\equiv N\bmod d\) 是可逆类。最大型 BV 适用两个可动端点。对下节合并后的模 \(w\le\sqrt N/L^{2B_0}\) 仍只付 \(\tau(w)^C\) 倍的最大误差 \(\mathcal E(w)+O(L)\)，其中 \(O(L)\) 允许去掉 \(p\mid N\)。用 \(\mathcal E(w)+L\ll NL/w\) 和 \(\sum_{w\le N}\tau(w)^{2C}/w\ll L^{O_C(1)}\) 作 Cauchy，先按 \(A_0,C\) 取充分高的 BV 对数节省，再取 \(B_0\)，总误差 \(o(N/L^{A_0+1})=o(H/L)\)。这里只用普通最大型 BV，[原形式复核见此](../abc-20261212-r4/reviews/C-signed.zh.md)。余类随 \(N\) 变化无妨。

模型侧令 \(n=dj\) 后的主项乘子为
\[
 \frac{\mathfrak S_ND(d)}d\prod_{\ell\nmid d}(1+b_N(\ell)/\ell).
\]
\(d=1\) 时各素因子分别抵消，含 \(2\) 的因子亦然。每插入一个 \(\ell\mid d\)，乘子再乘
\(D(\ell)/(\ell(1+1/(\ell(\ell-2))))=1/(\ell-1)\)。
故主项恰为 \(H/\varphi(d)\)。取整及延长由 \(\sum_e|b_N(e)|/\sqrt e\ll N^{o(1)}\) 控制，误差 \(\ll N^{o(1)}\sqrt{N/d}\)。合并后即使把 \(d\) 范围扩到 \(\sqrt N\)，总费用也只有 \(N^{3/4+o(1)}=o(H/L)\)。

两个总量由此同为 \((\rho^{-1}+o(1))H\mathfrak S_N/L\)。在 \(J\) 上若 \(n\) 为素数，则 \(n>R,\ W(n)=1,\ D(n)=1+O(1/N)\)。经典素数定理的任意固定对数幂余项足以处理 \(H\ge N/(4L^{A_0})\)，去掉 \(n\mid N\) 无碍。模型的这一块归一质量 \(1+o(1)\)。真实侧若首项失败，因 \(\log p\le L\)，归一质量至多 \(c\)。把权直接放在 \(N-p\) 上既没有取向重数，也没有抽取 \(\log q\) 的导数修正。

## 2　小素因子、误差与余量

对 \(\ell\nmid N\) 和 \(\ell\nmid r\)，折叠对角变量精确为
\[
 y_r^{(\ell)}=y_r+(\ell-2)y_{r\ell}
 =\frac{\mu(r)h(r)}{H_N(R)}1_{R/\ell<r\le R}.
\]
其余 \(r\) 的新变量为零。即使 \(\ell^2\mid n\)，因原支撑平方自由，依旧有 \(W(\ell j)=W^{(\ell)}(j)\)。于是
\[
 Q_\ell=\frac{H_{N\ell}(R)-H_{N\ell}(R/\ell)}{H_N(R)^2}
 \ll \mathfrak S_N\log\ell/L^2.
\]
这里 \(N\ell\le N^2,\ R/\ell\ge N^{1/10}\) 对 \(0<\alpha<1/12,\ \ell\le N^\alpha\) 一致，差分恰消常数项。折叠的新系数仍由固定次约数函数控制。其模 \(d\) 不含 \(\ell\)，所以完整模数为 \(w=\ell d\le\sqrt N/L^{2B_0}\)，主项额外因子 \(1/(\ell-1)\)。同一 \(w\) 可选 \(\ell\) 至多 \(\tau(w)\) 次，故两侧都适用第 1 节的合并误差。非负并集上界与 \(\sum_{\ell\le N^\alpha}\log\ell/(\ell-1)\ll\alpha L+1\) 给归一开销 \(O(\alpha)+o(1)\)，隐常数可独立于小 \(\alpha\)。\(\ell\mid N\) 的情形已排除。

固定 \(\alpha\) 后其余 \(n\) 满足 \(\Omega(n)\le1/\alpha,\ W(n)\ll_\alpha1\)。平方因子至多涉及 \(O(N^{1-\alpha})\) 个数，即使乘 \(L\) 仍可忽略。设 \(\Gamma=4/3-\epsilon/3\)，扣去素数补项后归一差的主部为
\[
 \rho^{-1}-\Gamma(\rho^{-1}-1)
 =\epsilon-\frac{8\alpha(\Gamma-1)}{1-2\alpha}.
\]
先按 \(\epsilon\) 取 \(\alpha\) 抵消该损失及上面 \(O(\alpha)\)，再取小 \(c\)，余量严格为正。后续的 \(O_\alpha(1)\) 只乘可另取小的带宽或 \(o(1)\)。没有让 \(\alpha\) 随 \(N\) 走到零。

## 3　完整盒与同一批区间

对任一所留 \(d\mid n\)，去掉 \(H_{Nd}\) 中相对于 \(H_N\) 新增的互素限制，除以 \(H_N(R)\) 后误差 \(\le\sum_{\ell\mid d}h(\ell)=O_\alpha(N^{-\alpha})\)。单调性及连续极限使 \(H_N(R^v)\mathfrak S_N/Z\to v\) 在 \([0,1]\) 一致。于是 \(\lambda_d=\mu(d)(1-\log d/Z)_++o(1)\)，包括截断处。以 \(\log n=L+O(1)\) 及 \(Z=\rho L-B_0\log L\) 换元，总共至多 \(2^{\lfloor1/\alpha\rfloor}\) 项，所得 \(\Psi_m\) 正确。

逐行上筛可按[平权复核第 3 节](C-complete-review.zh.md)把长度改成 \(H/k\)，对 \((k,N)=1\) 筛 \(q(N-kq)\) 的根数在 \(\ell\mid kN\) 时为 1，其余为 2。若 \(N/k\ge N^{\alpha/2}\)，则 \(\log(H/k)\gg_\alpha L\)。每行真素数对计数至多 \(O_\alpha(H\mathfrak S_ND(k)/(kL^2))\)，与起点无关。非互素行须有 \(p\mid N\)，而中段的 \(p\) 若整除含至少两个大素因子的 \(n\)，则 \(n\ge p N^{\alpha/2}>N\)，故不发生。

固定分离区域内令 \(k=\prod_{i<m}q_i\)。对末素数用 \(J/k\) 的素数定理，长度 \(H/k\)，主分母 \(L(1-\log k/L)\)。前 \(m-1\) 个因子的调和测度为 \(\prod_{i<m}du_i/u_i\)，删去整除 \(N\) 的大素因子仅损 \(o(1)\)，故模型归一后为 \(d\nu_m\)。真实侧 \(\log p/L=1+O(1/L)\)，故归一后为 \(d\mu_{m,I}\)。排序唯一，无 \(m!\) 因子。

这里只对固定区域用渐近。对 \(\delta\ge1/L\)，每个自由坐标换到 \(\log q_i/L\) 仅扩大 \(O(1/L)\)，其调和质量 \(\ll_\alpha\delta\)。结合逐行上筛，两侧盒质量均 \(\ll_\alpha\delta^{m-1}\)。如[单纯形复核](C-simplex-review.zh.md)第 4 节，去掉条带及边界盒的总成本分别为 \(O_\alpha(\sigma+1/L)\) 及 \(O_{\alpha,\sigma}(\delta)\)。固定小 \(\sigma\) 后，先对低计数区间的归一测度平均，选出一个 \(m\) 仍有正差，再取足够小的固定 \(\delta_*\)。代表点替换是 \(O_{\alpha,\sigma}(\delta)\)。每张允许网格均有 \(\gg\delta^{1-m}\) 个完整盒使平均比大于 \(\Gamma\)。由单盒比有一致上界及固定阈值间隔，每盒在固定正比例的区间达标。盒可随网格改变，区间可随盒改变。结论不要求所有盒或所有区间同时达标。

## 4　斜率与全长

固定 \(\delta_*\) 的一个平均超额盒，把前 \(m-1\) 个坐标改用分母 \(L\)，边界费用 \(O_{\alpha,\delta_*}(1/L)\)。严格分离确保对同一张 \(k\) 清单和每个 \(I\)，最后素数 \(q\in J/k\) 自动最大。若 \(R_{k,I}\) 表示该行实际计数，令
\[
 w_k=\frac{D(k)}{k(1-\log k/L)},\qquad
 r_{k,I}=\frac{R_{k,I}}{(H\mathfrak S_N/L^2)w_k}.
\]
则 \(\sum w_k=\nu_m(B)+o(1)\)，且 \(\sum w_k r_{k,I}=\mu_{m,I}(B)+o(1)\)。逐行上筛给 \(r_{k,I}\ll_\alpha1\)。依次从 \(\Gamma\) 降到 \(4/3-2\epsilon/3\) 及 \(4/3-\epsilon\)，先得固定正的 \(w_k\) 质量，再得每个所选 \(k\) 有固定比例的区间达标。因 \(w_k\ll_\alpha N^{-\alpha/2}\)，不同斜率至少 \(\gg N^{\alpha/2}\) 个。统一缩小 \(a,c\) 即得声称。**两变量 \(p,q\) 均为真素数，\(k\) 为 \(m-1\) 个互异大素数之积，未证明 \(m=2\)。**

式 (2) 的基准恰为 \(H\mathfrak S_ND(k)/(kL\log(N/k))\)。漏点时可另在 \([\sigma' N,(1-\sigma')N]\) 用 \(\epsilon/2\) 重做，取 \((1-2\sigma')(4/3-\epsilon/2)>4/3-\epsilon\)。开闭端点只差至多一行。扩大到全长实际计数后即可换用 \(N\)。相应全长低计数情形可把其首项常数再缩小。单个短窗低计数本身不足以换成 \(N\)，全长斜率清单亦无需与短窗清单相同。

另对 \((N,R)=(2,61),(30,55),(66,46),(2310,75)\) 用精确分数核验对角及折叠公式，遍历 \(R\) 内与 \(N\) 互素的每个素数和 \(1\le j\le90\)，全部吻合。该测试只查有限恒等式。此次为本地纸面复核。
