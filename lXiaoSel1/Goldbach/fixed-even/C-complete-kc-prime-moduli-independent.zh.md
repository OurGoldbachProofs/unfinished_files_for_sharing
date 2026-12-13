RIGOROUS_PARTIAL_RESULT

# C　大素数模数的指定余类独立复核

**PASS。** 按项目采用的 Dirichlet GRH 和下表所列 KC 输入，接受原稿 (1) 的素数模数绝对平均与相对例外集结论。这是独立纸面推导和有限代数核对，未作 Lean 编译、权威验收、外部优先性调查或公开提交。未证明无标记的逐偶数哥德巴赫命题。

| 冻结来源 | SHA-256 |
|---|---|
| [原稿](C-complete-kc-prime-moduli.zh.md) | `32665A89474C4D7A073483AC6F657418D83A1E1E57BBF1B3A9224399955CE3F4` |
| 复核分工 | `2D12456C3D26AF840A5B3D7C0E861BC14BAFD80B3AB2AB32337167989A6CF68A` |
| [逐列稿](C-complete-kc-columns.zh.md) | `E167E3CD715F0F4F2983833052707D30AC737712D7E12152E355532B310A4759` |
| [逐列独审](C-complete-kc-columns-independent.zh.md) | `C54DF926BF80A78C7A3DE2B5D378AC4BC355DC602DF93A376922398836B58327` |
| [普通模数稿](C-complete-kc-moduli.zh.md) | `1CC25E4A6AEEB5687624A264207786E08087DB7BCD6B47B0874E9F0EBECE97D5` |
| [普通模数独审](C-complete-kc-moduli-independent.zh.md) | `005B08AA119FBC99FA7A86810803AC0CC544ABFFA2D30B99FA659F7AC5999D3C` |
| [步长稿 §4](C-complete-kc-step.zh.md) | `A5BB6B571FCC61BB6F06351584D272041EDB3CFCBE81C97551856CC80C6A976C` |
| [标记独审 §1–3](C-complete-kc-marked-independent.zh.md) | `48F4E7B1CB4748369C797249A9BDEAC62EB73B3874847977453F2133B0DCABDC` |
| [半径稿 (1)](C-complete-half.zh.md) | `E81382B8F35BD42F1D21B7753CDE6538A8EEDCDBA88968F86EE91FF4E76AC373` |

## 1　量词和标记

固定 \(0<\gamma<1,\ 0<\eta<1/2\)，\(N\) 为充分大偶数。记 \(L=\log N,\ I=[N/4,3N/4],\ H=N/2,\ \rho=\varphi(N)/N\)。对实数 \(e^{L^\gamma}\le A\le N^{1/2-\eta}\) 一致，\(Z=N/A\)，取 \(Z<q\le2Z\) 的素数且 \(q\nmid N\)。令 \(\Pi(q)\) 数 \(I\) 中 \(x\equiv N\bmod q\) 的真素数。

沿用普通模数独审 §2 的全部满带组，先取 \(0<\alpha<\beta<\min(1/2,\gamma)\)，再固定 \(k\) 达到 KC 节省指数 30 所需门槛。记所有组的标记乘积并集为 \(\mathcal B\)，\(V=\sum_b1/b\asymp(\log L)^k\)，\(R(a)=\#\{b\in\mathcal B:b\mid a\}\)。普通模数稿在这里只供应加权方差、乘数和及局部平均。它对全体模数的绝对误差 \(o(\rho N/L)\) 本身达不到本次精度。

固定 \(0\le c(q)\le1\)，\(C(z)=\sum_{q\mid z}c(q)\) 只计上述素数，\(z>N\) 时补零。因 \(q>\sqrt N\)，正整数 \(z\le N\) 最多有一个这样的素因子。故逐列稿可以直接用 \(0\le C\le1\)。按带组求和后除以 \(V\)，恰给原稿的 \(\mathcal T_F(c),\mathcal M(c)\)。组数与 \(V\) 同阶，绝对误差保留原有精度。普通模数稿 (6) 用于 \(W_0=A/b\) 的区间，误差和除以 \(V\) 后为 \(O_B(NL^{-B})\)。于是
\[
 \mathcal M(c)=H\sum_q c(q)/(q-1)+O_B(NL^{-B}),\qquad
 \mathcal M(1)/L\sim H\log2/(L\log Z)\asymp N/L^2.
\]
删除 \(q\mid N\) 只去掉至多一枚这种素数。上述归一化与未删的素数定理主项相同。

## 2　两种上筛和去标记

先取 \((a,N)=1,\ A/8\le a\le A\)。变量 \(q\) 上的 \(q,N-aq\) 对奇素数 \(\ell\) 共有 \(2-1_{\ell\mid aN}\) 个禁根。若另给素数 \(N^{1/2-\delta}<p\le\sqrt N,\ (p,aN)=1\)，\(0<\delta<1/10\)，取 \(aq_0\equiv N\bmod p\)，\(v_0=(N-aq_0)/p\)。变量 \(t\) 上的 \(q=q_0+pt,\ v=v_0-at\) 满足 \(aq+pv=N\)，故 \(\ell\nmid ap\) 时两根相合恰当 \(\ell\mid N\)。若 \(\ell\mid a\)，第二式为非零常数，若 \(\ell=p\)，第一式为非零常数。这两种情形恰有一个根，总根数为 \(2-1_{\ell\mid aNp}\)。

令 \(U=Z\) 或 \(Z/p\)，均 \(\ge N^\eta\)。以 \(\mathcal R=U^{1/20}\) 筛，目标两枚真素数均超过 \(\mathcal R\)，尤其 \(v\ge N/(4p)\ge\sqrt N/4\)。按步长稿 §4，禁根数记 \(r_\ell\)，取 \(g(\ell)=r_\ell/\ell,\ h(\ell)=g(\ell)/(1-g(\ell))\)，只在奇平方自由数上乘法延拓。置 \(D=\sum_{j\le\mathcal R}h(j)\)。由
\(\sum_{j\mid e,\ e\le\mathcal R}\lambda_e g(e)=\mu(j)h(j)/D\)
反演得 \(\lambda_1=1,\ |\lambda_e|\le e\)。两式乘积的平方筛主项为 \(U/D\)，因为 \(1/g((d,e))=\sum_{j\mid(d,e)}1/h(j)\)。每对取整误差乘权后至多 \(de[d,e]\)，合计 \(O(\mathcal R^6)\)。

独立按概率 \(g(\ell)\) 选取 \(\ell\le\mathcal R^{1/12}\) 的奇素数，对数期望 \(\le4\log(\mathcal R^{1/12})\)，故截断保留至少一半乘积质量。用 \(1-2/\ell\le(1-1/\ell)^2\) 得
\[
 1/D\ll(\log U)^{-2}\!\!\prod_{\ell>2,\ \ell\mid aNp}
 \frac{\ell-1}{\ell-2}
 \ll (\log U)^{-2}\frac{aN}{\varphi(aN)} .
\]
第二个不等式用 \(\prod_{\ell>2}(1+1/(\ell(\ell-2)))<\infty\)，第一种情形删去 \(p\)。这证明原稿 (3)、(4)，常数可与 \(\delta\) 无关。

令 \(w(a)=a/\varphi(a)\)。和限于本节的单位商，普通模数稿给 \(\sum w(a)\ll\rho A,\ \sum w(a)(R(a)/V-1)^2\ll\rho A/\log L\)。去掉 \(x\mid N\) 的代价 \(\le N^{o(1)}\)。其余 \(x=N-aq\) 素数必有 \((a,N)=1\)。用 (3) 加 Cauchy，插入标记的绝对代价至多
\[
 \ll \frac Z{\rho L^2}\sum_a w(a)|R(a)/V-1|
 \ll N/(L^2\sqrt{\log L}).
\]
这给出 (5)，并得 \(\sum_a w(a)R(a)/V\ll\rho A\)。

## 3　(8)、(9) 及小素因子总量

取固定 \(0<\theta<1/4,\ 0<h<\theta/2,\ 2\theta+h<1/2\)。写 \(Y=N^\theta,\ H_C(t)=\sum_{r\le t,\,(r,C)=1}\mu^2(r)/\varphi(r)\)，\(G=H_N(Y)\)，\(W\) 取原稿平方权。逐列独审 §4 的计算给出带绝对误差的等式，故可用 (6) 双向估计。

若 \(p\le N^h,\ p\nmid N,\ p\mid x\)，内和的 \(j,pj\) 两项在 \(j\le Y/p,\ (j,Np)=1\) 上精确抵消。剩余分母在 \((Y/p,Y]\)。平方展开时写两分母为 \(idf,jdf\)，四因子两两互素。由 \(c_\ell^2=(\ell-1)+(\ell-2)c_\ell\)，保留共同频率 \(d\)，舍去共同频率 \(f\)，使 \(s=ijd\)。此时
\[
 (f,sNp)=1,\qquad \frac{Y}{pd\min(i,j)}<f\le\frac{Y}{d\max(i,j)} .
\]
故 \(f\) 的 \(\mu^2(f)/\varphi(f)\) 和就是 (8) 的差取正部，空交及等端点均计零。乘数为
\(\mu(i)\mu(j)\prod_{\ell\mid d}(\ell-2)/(\varphi(i)\varphi(j)\varphi(d)^2)\)。

若 \(s\le L^D\)，两端皆 \(\ge N^{\theta-h}L^{-D}\)。由逐列独审 §4 的一致卷积式，差取正部为
\[
 \rho\frac{\varphi(s)}s(1-1/p)
 \big(\log p-\log(\max(i,j)/\min(i,j))\big)_+
 +O_D((\log L)^2).
\]
将正部换成 \(\log p\) 的误差 \(\le\log s\)，也覆盖空交。逐素数三个选择的系数和 \(-\ell/(\ell-1)^2\) 乘 \(\varphi(s)/s\) 后给 \(\mu(s)/\varphi(s)\)，因此
\[
 G^2 b_{p,s}=\frac{\mu(s)}{\varphi(s)}\rho(1-1/p)\log p
 +O_D\!\left(\frac{3^{\omega(s)}(\log L)^2}{\varphi(s)}\right).
\]
对任意 \(s\) 由交区间和 \(\le G\)，得 \(|b_{p,s}|\le3^{\omega(s)}/(G\varphi(s))\)。

乘 \(1_{p\mid x}=(1+c_p(x))/p\)，对 \(p\le N^h,\ p\nmid N\) 求和。因 \(p\nmid s\)，所得分母 \(r\) 仅有 \(r=s,ps\) 两类，系数
\[
 d_r=\sum_{p\le N^h,\,p\nmid Nr} b_{p,r}/p+
     \sum_{p\le N^h,\,p\mid r,\,p\nmid N}b_{p,r/p}/p .
\]
总支撑 \(r\le N^{2\theta+h}\)，全范围系数界
\[
 |d_r|\ll\frac{3^{\omega(r)}}{G\varphi(r)}(\log L+\omega(r)),
\]
因 \(p\varphi(r/p)\ge\varphi(r)\)，符合逐列稿 (3)。低分母 \(r\le L^D\) 时，第二项乘 \(G^2\) 后只付 \(O_D(3^{\omega(r)}(\log L)^3/\varphi(r))\)。第一项的主系数用
\[
 \sum_{p\le N^h,\,p\nmid Nr}(1-1/p)\log p/p=hL+O_D(\log L).
\]
确实 \(p\mid Nr\) 的损失在 \(p\le L\) 上至多 \(O(\log L)\)，其余至多 \(\log(Nr)/L\)。合并即得
\[
 G^2d_r=\rho hL\,\mu(r)/\varphi(r)
     +O_D(3^{\omega(r)}(\log L)^4/\varphi(r)).
\]
用逐列稿 (4)、(5)，局部级数 \(\sum_{(r,N)=1}\mu^2(r)c_r(z)/\varphi(r)^2=\rho\mathfrak S_{Nz}\)。于是两次 \(\rho\) 都须保留，主系数为
\[
 \frac{\rho^2 hL}{G^2}=\frac{h/\theta^2+o_h(1)}{L},\qquad
 G=\rho\theta L+O((\log L)^2).
\]
逐列余项乘 \(K_z\) 后至多 \(O_D(K_z(\log L)^9/L^2)\)，其中系数给 4 次，局部绝对级数给 3 次，\(1/\rho^2\) 给 2 次。其余截断取 \(O_h(NL^{-10})\)，(7) 得证。这一步还适用于每一组标记内任意 \(0\le C(z)\le1\)。

## 4　独立检验 (10) 及未分离边界

固定 \(J\Subset(0,1/2)\)，记 \(j_0=\inf J,\ j_1=\sup J\)。\(E'\) 为正粗度固定有序盒或素数原子。\(F_{J,E'}(x)\) 按 \(n\mid x\) 的不同素数分解计数。KC 的第一轴取 \(m=x/n\)，第二轴取 \(n\)，两轴各自与 \(N\) 互素即可。**未要求 \(n\) 最小，也未要求 \((m,n)=1\)**。非平方自由的 \(x\) 也可以参与这项上界。每个 \(x\) 的合格 \(n\) 仍至多 \(1/j_0\) 个。

对触及相邻坐标相等边界的 \(E'\)，需重核第一轴小模扭和。固定 \(m\asymp M\ge N^\kappa\) 与任意子区间。将其定阶素因子各轴用公比 \(1+L^{-D'}\) 分格。碰到次序、盒面或乘积端点的格子，均落入
\(\big|\sum_i c_i\log p_i-b\big|\ll L^{-D'}\)
的有限个带。取非零的 \(c_i\)，固定其余乘积 \(r\le M^{1-c_0}\)，其中 \(c_0>0\) 固定。第 \(i\) 轴的整数候选数 \(\ll ML^{-D'}/r+1\)，其余乘积重数至多阶乘，故边界总成本 \(O(ML^{1-D'}+M^{1-c_0})\)。重复素因子也落在此带。连续积分可按同一宽度估计。

内部格数为固定对数幂。对主特征逐轴用素数定理，合成的有序积分是 \(\nu(E')\int dt/\log t\)，无额外阶乘。非主特征只需在一个素因子上用项目 GRH 的真素数特征和界，其余轴计数。因素因子均在 \(M\) 的固定正幂以上，任意固定网格精度均可吸收。删 \(p\mid N\) 有固定幂节省。与粗数项相减、相邻奇偶阶截断、最后用相位的总变差，即得标记独审 §2 的 CondM。这里的内部网格只用来验证第一轴，未给每个内部格另付 KC 误差。

外层仍用逐列独审 §3 的 \(O(L^{13})\) 个矩形和 \(O(NL^{-12})\) 边界代价，KC 合计 \(O(NL^{-17})\)。替换后用奇、偶阶 Bonferroni 分别作下上界。模数 \(nd\) 的大素因子 \(n\) 仍唯一，因为 \(d\) 的所有素因子 \(\le\exp(L^\zeta)\)，\(n\ge N^{j_0}\)。最大模数 \(N^{j_1+o(1)}\) 恰在逐列稿 (4) 范围内。因此 (10) 给
\[
 \mathcal T_{F_{J,E'}}(1)=
 \left(\nu(E')\int_J\frac{dt}{t(1-t)}+o(1)\right)
 \mathcal M(1)/L+O(NL^{-10}).
\]
该计算只要求固定 \(j_1<1/2\)，不能把上端无条件取至 \(1/2\)。

## 5　平衡区、完整覆盖与极限

用 (7) 上界含小素因子的总平方权，若 \(p^2\mid x,\ p>N^h\)，这样的 \(x\) 共 \(O(N^{1-h})\) 个。每个 \(N-x\) 至多含一个合法 \(q\)，余下商的 \(R(a)\le N^{o(1)}\)。由线性权的除数式，每一项至多 \(G\,d/\varphi(d)\)，项数 \(\le\tau(x)\)，故 \(W\le N^{o(1)}\)。平方因子总损 \(o(N/L^2)\)。

余下合数上先处理最小素因子 \(p>N^{1/2-\delta}\)。此时只有两枚素因子，\(p\le\sqrt N,\ (p,aN)=1\)，且 \(W=1\) 精确成立。由第 2 节的第二种上筛，
\[
 \text{这部分的总量}\ll_\eta
 \frac Z{\rho L^2}\sum_a w(a)\frac{R(a)}{V}
       \sum_{N^{1/2-\delta}<p\le\sqrt N}1/p
 \ll_\eta (\delta+o(1))N/L^2.
\]
末和为 \(-\log(1-2\delta)+o(1)\)。这里常数不随 \(h,\delta\downarrow0\) 发散。

其余平方自由合数阶数至多 \(1/h\)。在每个真实整数中取唯一最小因子 \(n\)，设 \(t=\log n/L,\ \mathbf v=\mathbf u(x/n)\)。此时 \(h\le t\le1/2-\delta,\ v_1\ge h,\ (1-t)v_1\ge t\)。归一化坐标用 \(t\) 替代 \(\log n/\log x\) 的偏移 \(O(1/L)\)。在此紧集上 \(W=w_\theta+o_h(1)\) 一致，\(w_\theta\) 是对所有有标号坐标连续对称的非负函数。先用有限粗网及 (10) 保证总质量 \(O_{h,\delta}(\mathcal M(1)/L)\)，可吸收一致误差。再取有限小矩形外覆盖，按 (10) 和 \(w_\theta\) 的上和计数。外覆盖中 \(n\) 偶尔非最小只会增大上界。令网格趋零时，相等面和盒面为零测集，含素数原子的 \(v_1=1\) 情形也成立。按最小因子拆分的密度为 \(dt\,d\nu(\mathbf v)/(t(1-t))\)，无标号重数。令 \(N\to\infty\) 后再加密，所有这些合数的上极限相对于 \(\mathcal M(1)/L\) 至多
\[
 \int_{\rm comp}w_\theta\,d\nu=1/\theta-1
\]
（半径稿平方等距，折线逼近见逐列独审 §5）。

由 (6) 扣去全部合数，得 \(\mathcal T_{1_{\mathbb P}}(1)/(\mathcal M(1)/L)\) 的下极限 \(\ge1-h/\theta^2-O_\eta(\delta)\)。固定 \(\theta\)，再依次令 \(h,\delta\downarrow0\)，逐列稿 (1) 给相同的上极限 1。由 (5) 校准未标记总量后，令 \(c\) 为 \(\Pi(q)-H/((q-1)L)>0\) 的指标，合用逐列稿 (1) 与本次原稿 (2)、(5)，正偏差总和至多 \((\epsilon+o_\epsilon(1))\mathcal M(1)/L\)。再令 \(\epsilon\downarrow0\)，由于有符号偏差总和为 \(o(\mathcal M(1)/L)\)，故绝对误差和为 \(o(N/(L\log Z))\)。每项主量 \(\ge A/(4L)\)，素数模数个数 \(\sim Z/\log Z\)，平均相对误差也趋零。

**可用边界。** 该结论仍限公用余类 \(N\bmod q\)，不能指定某一枚 \(q\) 或对每个 \(q\) 另选最坏余类。\(N=x+aq\) 中虽有两枚真素数 \(x,q\)，但 \(A/8\le a\le3A/4\) 且 \(A\to\infty\)，实际加项 \(aq\) 为合数。它不提供 \(a=1\) 的贡献。

**有限复算。** 用有理数取 \(N=14,30,42,70\)，\(Y=9,16,32\)，\(p\in\{3,5,7\},\ p\nmid N\)。对平方自由且互素的 \(s\le Y^2\)，两种独立展开共 1,676 个系数相符，遍历中含 3,892 个取整上端小于下端及 3,880 个等端点。对应 \(x\le250,\ (x,N)=1\) 共 990 次附加小素因子后的平方值均相符。取 \(1\le a\le21\) 及 \(p,\ell\in\{3,5,7,11,13,17,19\}\) 的合法组合，2,604 次禁根数检验均符合，包括 372 次 \(\ell=p\)。在 \(x\le500\) 的 210 个平方自由合数中，65 个有多于一个小于 \(\sqrt x\) 的素因子，说明 (10) 在非分离时确须按分解计重。有限复算不证明渐近式。
