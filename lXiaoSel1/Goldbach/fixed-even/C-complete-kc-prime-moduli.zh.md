# C　大素数模数上的固定增长余类，单独恢复相对精度

依赖项目 Dirichlet GRH 与 [逐列稿](C-complete-kc-columns.zh.md) 的 KC 输入。沿用 [普通模数稿](C-complete-kc-moduli.zh.md) 的全部参数、素数带和乘积记号，特别地
\[
 L=\log N,\quad I=[N/4,3N/4],\quad H=N/2,\quad
 e^{L^\gamma}\le A\le N^{1/2-\eta},\quad Z=N/A,\quad
 \rho=\varphi(N)/N .
\]
\(0<\gamma<1,\ 0<\eta<1/2\) 固定，\(N\) 为充分大偶数。取
\(\mathcal Q_{\rm p}=\{Z<q\le2Z:q\text{ 素数},\ q\nmid N\}\)。结论为
\[
 \boxed{\displaystyle
 \sum_{q\in\mathcal Q_{\rm p}}
       \left|\#\{x\in I:x\text{ 素数},\ x\equiv N\bmod q\}
                  -\frac{H}{(q-1)L}\right|
             =o_{\gamma,\eta}\left(\frac{N}{L\log Z}\right).}      \tag{1}
\]
故每个这样的 \(N\)，除 \(o(Z/\log Z)\) 个素数模数外均有相对渐近。这里 \(\log Z\asymp L\)，不能由全体模数的绝对误差直接推出 (1)。

## 1　标记和末列的设置

考察 \(0\le c(q)\le1\) 支撑在 \(\mathcal Q_{\rm p}\)。设 \(\mathcal B\) 为普通模数稿的所有标记带组下的无重乘积集合，\(V=\sum_{b\in\mathcal B}1/b\)，\(R(a)=\sum_{b\in\mathcal B,b\mid a}1\)，\(\max b=A^{o(1)}\)。记
\[
 \begin{aligned}
 \mathcal T_F(c)&=\frac1V\sum_{b\in\mathcal B}
    \sum_{\substack{q\in\mathcal Q_{\rm p},\ (u,N)=1\\u\ge1,\ x=N-buq\in I}}
            c(q)F(x),\\
 \mathcal M(c)&=\frac1V\sum_{b\in\mathcal B}
    \sum_{\substack{q\in\mathcal Q_{\rm p},\ (u,N)=1\\u\ge1,\ N-buq\in I}}
            c(q)\mathfrak S_{Nuq}.
 \end{aligned}
\]
因为 \(q>\sqrt N\)，每个 \(z=uq\le N\) 至多有一枚符合条件的素因子 \(q\)，故末列权 \(C(z)=\sum_{q\in\mathcal Q_{\rm p},q\mid z}c(q)\) 至多为 1。可直接对每组标记应用逐列稿，以 \(C\) 为末列权，再按组求和除以 \(V\)。组数与 \(V\) 同阶，不损失对数幂。由 [普通模数稿 (6)](C-complete-kc-moduli.zh.md) 及素数定理，
\[
 \mathcal M(c)=H\sum_{q\in\mathcal Q_{\rm p}}\frac{c(q)}{q-1}
             +O_B(NL^{-B}),\qquad
 \mathcal M(1)\sim \frac{H\log 2}{\log Z}.                        \tag{2}
\]
误差对固定 \(B>0\) 成立。删除 \(q\mid N\) 只去掉至多一枚该尺度的素数。

## 2　去标记的方差及两条线性式上界

对每个 \((a,N)=1,\ A/8\le a\le A\)，有一致上界
\[
 \#\{q\in\mathcal Q_{\rm p}:N-aq=x\in I\text{ 素数}\}
       \ll \frac{aN}{\varphi(aN)}\,\frac{Z}{L^2}.                \tag{3}
\]
还要用第二个版本。固定 \(0<\delta<1/10\)，若
\(N^{1/2-\delta}<p\le\sqrt N\) 为素数且 \((p,aN)=1\)，则
\[
 \#\{q\in\mathcal Q_{\rm p}:N-aq=pv\in I,\ v\text{ 素数}\}
       \ll_\eta \frac{aN}{\varphi(aN)}\,\frac{Z}{pL^2}.           \tag{4}
\]
为说明常数，(3) 用变量 \(q\) 上的 \(q,N-aq\)。在 (4) 写 \(q=q_0+pt\)，其中 \(a q_0\equiv N\bmod p\)，变量 \(t\) 上用 \(q_0+pt,(N-aq_0)/p-at\)。两段可分别放宽到长 \(U=Z\) 和 \(Z/p\) 的区间，后者至少 \(N^\eta\)。在奇素数 \(\ell\nmid aN\)（第二式再排除 \(\ell=p\)）上各有两个不同根，例外处至少一个根。套用 [步长稿第 4 节](C-complete-kc-step.zh.md) 的平方权计算，筛半径 \(U^{1/20}\)，实际计入的两枚素数均大于该半径。整数取整误差 \(O(U^{6/20})\)，主项
\[
 \ll\frac U{\log^2 U}\prod_{\ell>2,\ \ell\mid aNp}
                                      \frac{\ell-1}{\ell-2}
 \ll\frac U{\log^2 U}\frac{aN}{\varphi(aN)} .
\]
(3) 中去掉额外的 \(p\)。最后一步用 \(\prod_{\ell>2}(1+1/(\ell(\ell-2)))<\infty\)。特别地 (4) 的常数不随 \(\delta\downarrow0\) 增大。

写 \(\Pi(q)=\#\{x\in I:x\text{ 素数},\ x\equiv N\bmod q\}\)。由 (3) 及普通模数稿的加权方差 (2)，
\[
 \left|\sum_{q\in\mathcal Q_{\rm p}}c(q)\Pi(q)
              -\mathcal T_{1_{\mathbb P}}(c)\right|
 \ll\frac Z{\rho L^2}
     \sum_{\substack{A/8\le a\le A\\(a,N)=1}}
       \frac a{\varphi(a)}\,|R(a)/V-1|+N^{o(1)}
 =o(N/L^2).                                                     \tag{5}
\]
这里 \(x\mid N\) 的例外按普通模数稿逐点删除。末等号用 Cauchy。后面还将使用同一估计给出的
\(\sum_{a\in[A/8,A],(a,N)=1}(a/\varphi(a))R(a)/V\ll \rho A\)。

## 3　总平方量与所有小素因子

为避免和 \(\rho=\varphi(N)/N\) 混淆，这里把逐列稿的平方半径参数记为 \(\theta\)，固定 \(0<\theta<1/4\)。置
\[
 Y=N^\theta,\quad H_C(t)=\sum_{r\le t,(r,C)=1}\frac{\mu^2(r)}{\varphi(r)},\quad
 G=H_N(Y),\qquad
 W(x)=G^{-2}\left(\sum_{\substack{r\le Y\\(r,N)=1}}
                     \mu(r)c_r(x)/\varphi(r)\right)^2 .
\]
逐列稿 (8) 的证明是对称误差估计，故
\[
             \mathcal T_W(c)=(1/\theta+o(1))\,\mathcal M(c)/L
                                     +O(NL^{-10}).             \tag{6}
\]
下面证明一条不需要 \(q\) 素性的辅助估计。固定 \(0<h<\theta/2\)，\(2\theta+h<1/2\)，置
\(D_h(x)=W(x)\sum_{p\mid x,\ p\le N^h}1\)，按不同素数计。则
\[
          \mathcal T_{D_h}(c)=(h/\theta^2+o_h(1))\,\mathcal M(c)/L
                                      +O_h(NL^{-10}).           \tag{7}
\]
同式在逐列稿任意 \(0\le C(z)\le1\) 的一组标记上也成立，使用该组相应的 \(\mathcal B,\mathcal M\)。

对 \(p\nmid N,\ p\mid x\)，\(c_p(x)=p-1\)，故 \(W\) 的内和折叠为
\[
           \sum_{\substack{Y/p<d\le Y\\(d,Np)=1}}
                         \frac{\mu(d)c_d(x)}{\varphi(d)} .
\]
把这个和平方并除以 \(G^2\)，记分母 \(s\) 的 Ramanujan 系数为 \(b_{p,s}\)，只支持平方自由 \(s\le Y^2,\ (s,Np)=1\)。按逐列稿 (9) 的同一分组，
\[
 G^2 b_{p,s}
   =\sum_{a b d=s}
       \frac{\mu(a)\mu(b)\prod_{\ell\mid d}(\ell-2)}
            {\varphi(a)\varphi(b)\varphi(d)^2}
       \left[
          H_{sNp}\left(\frac{Y}{d\max(a,b)}\right)
          -H_{sNp}\left(\frac{Y}{pd\min(a,b)}\right)
       \right]_+ .                                             \tag{8}
\]
方括号的正部来自两边共同因子的区间交。当 \(s\le L^D\) 时，两端自变量均大于 1。用 [逐矩形稿第 2 节](C-complete-kc-rank.zh.md) 的卷积估计，方括号等于
\[
        \rho\frac{\varphi(s)}s(1-1/p)\log p+O_D((\log L)^2).
\]
这是因为去掉 \(\log(\max(a,b)/\min(a,b))\) 至多损 \(\log s\)，空交时 \(\log p\le\log s\)。代入 (8)，有
\[
 G^2 b_{p,s}
 =\frac{\mu(s)}{\varphi(s)}\rho(1-1/p)\log p
     +O_D\left(3^{\omega(s)}(\log L)^2/\varphi(s)\right).         \tag{9}
\]

再乘 \(1_{p\mid x}=(1+c_p(x))/p\)。因 \((x,N)=1\)，只处理 \(p\nmid N\)。于是 \(D_h\) 在所需支撑上分母 \(r\) 的系数为
\[
      d_r=\sum_{\substack{p\le N^h\\ p\nmid Nr}}\frac{b_{p,r}}p
           +\sum_{\substack{p\le N^h\\p\mid r,\ p\nmid N}}
                                   \frac{b_{p,r/p}}p .
\]
只需平方自由 \(r,\ (r,N)=1\)。任意 \(s\) 有
\(|b_{p,s}|\le 3^{\omega(s)}/(\varphi(s)G)\)，由 (8) 即得。因此 \(d_r\) 满足逐列稿 (3)，\(T\le N^{2\theta+h}\)。当 \(r\le L^D\)，第二项是低阶项，因为其中 \(\log p\le\log r\)，且 \(p\varphi(r/p)\ge\varphi(r)\)。第一项用
\[
 \sum_{p\le N^h,\ p\nmid Nr}\frac{(1-1/p)\log p}{p}
                 =hL+O_D(\log L)
\]
（Mertens 及整除 \(Nr\) 的素数在 \(L\) 处分开）。故
\[
 G^2d_r=\frac{\mu(r)}{\varphi(r)}\rho hL
       +O_D\left(\frac{3^{\omega(r)}(\log L)^4}{\varphi(r)}\right).
\]
由 \(G=\rho\theta L+O((\log L)^2)\)，将逐列稿 (4)、(5) 及其第 4 节逐 \(z\) 的误差估计合用，主系数为 \(\rho^2 hL/G^2=(h/\theta^2+o(1))/L\)。这里第二个 \(\rho\) 来自把局部级数换成 \(\mathfrak S_{Nz}\)。误差逐列为 \(O_D(K_z(\log L)^9/L^2)=o(M_z/L)\)，截断等其余费用可按该稿取 \(O(NL^{-10})\)。这证明 (7)。

## 4　粗合数的完整核算

以下要上界 \(\mathcal T_{W1_{\rm comp}}(1)\)。含 \(p\le N^h\) 的部分由 (7) 控制。若 \(p^2\mid x,\ p>N^h\)，则这样的 \(x\) 至多 \(O(N^{1-h})\) 个，\(N-x\) 最多允许一枚 \(q>\sqrt N\)，再付 \(R(a)\le N^{o(1)}\)。由 Ramanujan 和的除数式，\(|W(x)|\le N^{o(1)}\)（将 \(d\mid x\) 提出后每项仅有因子 \(d/\varphi(d)\) 与调和和），故平方因子总成本 \(o(N/L^2)\)。

剩下 \(x\) 平方自由、全部素因子大于 \(N^h\)。其阶数至多 \(1/h\)，且
\[
               W(x)=w_\theta(\mathbf u(x))+o_h(1)
\]
由逐列稿第 5 节，特别有 \(W(x)\ll_h1\)。先删去最小素因子 \(p>N^{1/2-\delta}\) 的合数，\(0<\delta<1/10\) 固定。此时 \(x=pv\) 只能有两枚素因子，且 \(p\le\sqrt N\)，\((p,aN)=1\)。由 (4)、(5) 后的乘数和界及 \(\sum_{N^{1/2-\delta}<p\le\sqrt N}1/p\ll \delta+o(1)\)，其加权总成本为
\[
               O_\eta\big((\delta+o(1))N/L^2\big).
\]
可取 \(\theta<1/4\) 如上，此区域所有非平凡除数大于 \(Y\)，故 \(W=1\)，常数不需依赖 \(h\)。

最后的区域不要求最小两素因子之间有固定空隙。为明确边界处理，将逐列稿第 3 节的矩形公式按下述形式使用。对固定紧区间 \(J\subset(0,1/2)\)，固定 \(m\) 的有序素因子盒 \(E'\)（最小坐标有固定正下界，或为单素数），以
\[
    F_{J,E'}(x)=\sum_{\substack{n\mid x,\ n\ {\rm prime}\\
                          \log n/L\in J}}1_{\{x/n\in E'\}}
\]
按分解计重。则
\[
  \mathcal T_{F_{J,E'}}(1)=
       \left(\nu(E')\int_J\frac{dt}{t(1-t)}+o(1)\right)
           \frac{\mathcal M(1)}{L}+O(NL^{-10}).                 \tag{10}
\]
这里不要求 \(n\) 是最小素因子。逐列稿 (7) 中该要求只用于把分解计数识别为指示。上界用相邻偶阶 Bonferroni 截断，端点网格及系数计算和下界相同。若 \(E'\) 接触相邻坐标相等的边界，第一列扭和仍按 [标记稿第 2 节 (3)](C-complete-kc-marked.zh.md) 验证。具体地，按 \(m\) 固定的素因子数在每个素数上作相对网格 \(1+L^{-D'}\)，剔除重复素因子的整数损失固定幂。顺序不定的接触格仅在相邻对数坐标距离 \(O(L^{-D'})\) 的带内，使用各轴素数定理乘积主密度和夹逼给任意所需对数精度。其余的盒端与乘积区间端同样处理，先按扭和所需的固定精度选 \(D'\)。网格数只为固定对数幂，故非主特征仍由 Siegel–Walfisz 吸收。为 (10) 只须 KC 两列原有的 \(m,n\) 分段计费，验证扭和的内部网格不另外调用 KC。

对每个固定合数阶，在 \(t=\log n/L,\ \mathbf v=\mathbf u(x/n)\) 的坐标中，余下实际整数取 \(n\) 为唯一最小素因子。比较极限区域
\[
 h\le t\le 1/2-\delta,\qquad
                (1-t)v_1\ge t .
\]
真实坐标与此区域的边界相差 \(O_h(1/L)\)。以有限小矩形从外覆盖，允许 \(n\) 偶尔不是最小者，只会增大上界。用 (10) 及 \(w_\theta\) 的上和估计，再令网格趋零。相等边界为零测度，允许 \(E'\) 的素数原子，且 \(t,\mathbf v\) 始终远离零。因 \(dt\,d\nu(\mathbf v)/(t(1-t))\) 在该区域正是全有序模型，所有这些区域合计至多
\[
        \left(\int_{\rm comp} w_\theta\,d\nu+o_{h,\delta}(1)\right)
                      \frac{\mathcal M(1)}L
        =\big(1/\theta-1+o_{h,\delta}(1)\big)\frac{\mathcal M(1)}L .
\]
此处上和的 \(o(1)\) 按上极限理解，先固定网格后取 \(N\to\infty\)，再加密网格。总量有界也可由 (10) 对有限粗网覆盖得到。末等号是 [平方等距式](C-complete-half.zh.md) 及素数原子权 1。

## 5　校准

由于 \(W=1\) 在素数上，从 (6) 扣除第 4 节的全部费用，结合 (2)，得到
\[
 \liminf_{N\to\infty}\frac{\mathcal T_{1_{\mathbb P}}(1)}{\mathcal M(1)/L}
            \ge 1-h/\theta^2-O_\eta(\delta).
\]
这里 \(\theta\) 先固定，\(h,\delta\) 可独立趋零。另一方面，逐列稿 (1) 对每个 \(0\le c\le1\) 给
\[
          \mathcal T_{1_{\mathbb P}}(c)\le
                (1+\epsilon)\mathcal M(c)/L+O_\epsilon(NL^{-8}).
\]
由 (2)、(5) 先校准 \(c=1\)，再取正偏差的指示，最后令 \(\epsilon\downarrow0\)，即得 (1)。

这里的 \(q\) 与 \(x\) 都是真素数，但 \(N=x+aq\) 中 \(a\asymp A\to\infty\)。不能把 (1) 中的 \(q\) 放到 \(I\) 而令 \(a=1\)。没有证明指定偶数是两个素数之和。本页没有作 Lean 编译或优先性判断。
