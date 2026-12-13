# C 组稀疏移位的奇数秩附加推导复核

**第 4、5 节可采用。** 审阅[附加推导](../synthesis/C-sparse-review.zh.md) SHA-256 为 `4F748B4F0A39D85FC2ED070ECA2283D0E7F3992C866FB196F7B0E7D48A5DFC5F`。沿用[稀疏移位主稿](../synthesis/C-sparse.zh.md)对总和 \(J_h\) 的估计、[闭带上筛](../routes/C-odd-review.zh.md)与[幂次矩界](../../dual-v2-20261212-alpoge/C/transfer.zh.md)。

## 1　常数

按 \(u\le v\le w\) 排序消去 \(1/6\)，此时 \(1/5\le u\le1/3\)，\(\max(u,1/2-u)\le v\le(1-u)/2\)。先积 \(v\)，再令 \(t=u/(1-u)\)，得
\[
 I=\int_{1/4}^{1/3}\log\frac{1+t}{1-t}\frac{dt}{t}
   +\int_{1/3}^{1/2}\log\frac{1-t}{t}\frac{dt}{t}.
\]
取 \(D(z)=\sum_{j\ge1}z^j/j^2\)，两段原函数分别为 \(D(t)-D(-t)\) 与 \(-D(t)-(\log t)^2/2\)。有理运算取 \(D\) 前 100 项，\(\log t\) 用 \(2\operatorname{arctanh}((t-1)/(t+1))\) 至 99 次幂，各级数自变量绝对值至多 \(1/2\)，几何包尾给总误差小于 \(2^{-92}\)。实算
\[
 I=.31891409665511715749594\ldots,\qquad 2I-1=-.36217180668976568500811\ldots .
\]
另逐轮用有理三角形面积、重心和顶点重算，6、24、96、384 片的向外截断均相符。末档未舍入界为 \(.31880831363271537\ldots\) 和 \(.31923154658094844\ldots\)。

## 2　奇偶分离与删项

对平方自由 \(1<n\le h<V_h^2\)，除数分成 \(d<n/V_h\)、\(n/V_h\le d\le V_h\)、\(d>V_h\)。两外段合计 \((1+\mu(n))A_h(n)\)，故中央段恰为 \(-2\,1_{\Omega(n)\ {\rm even}}A_h(n)\)。等号都归中央段。取 \(r=P^-(n)\)，按 \(r\mid d\) 与否拆分，得 \(A_h(n)=\sum_{ab=n/r,\ V_h/r<a\le V_h}\mu(b)\)。原权 \(\mu^2(a)\mu(b)\)、互素及最小素因子限制保证反向亦成立。另测 \(2\le n\le3000\) 的全部平方自由数，截点取每个除数及其上下半单位、保留 \(V^2\ge n\)，去重后 14,124 例均满足两式。

对 \(n\ge H_h>V_h\)，中央段非空必为合数，自动有 \(P^+(n)\le V_h\)。删 \(P^-(n)>Y_h\) 的行用闭带上筛，先恢复 \(p\nmid h\) 以保证 \((n,h)=1\)。因这些行至多四个素因子，单行至多 \(16L^2\)，合费 \(O_B(\mathfrak S(h)h\log L/L)\)。删 \(p\mid h\) 的费用至多 \(L\max_{n\le x}\tau(n)\sum_{p\mid h}\log p=x^{o(1)}\) 的量级。小 \(n\) 先按 \(L^2\sum_{n<H_h}\tau(n)\ll xL^{-5}\) 整段扣除，\(n=1\) 权为零。无需把非平方自由行算作误差，核中的 \(\mu^2(dm)\) 已精确排除。

## 3　固定网点到变截点

在 \(V_{x/2}\le V\le V_x\) 固定 \(m\le V\)，有 \(Z=\min(V,x/m)\gg_B\sqrt x/L^B\)。核系数为 \(\mu^2(m)\mu(d)1_{(d,m)=1}\)。把后两因子写成 \(\mu*1_{\mathcal P_m}\)，其中 \(\mathcal P_m\) 含 1 和仅由 \(m\) 的素因子生成的数。取 \(\sigma=1/\log L\)，按素数 \(\ell\le L^2\) 与 \(\ell>L^2\) 分开给 \(\sum_{j\in\mathcal P_m}j^{-1+\sigma}\ll(1+\log L)^{O(1)}\)。对 \(Z^{1/2}\le y\le Z\)，\(j>\sqrt y\) 部分相对费用至多该界乘 \(y^{-\sigma/2}\)，其余内长至少 \(Z^{1/4}\)，可用 Davenport 对所有相位 \(mj\alpha\) 取任意对数节省。更短前缀用 \(\sqrt Z\) 即足。分部求和带回 \(\log(dm)\)，再用 \(\sum_m Z\ll xL\)，得 \(\|D_V\|_\infty\ll_{M,B}xL^{-M}\)。

由 \(\tau^2\le d_4\) 得 \(\|D_V\|_2\ll\sqrt xL^{5/2}\)。取 \(r=2^{k+5}k,\ s=2r/(r-1)\)，插值和 Hölder 给
\[
 \sum_{q\le Q}|\widehat{P D_V}(x-2q^k)|
 \ll_{k,M,B}xQ L^{7/2-M/r}.
\]
取 \(M>r(A+17)\)，阈值 \(xL^{-4}\) 的例外数为 \(O(Q L^{-A-9})\)。比 \(1+L^{-7}\) 的网点共 \(O_B(L^7)\) 个。任一固定 \(h\) 在两网点间的变化，按 \(d,m\) 谁新入计两次上界，至多 \(2L^2\sum_{V_i<d\le V_{i+1}}x/d\ll_B xL^{-5}\)，因每对 \(d,m\) 至多配一个 \(p\)。合并例外集后可逐行代入 \(V_h\)。

**可采纳量词。** 固定整数 \(k\ge2\)、足够大的固定 \(B\)、任意固定 \(A>0\)。对每个充分大偶数 \(x\)，令 \(Q=\lfloor(x/4)^{1/k}\rfloor,\ h=x-2q^k\)。除 \(1\le q\le Q\) 中 \(O_{A,k,B}(QL^{-A})\) 个以外，
\[
 \frac{J_h^{\rm even}}{\mathfrak S(h)h}=O_{A,k,B}(\log L/L),\qquad
 \frac{J_h^{\rm odd}}{\mathfrak S(h)h}=2I-1+O_{A,k,B}(\log L/L)\in(-.363,-.361).
\]
取素数 \(q\) 时将内部精度增一阶即可。例外集随 \(x\) 变化，不能指定 \(q\)，不含 \(q=0\)。
