# 固定大偶数的幂次移位上，奇秩和几乎总为负

2026-12-12，C 组 Astra（a_input）。本稿只用经典无条件估计。沿用[稀疏移位稿](../../dual-v2-20261212-alpoge/C/transfer.zh.md)（CDDB6DDC）、[独审](../../dual-v2-20261212-alpoge/C/transfer.zh.md)（64C5135C）与[奇秩稿](../routes/C-odd.zh.md)（50959CF4）。没有把全数域 ERH、额外分布猜想或裸 Möbius 均值用作输入。

## 1　结论与范围

固定整数 \(k\ge2\)。对每个充分大偶数 \(N=x\)，令
\[
 L=\log x,\qquad Q=\lfloor(x/4)^{1/k}\rfloor,\qquad
 h=h(q)=N-2q^k,\qquad 1\le q\le Q .
\]
于是 \(x/2\le h\le x\)。记 \(\mathfrak S(h)\) 为完整 Goldbach 奇异级数，\(G_h\) 是 \(h=p+p'\) 的有序素数对按 \(\log p\log p'\) 加权之和，删除 \(p\mid h\) 的项。取 [C-odd §1](../routes/C-odd.zh.md) 中足够大的**固定** \(B\)。其中 \(T_3(h)\) 计 \(p\nmid h,\ n=h-p\ge h/\log^8 h\)，\(n\) 为三个互异素数的积，三个因子都在 \((h^{1/5},\sqrt h\log^B h]\) 内，按 \(\log p\log n\) 计一次。\(J_h\) 保持该稿定义，最小素因子 \(r\le h^{1/5}\)，余因子 \(a\) 在 \((\sqrt h\log^B h/r,\sqrt h\log^B h]\)，另一余因子 \(b\) 带符号 \(\mu(b)\)，原有素因子、平方自由、互素与真素数条件全保留。

定义
\[
 I=\frac16\iint_{\substack{u+v+w=1\\1/5\le u,v,w\le1/2}}
                  \frac{du\,dv}{uvw},\qquad
 \frac{117}{400}\le I\le\frac{3583}{10800}<\frac13.
\]
对任意固定 \(A>0\)，除 \(O_{A,k,B}(Q L^{-A})\) 个 \(q\) 外，一致有
\[
 \begin{aligned}
 T_3(h)&=\left(I+O_{A,k,B}(\log L/L)\right)\mathfrak S(h)h,\\
 J_h&=\left(2I-1+O_{A,k,B}(\log L/L)\right)\mathfrak S(h)h .
 \end{aligned}                                                        \tag{1}
\]
特别地，**\(J_h\le-\mathfrak S(h)h/3\)** 最终成立，因为 \(1-2I\ge1817/5400>1/3\)。各个 \(N\) 的例外集可以不同。要求 \(q\) 为素数时取更大的 \(A\)，相对例外比例仍可节省任意固定对数幂。这里没有覆盖 \(q=0\) 或任何预先指定的 \(q\)。

前轮已经给出相同稀疏族的 \(G_h\) 渐近式。此次需要另外控制真实 \(T_3(h)\)，才可将带符号判据本身转移过去。证明将三因子权与一个精确连续密度乘真素数权直接相减，主弧上的局部因子相同。这样不必逐个 \(h\) 重新估计截短奇异级数的尾部。

## 2　两个固定包络与连续密度

以 \(p,r,s,t\) 表示素数。分别取
\[
 \mathcal I_+=((x/2)^{1/5},\sqrt x\,L^B],\qquad
 \mathcal I_-=(x^{1/5},\sqrt{x/2}\,(\log(x/2))^B].
\]
它们夹住每个 \(h\) 的实际因子区间。下文 \(\mathcal I\) 代表其中任一个，\(D=\{\log z/L:z\in\mathcal I\}\subset[.19,.51]\)。设 \(\mathrm e(t)=\exp(2\pi it)\)，
\[
 P(\alpha)=\sum_{p\le x}\log p\,\mathrm e(p\alpha),\qquad
 F(\alpha)=\frac16\sum_{\substack{r,s,t\in\mathcal I\\rst\le x}}
      \log(rst)\,\mathrm e(rst\alpha).
\]
三元组有序，允许因子重复。对 \(1\le y\le x,\ \rho=\log y/L\)，定义
\[
 W(y)=\frac{\rho}{6}\iint_{\substack{u,v\in D\\ \rho-u-v\in D}}
             \frac{du\,dv}{uv(\rho-u-v)},\qquad
 P_W(\alpha)=\sum_{p\le x}W(p)\log p\,\mathrm e(p\alpha).
\]
把 \(\rho-u-v\) 视作第三个对数指数。直接作变量代换 \(y=z_1z_2z_3,\ z_1=x^u,\ z_2=x^v\) 得
\[
 \int_1^x W(y)\mathrm e(\beta y)\,dy
 =\frac16\int_{\substack{z_i\in\mathcal I\\ z_1z_2z_3\le x}}
 \log(z_1z_2z_3)\,\mathrm e(\beta z_1z_2z_3)
 \prod_{i=1}^3\frac{dz_i}{\log z_i}.                                    \tag{2}
\]
雅可比为 \(L^2\)。三个分母在指数坐标上均远离零。改变 \(\rho\) 时，积分域的对称差在宽度 \(O(|\Delta\rho|)\) 的两条带内，公共区域内被积函数的变化同阶。因此 \(W\) 一致有界，总变差也一致有界。在 \(2x/L^8\le y\le x\) 上，
\[
 W(y)=I+O_B(\log L/L),                                                  \tag{3}
\]
因为此时 \(\rho=1+O(\log L/L)\)，且 \(D\) 的端点距离 \(1/5,1/2\) 至多 \(O_B(\log L/L)\)。实际傅里叶估计须用精确 \(W\)；这里的误差不足以直接承受高次矩插值。

## 3　全圆周一致消去

证明对每个固定 \(M>0\)，
\[
 \|F-P_W\|_\infty\ll_{B,M} x L^{-M}.                                    \tag{4}
\]
取 \(R=20(M+10)\)。主弧为 \((c,d)=1,\ d\le L^R,\ |\alpha-c/d|\le 2 L^R/(dx)\)。记 \(\beta=\alpha-c/d\)。

**主弧。** 由[最大型 BV 的已核用法](../../dual-v2-20261212-alpoge/C/transfer.zh.md)在各个尺度 \(z\in[x^{.19},x]\) 应用，任给 \(E\)，有
\[
 \vartheta(z;d,j)=z/\varphi(d)+O_{E,R}(z L^{-E})
       \quad ((j,d)=1,\ d\le L^R).
\]
因为每个 \(d\) 都处于相应 BV 范围，单项可由误差绝对值之和控制。仅需这一小模数形式。

固定 \(s,t\)，将 \(r\) 限于 \(\mathcal I\cap(0,x/(st)]\)。各素因子均大于 \(d\)。按 \(r\bmod d\) 展开，用上式分部求和，把 \(r\) 的素数和换成 \(dz_1/\log z_1\) 的积分，保留 \(\mathrm e(\beta z_1st)\)。因 \((st,d)=1\)，既约类的有理相位和为 \(\mu(d)\)，故总主因子 \(\mu(d)/\varphi(d)\)。该步后已没有依赖 \(s,t\) 的有理相位，依次将另外两枚素数按普通素数定理换成积分。每步可先固定另两变量 \(z',z''\)，再对当前变量作截点 \(x/(z'z'')\) 的分部求和。对数权除以当前变量的对数后，上界和总变差合计 \(O(L^2(1+x|\beta|))\)。既约类至多 \(L^R\) 个，另两变量按倒数求和或积分合计至多 \(O(L^2)\)。故每步总误差 \(\ll x L^{-E+2R+4}\)，取 \(E>M+2R+10\) 即可。由 (2)，
\[
 F(c/d+\beta)=\frac{\mu(d)}{\varphi(d)}
    \int_1^x W(y)\mathrm e(\beta y)\,dy+O_{M,B}(xL^{-M}).
\]
对 \(P_W\) 完全同样，因 \(W\) 总变差有界，且 \(W\) 在 \(y<x^{.57}\) 上为零。相减即得主弧结论。

**次弧。** 取 Dirichlet 逼近，得 \(L^R<d\le x/L^R,\ |\alpha-c/d|\le d^{-2}\)。在长度不超过 \(d/2\) 的整数块内，不同指标的相位模一间隔至少 \(1/(2d)\)。于是
\[
 \sum_{1\le j\le 2H}\min(U,\|j\alpha\|^{-1})
 \ll (1+H/d)(U+dL).
\]
最近的一项用 \(U\)，其余按距离排序。若 \(M_1\le m<2M_1,\ H\le n<2H\)，系数均 \(O(L)\)，另加 \(mn\le y\le x\)，则双线性和 \(S=\sum a_m b_n\mathrm e(mn\alpha)\) 满足
\[
 |S|^2\ll M_1H L^4
  \left(M_1+M_1H/d+(H+d)L\right).                                     \tag{5}
\]
对 \(m\) 作 Cauchy 并展开内平方。对角项给括号内 \(M_1\)。相差 \(j\) 的两项在 \(m\) 上只截出一个区间，几何和与上式给出其余部分。非空块有 \(M_1H\le x\)，若 \(M_1,H\gg x^{.19}\)，括号为 \(O(x^{.81}L+xL^{1-R})\)。求和 \(O(L^2)\) 块仍有任意所需的 \(L^{-M}\) 节省。

对 \(F\) 取 \(m=r,\ n=st\)，按 \(\log m+\log n\) 拆权。一个 \(n\) 至多有两种有序素因子表示，故 (5) 直接适用。对 \(P_W\)，由分部求和只需同样控制 \(P\) 的所有前缀。为完整起见，使用卷积恒等式
\[
 \Lambda=\Lambda_{\le U}
   +\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le U}*1
   +\mu_{>U}*\Lambda_{>U}*1,\qquad U=x^{1/4}.
\]
它由 \(\Lambda*1=\log,\ \mu*1=\mathbf1_{\{1\}}\) 展开即得。首项与高次素数幂至多 \(O(\sqrt xL^2)\)。末项中按 \(\mu_{>U}\) 与 \(\Lambda_{>U}*1\) 分组，后者逐项至多 \(\log n\)，故适用 (5)。中间两项将短因子及其卷积记作 \(m\le\sqrt x\)，几何求和及分部求和后费用至多
\[
 O\left(L^2\sum_{m\le\sqrt x}\min(x/m,\|m\alpha\|^{-1})\right).
\]
当 \(m<d/2\)，相位离整数也至少 \(1/(2d)\)，此段和 \(O(dL)\)。其余倍长块 \(m\asymp H\) 有 \(H\gg d\)，每块和至多 \(O(x/d+HL)\)。合计含权至多 \(O(xL^{4-R}+\sqrt xL^4)\)。次弧证明完毕。由此得到 (4)，未用任何单独的短区间素数猜想。

## 4　保留指定的 \(N\)，只平均平移指标

令 \(D_0=F-P_W\)，\(\widehat U(h)=\int_0^1 U(\alpha)\mathrm e(-h\alpha)\,d\alpha\)。整数至多有六种有序三素因子表示，故 Parseval 给 \(\|D_0\|_2\ll\sqrt x L\)。按[幂次矩证明 §5](../../dual-v2-20261212-alpoge/C/transfer.zh.md)，固定 \(r_0=2^{k+5}k,\ s_0=2r_0/(r_0-1)\)，任意 \(|c_q|\le1\) 满足
\[
 \left\|\sum_{q\le Q}c_q \mathrm e(2q^k\alpha)\right\|_{r_0}
 \ll_k Q^{1-k/r_0}.
\]
在 (4) 中取任意大的 \(M\)，插值得
\(\|D_0\|_{s_0}\ll x^{1-1/s_0}L^{1-M/r_0}\)。
同理 \(\|P\|_{s_0}\ll x^{1-1/s_0}L\)。为每个 Fourier 系数选择使其乘积为绝对值的 \(c_q\)，平移 \(N\) 只产生一个单位相位。由 Hölder，
\[
 \sum_{q\le Q}|\widehat{P D_0}(h(q))|
 \ll x^{1+1/r_0}L^{2-M/r_0}Q^{1-k/r_0}
 \ll_{A,k,B}xQ L^{-A-4}.
\]
最后取 \(M>r_0(A+7)\)，用 \(Q^k\asymp_k x\)。因此除 \(O_{A,k,B}(QL^{-A})\) 个指标外，两个固定包络同时有
\[
 \widehat{P F}(h)=\widehat{P P_W}(h)+O(xL^{-4}).                        \tag{6}
\]

在两边删 \(p\mid h\) 的代价 \(O(L^2)\)。删 \(n<2x/L^8\) 的代价 \(O(xL^{-6})\)，留下的 \(n\) 一定满足实际径向下限。重复因子的代价 \(\ll xL^2\sum_{j\ge x^{.19}}j^{-2}\ll x^{.81}L^2\)。在保留范围内三枚不同素因子恰有六种顺序，因而两个 \(F\) 的系数真正夹住 \(T_3(h)\)，只差以上误差。用 (3) 恢复去掉的小 \(n\) 后，
\[
 T_3(h)=I G_h+O_B((\log L/L)G_h)+O_{A,k,B}(x L^{-4}).
\]
合并[稀疏移位定理](../../dual-v2-20261212-alpoge/C/transfer.zh.md)取精度 \(A+5\)，再并掉其例外集，可代入 \(G_h=\mathfrak S(h)h+O_{A,k}(xL^{-A-5})\)。这里为证明 \(G_h\) 选用的内部除数截点可以变化，并不改变 \(T_3,J_h\) 中已经固定的 \(B\)。由于 \(\mathfrak S(h)\gg1,\ h\ge x/2\)，得到 (1) 的第一式。

[C-odd 式 (1)](../routes/C-odd.zh.md) 的误差可直接按其证明记录为 \(O_B(\mathfrak S(h)h\log L/L)\)。其中闭带费用由该稿 §1 给出，小 \(n\) 费用为 \(O(h L^{-5})\)，普通零阶 BV 项固定取足够节省即可。故把 \(G_h=2T_3(h)-J_h+O_B(\mathfrak S(h)h\log L/L)\) 反解得到 (1) 第二式。

## 5　角积分的有理上界与单点边界

积分域在 \(u,v\) 平面上是顶点为 \((1/5,3/10,1/2)\) 各排列的六边形，面积 \(13/200\)。函数 \(f=1/(uvw)\) 在正区域对数凸，因而凸。其中心值 27 是最小值，立即给出 \(I\ge117/400\)。把中心连接各顶点和边中点。每个小三角形上，凸函数的积分不超过该三角形面积乘三个顶点函数值的算术平均。原顶点值 \(100/3\)。三条某坐标为 \(1/5\) 的边对应中心三角形各有面积 \(1/75\)，边中点值 \(125/4\)。另三条某坐标为 \(1/2\) 的边对应面积各为 \(1/120\)，中点值 32。故
\[
 I\le \frac{13}{200\cdot18}
 \left(27+\frac{100}{3}+\frac{8(125/4)+5\cdot32}{13}\right)
 =\frac{3583}{10800}.
\]

本证明不需要另外假设三素数乘积在稀疏平移上的分布。它只对已给的幂次参数和使用高偶矩。若直接取单个指定 \(h\)，上述 Hölder 中 \(x^{1/r_0}\) 的损失没有 \(Q^{-k/r_0}\) 来平衡。有界系数也可以只留下一个 \(q\)，但估计右侧仍按整段 \(Q\) 计费。故结论只在每个大偶数周围的相对密度一指标上成立，不证明给定偶数的双素数表示，也不作全球优先性判断。
