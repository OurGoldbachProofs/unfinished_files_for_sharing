RIGOROUS_PARTIAL_RESULT

# C　指定平移的逐格检验与合并检验独立复核

**两份主结论均为 PASS。** [逐矩形稿](C-complete-kc-rank.zh.md) 使用项目采用的 Dirichlet GRH 取得每行真素数渐近，秩与分解代价的常数成立。[合并稿](C-complete-kc-aggregate.zh.md) 的三条不等式可独立用初等同余计算、素数定理和 Mertens 定理推出，无须 GRH。两稿控制的对象不同。第一稿在固定矩形上逐格近似，第二稿允许同一整数上的表示先合并，再检验全区间上的权。均未在 \(N-q\) 同时为素数的稀疏集合上得到所需控制。

| cycle122 与同机制续稿 | SHA-256 |
|---|---|
| [逐矩形稿](C-complete-kc-rank.zh.md) | `E6364164D93F65F78F96149996570E41C04C32396BDFC6DAFA8602BD66436362` |
| [合并稿](C-complete-kc-aggregate.zh.md) | `06C67260F21725BF12B6FE803149410050F303EB6F7A015FB86D209D571F2FB2` |

下文 \(L=\log N\)。有关 \(A=N^{o(1)}\) 的结论按满足该增长条件的参数族理解。多组时约束的是 \(\max_j A_j=N^{o(1)}\)，可令同一个幂次余量覆盖全部组。代价均按各组的上确界范数之积求和，不能将其解释为实际双线性误差的下界。

## 1　每行的素数计数与真实支撑

取偶数 \(N\)，\(-2N\le h\le-N\)，\(D=N-h\in[2N,3N]\)，\(a\in\mathcal A\subset[A,1.02A]\)，\((a,hD)=1\)。取原稿的共同整数区间 \(\mathcal J\)，记 \(Z=\#\mathcal J=N/(6A)+O(1)\)。对 \(z\in\mathcal J\)，
\[
 N/3\le q=h+az\le h+1.02(N/2-h)\le0.55N,\qquad
 0.45N\le x=N-q\le2N/3 .
\]
由于 \(x=D-az\)，\((x,D)=1\iff(z,D)=1\)。这将列支撑缩到共同集合 \(\mathcal Z\)。记 \(\rho=\varphi(D)/D\)，
\[
 \sigma=\sum_{\substack{e\mid D\\ (e,h)=1}}\frac{\mu(e)}{\varphi(e)}
 =\prod_{\substack{p\mid D\\ p\nmid h}}\frac{p-2}{p-1}.
\]
因 \(D,h\) 同奇偶，\(2\) 不出现在末积。逐素数相除有
\[
 \frac{\sigma}{\rho}
 =\prod_{\substack{p\mid D\\ p\nmid h}}\left(1-\frac1{(p-1)^2}\right)
 \prod_{\substack{p\mid D\\ p\mid h}}(1-1/p)^{-1}\ge
 \prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0 .
\]
对 \(p\le L\) 用 Mertens，\(p>L\) 用 \(\#\{p\mid D:p>L\}\ll L/\log L\)，得 \(\rho\gg1/\log L\)。因此 \(\sigma\gg1/\log L\)。列数由容斥给 \(|\mathcal Z|=\rho Z+O(\tau(D))\)。

**素数等差数列输入。** 核对全特征前缀估计第 14–17 行（SHA-256 `262EC800AE687A420C5FDA4A1D7D5264E540B6B136DF4973A7EC7101281C79B4`）及原定义第 513–519 行（SHA-256 `285A0EBECE810BA737448290810446D21CEABDB12B3E75EAA91A374E41057EA5`）。前缀含右端，系数是 \(\chi(n)\Lambda(n)\)，主特征主项为 \(X\)，其他为零。同文件第 1350 行的 GRH 量词覆盖所有非零模数和特征。估计没有另加模数不超过前缀长度的限制。

固定 \(a\) 后，\(e\mid z\) 恰对应 \(q\equiv h\bmod ae\)，实区间为
\[
 I_a=[h+a(N/3-h)/A,\ h+a(N/2-h)/A],
 \qquad |I_a|=aN/(6A).
\]
若 \(e\mid D,\ (e,h)=1\)，则 \((h,ae)=1\)。取两段前缀之差，单位类特征正交将所有误差之和除以 \(\varphi(ae)\)。由于 \(ae\le N^{1+o(1)}\)，对数因子 \(O(L^2)\)。去高次素数幂的代价也在 \(O(\sqrt N L^2)\) 内，端点恢复主项实长度只差 \(O(1)\)。故得
\[
 \sum_{q\in I_a,\ q\equiv h\ (ae),\ q\ {\rm prime}}\log q
 = |I_a|/\varphi(ae)+O(\sqrt N L^2).
\]
这是统一的绝对误差，即使某个 \(ae\) 的主项很小也可使用。若 \((h,e)>1\)，则任何匹配的真素数须整除 \(h\)，该项至多 \(O(L^2)\)。按 \(e\mid D\) 作 Möbius 反演，\((a,D)=1\) 使分母乘法分解，故
\[
 \sum_{z\in\mathcal Z}P_{a,z}\log(h+az)
 =\frac a{\varphi(a)}(Z+O(1))\sigma+O(N^{1/2+o(1)}).
\]
因 \(\max_a|a/\varphi(a)-1|=o(1)\) 且 \(\log q=L+O(1)\)，每行皆为 \((1+o(1))\sigma Z/L\) 个真素数。故 \(\|P\|_F^2=(1+o(1))K\sigma Z/L\)。这里每一行计 \(q=h+az\) 的真素数，不要求 \(z\) 或 \(x=N-q\) 为素数。同一 \(q\) 可以在不同行重复出现。

## 2　逐矩形的测试矩阵与 Gram

固定 \(0<\epsilon<1/4\)，取 \(Y=N^\epsilon,\ Q=N^{1/2-\epsilon},\ u=1/2-2\epsilon\)。设 \(C=aD\)。将 \(\mu^2(n)1_{(n,C)=1}/\varphi(n)\) 展为 \(1/n\) 与 \(g_C\) 的卷积。对 \(p\mid C\) 只有 \(g_C(p)=-1/p\) 非零，对 \(p\nmid C\) 有 \(g_C(p)=-g_C(p^2)=1/(p(p-1))\)，其余正次幂为零。于是
\[
 \sum g_C=\varphi(C)/C,\qquad
 \sum |g_C(n)|\log(2n)\ll
 \prod_{p\mid C}(1+1/p)
 \left(1+\sum_{p\mid C}\frac{\log p}{p}\right)
 \ll(\log L)^2 .
\]
末界用 \(\log C=O(L)\)，在 \(L\) 处分开。把调和和换为 \(\log t\)，卷积内所有 \(\log n\) 损失和 \(n>t\) 的补尾均由该绝对矩控制。两端相减得
\[
 H_a=\sum_{\substack{Y<d\le Q\\ (d,aD)=1}}\frac{\mu^2(d)}{\varphi(d)}
 =u\rho L\,\frac{\varphi(a)}a+O((\log L)^2)
 =(u+o(1))\rho L .
\]

取原稿测试 \(T_{a,z}=1_{(h+az,D)=1}\sum_{Y<d\le Q,(d,aD)=1}\mu(d)c_d(h+az)/\varphi(d)\)。若 \(q\) 素且 \(q\nmid D\)，则 \(q>Q\)，\(c_d(q)=\mu(d)\)，测试值为 \(H_a\)。每行 \(q\mid D\) 的真素数例外只有 \(O(1)\) 个。

计算 \((TT^*)_{ab}\)。在 \(\mathcal J\) 上对 \((z,D)=(h+az,D)=(h+bz,D)=1\) 三次反演。再用
\[
 c_d(v)=\sum_{s\mid d,\ s\mid v}\mu(d/s)s .
\]
每组线性同余各自的斜率对自身模数可逆，合并后若相容就是一个剩余类，故实际计数与 \(Z\) 倍完整密度相差至多 1。每对行的取整误差
\[
 \ll\tau(D)^3\left(\sum_{d\le Q}\frac{\sum_{s\mid d}s}{\varphi(d)}\right)^2
 \ll Q^2N^{o(1)}=N^{1-2\epsilon+o(1)}.
\]
完整平均中模 \(D\) 的三个限制与其余模数互素，可单独计算密度 \(\kappa_{ab}\)。当 \(a=b\) 时每个 \(p\mid D\) 排除 \(z=0,-h/a\)，在 \(p\mid h\) 时重合，故 \(\kappa_{aa}=\rho\sigma\)。

其余部分用既约加法频率。因 \((a,d)=(b,f)=1\)，\(at/d=bt'/f\bmod1\) 强迫 \(d=f\)，此时 \(t'\equiv a\bar b t\bmod d\)。常数相位之和为 \(c_d(h(b-a))\)，由乘单位 \(\bar b\) 不改变 Ramanujan 和得到。于是
\[
 (TT^*)_{ab}=Z\kappa_{ab}
   \sum_{\substack{Y<d\le Q\\ (d,abD)=1}}
    \frac{\mu^2(d)c_d(h(b-a))}{\varphi(d)^2}
    +O(N^{1-2\epsilon+o(1)}).
\]
对角分母和为 \(H_a\)。非对角 \(w=h(b-a)\ne0,\ \log|w|\le(1+o(1))L\)，乘上 \(d^{1/2}\) 后的绝对级数为
\[
 \prod_{p\mid w}\left(1+\frac{\sqrt p}{p-1}\right)
 \prod_{p\nmid w}\left(1+\frac{\sqrt p}{(p-1)^2}\right)
 \ll\exp(O(\sqrt L)).
\]
故非对角完整平均至多 \(Y^{-1/2}\exp(O(\sqrt L))\)。由 \(K\le 2A+1=N^{o(1)}\)，对每行求绝对和，非对角及取整误差相对 \(J_0=u\rho^2\sigma ZL\) 的比例至多
\[
 O_\epsilon\!\left(
 \frac{K N^{-\epsilon/2}\exp(O(\sqrt L))}{\rho^2\sigma L}
 +\frac{K N^{1-2\epsilon+o(1)}}{\rho^2\sigma ZL}\right)=o(1).
\]
因此同一个测试矩阵满足 \(TT^*=J_0({\rm Id}+o_{\rm op}(1))\)。

## 3　秩与分解代价的常数

由前两节，
\[
 \begin{aligned}
 \|T\|_{\rm op}&=(1+o(1))\sqrt{J_0},\qquad
 \|T\|_F=(1+o(1))\sqrt{KJ_0},\\
 \langle T,P\rangle&=(u+o(1))\rho\sigma KZ,\qquad
 \|T\|_F\|P\|_F=(\sqrt u+o(1))\rho\sigma KZ .
 \end{aligned}
\]
相关系数确为 \(\sqrt u+o(1)\)。令 \(E\) 投影到 \(B\) 的列空间，\(\alpha=\|(1-E)P\|_F/\|P\|_F\le\delta\)，\(\beta=\|ET\|_F/\|T\|_F\le(1+o(1))\sqrt{\operatorname{rank} B/K}\)。分解为投影与正交补两份并各用 Cauchy，
\[
 \sqrt u+o(1)\le\beta\sqrt{1-\alpha^2}+\alpha\sqrt{1-\beta^2}
 =\sin(\arcsin\alpha+\arcsin\beta).
\]
两个角的和在 \([0,\pi]\)，故其值至少为 \(\arcsin(\sqrt u-o(1))\)，无须假定在正弦的递增半区。固定 \(\delta<1/\sqrt2\)，先取 \(\epsilon\) 使 \(u>\delta^2\)，即得
\[
 \sqrt{\operatorname{rank}B/K}
 \ge\sqrt u\sqrt{1-\delta^2}-\delta\sqrt{1-u}-o(1).
\]
先取 \(N\) 的下极限，再令 \(\epsilon\downarrow0\)，故秩比例下界为 \((\sqrt{1-\delta^2}-\delta)^2/2-o(1)\)。特别 \(\delta=0\) 时保证至少 \((1/2-o(1))K\)，并未推出满秩。

对复分解 \(B=\sum_j\gamma_j c_j^{\mathsf t}\)，每项内积绝对值至多 \(\|T\|_{\rm op}\sqrt{K|\mathcal Z|}\|\gamma_j\|_\infty\|c_j\|_\infty\)。而
\[
 \Re\langle T,B\rangle\ge(\sqrt u-\delta-o(1))\|T\|_F\|P\|_F,\qquad
 \frac{\|T\|_F\|P\|_F}{\|T\|_{\rm op}\sqrt{K|\mathcal Z|}}
 =(1+o(1))\sqrt{\frac{\sigma K}{\rho L}} .
\]
同样取极限，得到原稿 (3) 的 \(1/\sqrt2-\delta-o(1)\)。若 \(0\le B\le P\) 且保留至少 \(\eta\sum P\)，删掉 \(q\mid D\) 只损失 \(O(K)=o(\sum P)\) 的质量，其余每项测试值均为 \(H_a\)。故归一化内积至少 \(\eta\sqrt u-o(1)\)，给出 \(\eta/\sqrt2-o(1)\)。无需将这种下权强行改成相对平方误差条件。

## 4　合并后的大素因子分布

现在重新置 \(I=[N/4,3N/4]\cap\mathbb Z\)，\(0<|h_j|\le2N,\ \mathcal A_j\subset[A_j,2A_j]\)，\(A_j\ge1\)。允许各组全部系数随 \(N\) 变动。记 \(C_j=\|\gamma_j\|_\infty\|c_j\|_\infty\)，\(F(q)\) 为原稿所有项在同一 \(q\) 上的有号和。可删去空组。取固定 \(0<\lambda<\beta<1/2\) 和 \(N^\lambda<p\le N^\beta\) 的素数。

先在全部合并后的偏差上选补偿相位 \(v_p\)，模至多 1，使
\[
 \sum_p\left|\sum_{q\in I}F(q)(1_{p\mid q}-1/p)\right|
 =\sum_q F(q)T(q),\qquad
 T(q)=1_I(q)\sum_p v_p(1_{p\mid q}-1/p).
\]
再单独处理一组 \(h,A,\gamma,c\)。置 \(U_{a,z}=T(h+az)\)。所有非零列满足 \(|z|\le3N/A\)，任意两行的支撑交集为一个整数区间或空集，长度 \(O(N/A)\)。这一点也容许负列和零列。

在 \(2A<N^\lambda\) 下所有 \(a,b\) 都是所取素数的单位。不同素数 \(p,r\) 时两个中心化指标的完整平均为零，四项同余计数的总取整误差 \(O(1)\)。同一素数时两个根 \(-h/a,-h/b\bmod p\) 重合恰当 \(p\mid h(a-b)\)，完整平均为
\[
 \frac{1_{p\mid h(a-b)}}p-\frac1{p^2}.
\]
对角总平均 \(O_{\lambda,\beta}(1)\)。当 \(a\ne b\)，\(h(a-b)\ne0\)，且 \(|h(a-b)|\le2NA\)，其中只含 \(O_\lambda(1)\) 枚大于 \(N^\lambda\) 的素因子。非对角总平均由这些 \(1/p\) 和全部 \(1/p^2\) 两项给 \(O_\lambda(N^{-\lambda})\)。每对行另有 \(O(N^{2\beta})\) 的取整误差。求算子范数，
\[
 \|UU^*\|_{\rm op}
 \ll_{\lambda,\beta} (N/A)(1+AN^{-\lambda})+A N^{2\beta}
 \ll_{\lambda,\beta}N/A .
\]
末步只要求 \(2A<N^\lambda,\ A^2N^{2\beta}\le N\)，故此处的正幂范围正确。乘上 \(\|\gamma\|_2\ll\sqrt A\|\gamma\|_\infty\) 及上述有效列的 \(\ell^2\) 范数 \(\ll\sqrt{N/A}\|c\|_\infty\)，得该组 \(O_{\lambda,\beta}(C_jN/\sqrt A)\)。逐组加和即合并稿 (1)。

若对每个 \(p\) 的整列实部和非正，且 \(\Re\sum_I F\ge bN/L\)，则每个绝对偏差至少 \(bN/(pL)\)。求和用 \(\sum_p1/p=\log(\beta/\lambda)+o(1)>0\)，给
\[
 \sum_j C_j\gg_{\lambda,\beta,b}\sqrt{A_*}/L,\qquad A_*=\min_j A_j.
\]
若 \(q\in I,\ p\mid q\)，则 \(q>p\) 故为合数。因而逐点有号素数下权足够满足列条件。这里的偏差是合并函数 \(F\) 在 \(q=0\bmod p\) 的分布，与第 1 节的真素数等差数列估计分属两个不同问题。

## 5　合并后的平方误差与公因子

此处恢复 \(\max_j A_j=N^{o(1)}\)。取 \(u=1/2-2\epsilon>\delta^2\)，\(Y,Q\) 如前。定义单个测试
\[
 W(q)=1_I(q)\sum_{Y<d\le Q}\frac{\mu(d)c_d(q)}{\varphi(d)},\qquad
 H=\sum_{Y<d\le Q}\frac{\mu^2(d)}{\varphi(d)}=uL+O(1).
\]
第 2 节中卷积参数取 1，则绝对对数矩为常数。两份 \(W\) 同频率配对给 \(\|W\|_2^2=|I|H+O(Q^2N^{o(1)})\)。在 \(I\) 中每个真素数上 \(W=H\)。普通素数定理给 \(\|1_{\mathbb P}\|_2^2=(1+o(1))|I|/L\)，这里全部范数限于 \(I\)。于是满足相对平方误差 \(\delta\) 时
\[
 \Re\langle W,F\rangle
 \ge (u-\delta\sqrt u-o(1))|I|\gg_\delta N.
\]
若 \(F\) 在 \(I\) 中只支撑于素数且 \(\Re\sum_I F\ge bN/L\)，则直接有 \(\Re\langle W,F\rangle\ge HbN/L\gg_b N\)。

对固定一组，\(V_{a,z}=W(h+az)\)。有贡献的 \(d\) 一定平方自由，故令 \(e=(d,a)\mid\operatorname{rad}(a),\ f=d/e\)，有 \((f,a)=1\)。反之 \(e\mid\operatorname{rad}(a),\ (f,a)=1\) 且 \(f\) 平方自由时，\(d=ef\) 唯一。因 \(c_e(h+az)=c_e(h)\)，有
\[
 V_{a,z}=1_I(h+az)
 \sum_{\substack{Y/(2A)<f\le Q\\ (f,a)=1}}
 \frac{\mu(f)c_f(h+az)}{\varphi(f)}w_a(f),\qquad
 w_a(f)=\sum_{\substack{e\mid\operatorname{rad}(a)\\ Y<ef\le Q}}
 \frac{\mu(e)c_e(h)}{\varphi(e)}.
\]
即使 \((a,h)>1\) 也成立。因 \(|c_e(h)|\le\varphi(e)\)，\(|w_a(f)|\le\tau(a)\le D_A\)。与第 2 节相同的既约频率配对给每对行的完整平均
\[
 \sum_{\substack{Y/(2A)<f\le Q\\ (f,ab)=1}}
 \frac{\mu^2(f)c_f(h(b-a))}{\varphi(f)^2}w_a(f)\overline{w_b(f)} .
\]
对角至多 \(O(D_A^2 L)\)，非对角至多 \(O(D_A^2(2A/Y)^{1/2}\exp(O(\sqrt L)))\)，各自乘以实际交区间整点数 \(O(N/A)\)。每对行取整误差 \(O(D_A^2 Q^2N^{o(1)})\)，从而
\[
 \|VV^*\|_{\rm op}\ll D_A^2 \frac NA
 \left(L+A(2A/Y)^{1/2}\exp(O(\sqrt L))
           +A^2N^{-2\epsilon+o(1)}\right)
 \ll D_A^2 NL/A .
\]
所以全部组给 \(|\langle W,F\rangle|\ll N\sqrt L\sum_j D_{A_j} C_j A_j^{-1/2}\)。按 \(\tau(a)\ll_\omega a^\omega\) 对任意固定 \(0<\omega<1/2\)，有
\[
 \sum_j C_j\gg_{\delta,\omega} A_*^{1/2-\omega}/\sqrt L .
\]
若所有标记的约数个数有固定上界，则可取 \(\omega=0\)。只在素数上有值的实部总量版本，把常数依赖的 \(\delta\) 换成 \(b\) 即可。该节用普通素数定理和显式的有限同余计数，没有借用第 1 节的 GRH 估计。

## 6　实际标记与适用边界

对原 KC 声明第 20–24、40–41 行（SHA-256 `42C79BD2231E06E238F60CBD5585ED8CE0A8AB814CC6C910BBCBC1DDF5B97074`），末列可取任意 \(|c(z)|\le1\)。除数 \(a\) 在标记集合内求和，声明未把独立的任意 \(\gamma(a)\) 列为输入。因此矩形稿给的是放宽后的分解类别上的必要成本。

设 \(k\) 固定，相邻 \(\lambda_i\) 至少七倍，\(P_i=e^{\lambda_i}\)，只取 \(P_i<p_i\le(1+1/(100k))P_i\)。各段互斥且含于 KC 原带。乘积比不超过 \(e^{1/100}<1.02\)。删去整除 \(hD\) 的素数损失 \(O(L)\) 枚，远少于任何一段的 \(P_i/\lambda_i\)，故 \(K\asymp_k\prod_i P_i/\lambda_i\)。固定 \(k\)、\(\lambda_1\ge(\log D)^\alpha\)、\(\lambda_k\le(\log D)^\beta\) 给 \(K=N^{o(1)}\) 且 \(K/L^C\to\infty\) 对每个固定 \(C\) 成立。又 \(a/\varphi(a)=1+o(1)\) 一致，\(\sigma/\rho\gg1\)。所以第 3 节的成本下界超过所有固定对数幂。合并稿中全带切为 \(O(L)\) 个倍长段即可，每个标记 \(\tau(a)=2^k\)，各段的最小尺度仍超过所有固定对数幂。段数损失不能抵消第 4、5 节的成本。

这些结论没有把矩形强行限制到 \(x=mn\) 的某一指定稀疏子集，也没有说明按三角不等式得到的预算等于实际误差。尤其合并稿下权版本要求在整列上的实部条件。若只对 \(N-q\) 也为真素数时的合数 \(q\) 施加符号限制，现有测试缺少乘子 \(1_{\mathbb P}(N-q)\)。此外 \(h=0\) 会使不同行的 \(h(b-a)\) 恒为零，非对角节省失效。不能据此推出所有可能的去标记方法都失败。

## 7　有限恒等式复算

采用 Python 有理数进行以下独立复算。所有周期平均都用直接遍历的值对照频率公式，未用渐近近似。

* 逐矩形取 \((N,h)=(12,-12),(12,-15),(16,-21),(20,-30),(24,-44)\)，取 \(1\le a,b\le13\) 中与 \(hD\) 互素的行，分母 \(2\le d\le7\) 平方自由且与相应 \(aD\) 互素。在 \(D\) 与所有所取分母的最小公倍数周期内，核对了 190 对 Gram 元素及各行局部因子。
* 合并稿取 \(A=6,\ 6\le a,b\le12,\ h=-13,-6,3,5,12,30\)，\(Y=2,\ Q=11\)。在周期 2310 中核对了 97,020 个公因子拆解后的行值及 294 对 Gram 元素。
* 同一组行与平移另取 \(p,r=13,17,19\)，逐个遍历最小公倍数周期，核对了 2,646 个中心化相关值。

上述各项均相符，仅用于核对有限恒等式及重数。本次未编译或重新验收主仓证明链，没有外部提交。
