# C　给定步长时的真素数对均值

按本项目已采用的 Dirichlet GRH 推导。以下只调用 [平移稿第 2 节 (4)](C-complete-kc-shifted.zh.md) 的一维素数估计。没有使用该稿的斜率矩阵、未标记的二次型下界或对 \(N\) 的例外集结论。各处误差均对充分大的每个偶数 \(N\) 成立。

## 1　可直接使用的结论

置 \(L=\log N,\ I=[N/4,3N/4]\)，有序真素数对的对数权总和记为
\[
 B(M)=\sum_{\substack{p,q\in I\text{ 素数}\\p+q=M}}\log p\log q .
\]
取任意正整数 \(d\) 和实数 \(Z\ge1\)，要求
\[
                  dZ\le N/8,\qquad d Z^2\ge N L^{16}.             \tag{1}
\]
这蕴含 \(Z\ge8 L^{16},\ dZ\ge\sqrt N L^8,\ d\le N/(64 L^{16})\)。定义
\[
 S_d(N)=\frac{d}{\varphi(d)^2}\#\{r\bmod d:(r,d)=(N-r,d)=1\}
   =\prod_{\substack{p\mid d\\p\mid N}}\frac p{p-1}
    \prod_{\substack{p\mid d\\p\nmid N}}\frac{p(p-2)}{(p-1)^2}.       \tag{2}
\]
空积为 1。固定 \(s=1\) 或 \(-1\)。若 \(w\) 是支撑在 \((1/2,5/2)\) 内的固定光滑函数，或取 **任意区间 \(J\subset[1,2]\) 的硬指标**，则
\[
 \boxed{\displaystyle
 \sum_{z\in\mathbb Z} w(z/Z) B(N+s dz)
 = S_d(N) Z\int w(u)\big(N/2-dZu\big)\,du
         +O(NZ/L^2).}                                          \tag{3}
\]
光滑情形常数可依赖 \(w\)。硬指标情形常数绝对，允许实端点随参数改变、开闭任意、退化单点与空集。积分用实长度，左端只计整数，公式没有额外取整约定。对 \(w=1_{[1,2]}\) 主项为 \(S_d(N) Z(N/2-3dZ/2)\)。

特别地，对每一侧分别有 \(\gg Z\) 个 \(Z\le z\le 2Z\) 使 \(N+s dz\) 为偶数，且每一个均有
\[
                \gg S_d(N) N/L^2                              \tag{4}
\]
个两素数都在 \(I\) 内的有序表示。任意固定正长度子区间内也有相应结论，常数可依赖长度。本结论没有要求两个符号共享同一批下界良好的 \(z\)。

式 (2) 由中国剩余定理得到。若 \(p\mid d\)，模 \(p\) 须排除 \(0,N\)，两者重合当且仅当 \(p\mid N\)，提升至任意素数幂不改变该局部因子。若 \(2\mid d\) 因子为 2，所有 \(N+s dz\) 均为偶数。若 \(2\nmid d\)，奇数 \(z\) 的 \(B\) 恒为零，(3) 已包含此稀疏性。此时也可在主项中看到约一半的偶数 \(z\) 补偿了局部因子 2。无需 \((d,N)=1\)。一致有
\[
 0<c_0=\prod_{p>2}\big(1-(p-1)^{-2}\big)\le S_d(N)
   \le d/\varphi(d)\ll L,
\]
末界用 \(d/\varphi(d)\le\zeta(2)\sum_{j\mid d}1/j\)。

## 2　剥去主项，保留格点

写 \(\rho_r=1_{(r,d)=1}/\varphi(d)\)。在实区间 \(I\) 上置
\[
 \begin{aligned}
  dP_r(x)&=\sum_{p\in I,\ p\equiv r(d)}(\log p)\,\delta_p(dx),
   &dE_r(x)&=dP_r(x)-\rho_r\,dx,\\
  dQ_r(y)&=\sum_{q\in I,\ N-q\equiv r(d)}(\log q)\,\delta_{N-q}(dy),
   &dF_r(y)&=dQ_r(y)-\rho_{N-r}\,dy .
 \end{aligned}
\]
\(N-I=I\) 保证了同一实区间。对 \(x=p,\ y=N-q\)，整数 \(z\) 存在且唯一等价于 \(x\equiv y\bmod d\)，此时 \(z=s(x-y)/d\)。故 (3) 左端精确等于
\[
        \sum_{r\bmod d}\iint w\big(s(x-y)/(dZ)\big)\,dP_r(x)dQ_r(y). \tag{5}
\]
在两边都取 Lebesgue 主项，变量变换 \(u=s(x-y)/(dZ)\) 的绝对 Jacobian 为 \(dZ\)，两个区间交的实长度为 \(N/2-dZ|u|\)。在本支撑内 \(0<u<5/2\) 且 \(dZ\le N/8\)，此长度为正。再用 \(\sum_r\rho_r\rho_{N-r}=S_d(N)/d\)，恰得 (3) 主项。

以下记 \(\|w\|_1\ll1\)。对每个 \(t\in I\)，
\[
 \sum_r |E_r([N/4,t])|^2+\sum_r |F_r([N/4,t])|^2
       \ll N L^{10}.                                            \tag{6}
\]
这是 [平移稿 (3)](C-complete-kc-shifted.zh.md) 的 \(t_{\rm twist}=0\) 及乘法特征正交，前缀或后缀只须换 Perron 的截点。模数 \(d\le N/(64L^{16})<N/4\) 保证涉及的素数都是单位，证明中 \(d\) 只用到了 \(d\le N\) 的对数控制，毋须 \(d\le N^{1/2-\varepsilon}\)。给定一个 Lebesgue 变量后，其积分函数例如 \(x\mapsto\int_I w(s(x-y)/(dZ))dy\) 的上确界和总变差均为 \(O(dZ\|w\|_1)\)，后者由两端点的平移积分得到。因 \(\sum_r\rho_r^2=1/\varphi(d)\)，对 (6) 作 Cauchy 并分部积分，两条混合项总误差
\[
 \ll \frac{\sqrt N L^5}{\sqrt{\varphi(d)}}dZ
 \ll NZ\, L^{11/2}\sqrt{d/N}\ll NZ/L^{5/2}.                       \tag{7}
\]

## 3　两份误差相乘，硬窗夹逼

记 \(\mathcal E_r(v)=\int e(vx/N)dE_r(x)\)，\(\mathcal F_r(v)\) 同样定义，\(e(t)=\exp(2\pi i t)\)。前述 (4) 的特征和估计对 \(d\le N\) 有效，因对 \(\chi\) 的证明只用到 Dirichlet 级数在 \(\Re s>1/2\) 去极点后无零及 \(d\le N\) 的多项式增长。故当 \(|v|\le N\)，乘法 Parseval 给
\[
 \sum_r\big(|\mathcal E_r(v)|^2+|\mathcal F_r(v)|^2\big)
             \ll N (1+|v|) L^{10}.                               \tag{8}
\]
这里的 \(\mathcal F\) 只需把 \(v\) 换成 \(-v\)、乘模 1 常数并置换余数。具体地，\(\mathcal E\) 的单位类 Fourier 系数是素数扭和减去仅主特征有的积分，平方和等于所有特征误差平方和除以 \(\varphi(d)\)。非单位类上 \(E\) 恒为零，对 \(F\) 则先置换回 \(N-r\)。

先用光滑的 \(w\)。对 (5) 的双误差项作 Fourier 反演，令 \(v=sN\xi/(dZ)\)。在 \(|\xi|\le dZ\) 内对余数作 Cauchy，按 (8) 得
\[
 \ll \frac{N^2L^{10}}{dZ}
       \int_{\mathbb R}(1+|\xi|)|\widehat w(\xi)|d\xi .            \tag{9}
\]
其外由各测度总变差之和 \(O(NL)\)，付 \(O(N^2L^2\int_{|\xi|>dZ}|\widehat w|)\)。因 \(dZ\ge\sqrt N\)，固定光滑权的这项小于 1。式 (9) 为 \(O_w(NZ/L^6)\)，故结合 (7) 已证光滑版本。

设 \(J\subset[1,2]\) 为任意非空区间，取 \(\delta=L^{-3}\) 以及固定非负光滑核 \(\kappa\)，支撑在 \((-1,1)\)，积分 1。以 \(\kappa_\delta(x)=\delta^{-1}\kappa(x/\delta)\) 卷积把 \(J\) 向两端各扩张 \(\delta\) 所得区间的指标，得上包络 \(w_+\)。同样内缩得 \(w_-\)，不足长度时取零。逐点有 \(w_-\le1_J\le w_+\)（含开闭端点），且 \(\int(w_+-w_-)\ll\delta\)，\(\|w_\pm\|_1\ll1\)。均有
\[
 |\widehat w_\pm(\xi)|\ll_j(1+|\xi|)^{-1}(1+\delta|\xi|)^{-j}.
\]
因此 (9) 中的积分为 \(O(\delta^{-1})\)，外尾取 \(j=10\) 仍小于 1。两份主项之差 \(O(S_d(N)NZ\delta)\ll NZ/L^2\)。由 \(B\ge0\) 夹逼即得全部硬窗版本，空集平凡。

## 4　从均值推出许多真表示

只计偶数 \(M=N+s dz\)。置 \(D(M)=\prod_{p>2,\ p\mid M}(p-1)/(p-2)\)，有
\[
 B(M)\ll ND(M).                                                  \tag{10}
\]
为明确上界的均匀性，取 \(\mathcal R=N^{1/20}\)。对可能的第一素数 \(x\in I\)，每个 \(3\le p\le\mathcal R\) 须避开 \(0,M\bmod p\)，根数 \(\rho(p)=2-1_{p\mid M}\)。在这些素数支撑的平方自由数上置 \(g(p)=\rho(p)/p,\ h(p)=g(p)/(1-g(p))\) 并乘法延拓。令 \(G=\sum_{j\le\mathcal R}h(j)\)。按 [平方权计算](C-half-gap.zh.md) 取
\(\sum_{j\mid e,\ e\le\mathcal R}\lambda_e g(e)=\mu(j)h(j)/G\)，则倍数反演给 \(\lambda_1=1,\ |\lambda_e|g(e)\le1\)。对 \(x\) 取 \((\sum_{e\mid x(M-x)}\lambda_e)^2\) 上界。主项为 \(|I|/G\)，由 \(1/g((e,f))=\sum_{j\mid(e,f)}1/h(j)\) 得到。根类取整总误差 \(\ll\sum_{e,f\le\mathcal R}ef\,\rho([e,f])\ll\mathcal R^6\)。
令 \(y=\mathcal R^{1/12}\)，独立以概率 \(g(p)\) 选入 \(3\le p\le y\)，乘积的对数期望至多 \(2\sum_{p\le y}(\log p)/p\le4\log y\)（用阶乘的对数）。故至少一半质量落在乘积 \(\le\mathcal R\)，给出
\[
 G\ge\tfrac12\prod_{3\le p\le y}(1-g(p))^{-1}
 \gg \frac{(\log y)^2}{D(M)}.
\]
这里用 \(1-2/p\le(1-1/p)^2\)，并在 \(p\mid M\) 处补回 \((p-2)/(p-1)\)。乘 \(L^2\) 即得 (10)。

对 \(Z\le z\le 2Z\)，因 \(p\mid d\) 时 \(p\mid M\) 等价于 \(p\mid N\)，(2) 给
\[
 D(M)\ll S_d(N)\prod_{p>2,\ p\mid M,\ p\nmid d}\frac{p-1}{p-2}.
\]
乘积内 \(p>Z\) 的贡献 \(\ll\exp(O(L/Z))\ll1\)。其余平方后展开，令 \(b(p)=((p-1)/(p-2))^2-1\ll1/p\)，在 \(2<p\le Z,\ p\nmid d\) 的平方自由乘积上乘法延拓，含 \(b(1)=1\)。每一乘积 \(j\) 都只能在 \(z\bmod j\) 的一个类上整除 \(M\)。于是
\[
 \sum_{Z\le z\le 2Z}D(N+s dz)^2
 \ll S_d(N)^2\sum_j b(j)(Z/j+1)
 \ll S_d(N)^2 Z.
\]
首个 Euler 乘积由 \(\sum_p p^{-2}<\infty\) 有界，另一项由 Mertens 倒数和为 \(O((\log(2Z))^{O(1)})\)。奇数 \(M\) 时 \(B(M)=0\)，故 (10) 及此式给 \(B\) 的二矩 \(\ll S_d(N)^2N^2Z\)。由 (3) 的一矩 \(\gg S_d(N)NZ\)，先扣去 \(B<c S_d(N)N\) 的项（固定充分小 \(c>0\)），再用 Cauchy 得余下至少 \(\gg Z\) 项。每对的权至多 \(L^2\)，即证 (4)。

## 5　参数边界

例如 \(Z=16L^{16},\ d=\lfloor N/(8Z)\rfloor\) 对充分大的 \(N\) 满足 (1)，可使总偏移数只有对数幂量级。这时偏移的实际距离为 \(dZ\asymp N\)。若要求 \(d=1\)，则 \(Z\ge \sqrt N L^8\)。两种范围都保留了算术平均。若 \(J\) 只含一个格点，式 (3) 的绝对误差至少是该点典型尺度 \(N\) 的发散倍数，不能推出正性。\(d=0\) 时 (1) 不成立，(5) 的同余分解和变量替换均失效。即使改变中心使某个 \(z\) 恰好对应指定偶数，(4) 也没有指定落在哪个 \(z\)。因此这里没有证明单个给定偶数由两个素数表示。
