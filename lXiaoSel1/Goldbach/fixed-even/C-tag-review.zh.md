# C　大素因子标签、主项和幂数量级的非作者复核

**通过。** [标签稿](C-complete-tag.zh.md) SHA-256 为 `12C023281C92FE928A004CC28D3C8D4E25E533BFDEC02F42D458F4E596292CF9`。沿用[先除后展开稿](C-complete-divide.zh.md)与[独审](C-divide-review.zh.md)的全部真实素数支持和记号。核对对象包括一维最优性边界、指定小数、正幂条数及无权计数版。以下不另选参数优化数值。

## 1　标签含有超出固定轮廓的信息

令 \(\theta=2/3,\ b=1/200,\ f(t)=1/(A-t),\ w_r=f(t_r)+be_r\)。在 \(r\le R\) 的平方自由单位支撑上，\(\ell>R^\theta\) 若存在则唯一。标记项写成 \(r=\ell a\)，自动有 \(a<\ell\)，无遗漏的互素条件。对 \(\langle\cdot\rangle=\mathfrak S_N Z^{-1}\sum_r h(r)(\cdot)\)，\(t_r=\log r/Z\) 的边缘弱极限为 \(dt\)。标记部分由 \(h(\ell)h(a)\) 的乘积测度通过三角形截断得到
\[
 \lim\langle e_r\psi(t_r)\rangle
 =\int_\theta^1\frac{du}u\int_0^{1-u}\psi(u+v)\,dv
 =\int_\theta^1\psi(t)\log(t/\theta)\,dt .
\]
这里素数坐标删去 \(\ell\mid N\) 的质量 \(O(LR^{-\theta})\)，边界质量趋于零。令 \(p(t)=1_{t>\theta}\log(t/\theta)\)，在 \(0\le t\le\theta\) 约定为零。则对每个固定连续轮廓 \(g\)，
\[
 \lim\langle(w_r-g(t_r))^2\rangle
 =\int_0^1(f+bp-g)^2dt+b^2\int_0^1p(1-p)dt>0 .
\]
后一项与 \(g\) 无关。故标签的确增加了固定一维连续权族及其极限均方闭包无法提供的信息。若允许每个 \(N\) 单独任取振荡插值函数，本论断不适用。

## 2　独立复算主项

反演给 \(\lambda_1=1,\ |\lambda_d|\ll D(d)\)，因 \(G_w\asymp Z/\mathfrak S_N\) 且 \(w\) 一致有界。前稿的真实恒等式与模型展开在这组权上仍适用。固定 \(\lambda\) 求导时，同坐标项为 \(-\log r+O(\log L)\)，异坐标项来自 \(r\) 和 \(r\ell\) 的 Möbius 符号相反。除以 \(N\mathfrak S_N\) 得标签稿的 \({\cal B}_N(w,w)/\langle w\rangle^2+o(1)\)。导数对此步不要求 \(w_r\) 是 \(t_r\) 的光滑函数。

写 \(I=\log(A/(A-1)),\ M=\log(1/\theta)-1+\theta\)。则 \(\langle w\rangle\to I+bM,\ {\cal B}_N(f,f)\to I+I^2\)。原已标记的 \(r\) 乘允许的素数仍有标记，故
\[
 C=\lim{\cal B}_N(e,e)=\int_\theta^1\frac{du}u\int_0^{1-u}(A+2-3u-3v)\,dv
 =(A+1/2)M-3(1-\theta)^2/4 .
\]

混合项可独立按乘入素数前的状态计算。若 \(e_r=1\)，加上对角后的内和极限写成
\[
 1+(1-t_r)f(t_r)+\int_{t_r}^1 f(s)ds.
\]
若 \(e_r=0,\ e_{r\ell}=1\)，恰有 \(\ell>R^\theta\)，且 \(r\le R^{1-\theta}\) 自动无标记。用 \(\kappa_\ell h(\ell)=\ell/(\ell-1)^2\) 和带 \(\log\ell/Z\) 的 Mertens 和，新增贡献为
\(\int_\theta^1 du\int_0^{1-u} f(v)\,dv\)。两类的误差经归一化均为 \(o(1)\)。在第一类按 \(u,v\) 积分时，
\[
 \int_0^{1-u}(1-u-v)f(u+v)\,dv
 =\int_0^{1-u}\int_u^{u+v}f(s)\,ds\,dv .
\]
合并即得 \(\lim{\cal B}_N(f,e)=(1+I)M+E\)，其中
\[
 E=\int_\theta^1\frac{du}u\int_0^{1-u}
 \left(uf(v)-\int_0^u f(s)\,ds\right)dv .
\]
因 \(v\le1-u\le u/2\)，严格凸性和递增性给 \(uf(v)\le uf(u/2)<\int_0^u f\)，所以 \(E<0\)。总价在 \(b=0\) 的导数是 \(2E/I^2<0\)。这证明有严格下降方向。去掉 \(k=1\) 后模型总价为 \(T=1/U\)，其中
\[
 U=\frac{(I+bM)^2}{I+2b(M+E)+b^2(C-M^2)} .
\]
超额倍数是 \(1+U\)。这里不主张更大权族内的全局最优性。

## 3　小数独立核算

重跑原稿第 4 节有理数程序通过。另用 \(x=(a-b')/(a+b')\) 的对数级数，取 \(2\sum_{i=0}^{39}x^{2i+1}/(2i+1)\) 计算 \(\log(a/b')\)，尾上界为 \(2x^{81}/(81(1-x^2))\)。\(E\) 的第二个积分另令 \(v=1-u,\ d=1-\theta\)，第 \(j\) 项在乘 \(1/(j4^j)\) 之前为
\[
 \frac{d^{j+1}}{j+1}
 -\sum_{i=0}^{j-1}(-1)^i {j-1\choose i}\frac{d^{i+2}}{i+2}.
\]
每项非正，截到 40 项后尾绝对值至多 \(d^2/(6\cdot41\cdot4^{40})\)，由 \(\int_0^d v(1-v)^{j-1}dv\le d^2/2\) 得到。以有理区间计算，\(A=4\) 时分母介于 \(.28839773,.28839774\) 之间，且
\[
 .28768816622386 < U(4,1/200)<.28768816622387,\qquad
 I<.28768208.
\]
因此原稿的 \(.28768816\) 严格安全，余量大于 \(6.22\cdot10^{-9}\)。它来自 \(x\downarrow0\) 的连续极限，未把 \(x=0\) 代回算术估计。

## 4　为何保留幂数量级

先固定 \(x>0\)，再取足够小的 \(\eta>0\) 使 \(3\eta/\rho<1/2\)。若 \(d\mid k\le N^\eta\)，则 \(d<R^\theta\)。反演 \(\lambda_d=g(d)^{-1}\sum_{d\mid r}\mu(r/d)y_r\) 时，\(e\) 部分恰为
\[
 \frac b{G_w}\sum_{\substack{R^\theta<\ell\le R\\\ell\nmid N}}
 h(\ell)H_{u}\lambda_{d,u},\qquad
 u=1-\log\ell/Z,\quad H_u=H_N(R^u).
\]
确实 \(\mu(r/d)\mu(r)=\mu(d)\)，且 \(d\mid \ell a\) 等价于 \(d\mid a\)。原 \(f\) 部分系数另乘 \(G_f/G_w\)。按 \(\ell\) 的权 \(h(\ell)\) 总和有界，先对 \(d\mid k\) 求和，再 Cauchy，即只须控制 \((H_u/G_w)^2 W_u(k)\) 和原连续权的短端。

在 \(u\ge3\eta/\rho\) 时，前稿的平权小端展开对所有 \(r\mid k\) 一致，缩放后调和总费用 \(O_x(\eta^2)+o(1)\)。在 \(u<3\eta/\rho\) 时用全调和模型，缩放后总费用一致为 \(O_x(1)\)，而这段 \(\ell\) 的总权不超过 \(-\log(1-3\eta/\rho)+o(1)=O_x(\eta)+o(1)\)。故 \(2\le k\le N^\eta\) 总费用 \(O_x(\eta)+o(1)\)。对长端取两次完整调和模型之差，导数抵消，费用为 \(\eta LQ(1)/\mathfrak S_N+o(1)=O_x(\eta)+o(1)\)。由逐行上筛 \(F_k\ll_x N\mathfrak S_N D(k)/k\) 同样控制两端真实行，未使用逐行渐近。

更明确地，置 \(a_0=.28768816\)。严格余量允许先固定某个 \(x>0\) 使 \(U(A(x),b)>a_0\)，再取 \(a_0<a_1<U\)。使两端真和归一化费用小于 \((U-a_1)T/4\)。若中段超出 \((1+a_1)M_k\) 的行少于 \(N^{\eta/2}\)，其真和至多 \(N^{1-\eta/2+o(1)}\)。其余中段至多贡献 \((1+a_1)(T+o(1))N\mathfrak S_N\)，而总量为 \((1+T+o(1))N\mathfrak S_N\)，相减迫使 \(F_1\gg N\mathfrak S_N\)。取 \(\delta=\eta/2\)，就得到设定区间内至少 \(N^\delta\) 条超额行或原双素数下界。因 \(Xk/N\le N^{-\eta}\)，加权超额除以 \(\log N\log(N/k)\) 后仍严格超过无权版的 \(1+a_0\) 门槛。故稿件所述带 \(\epsilon\) 的两个版本都成立。此处的严格余量还允许对给定小数本身统一选取某组常数，没有给出显式起点。

本次核算针对固定偶数上的二择一。尚未排除第二支，也不能由超额行的数量单独断言存在双素数表示。
