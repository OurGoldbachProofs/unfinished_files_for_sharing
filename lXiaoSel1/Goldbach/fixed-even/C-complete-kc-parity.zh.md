# C　稀层所需的精度与单位商的完整转移

沿用 [Vaughan 逐列稿](C-complete-kc-vaughan.zh.md) 的固定偶数、区间及对数权。这里用项目 Dirichlet GRH、该稿引用的 Davenport 估计、普通大筛和素数的 Bombieri–Vinogradov 定理。本文是对若干已得分布结论的逻辑检验。所构造的两列都不要求支撑在真素数上，既不是真素数反例，也没有否定使用真素性本身的后续方法。

## 1　两列与检验范围

记 \(L=\log N,\ \ell=\log L,\ I=[N/4,3N/4],\ H=N/2,\ m=N-x\)。取
\[
 y=e^{\ell^2},\qquad Y=e^{\sqrt L},\qquad
 V_0=\prod_{\substack{p\le y\\p\nmid N}}(1-1/p),\qquad
 g=N/\varphi(N).
\]
对 \(m\in I\)，置
\[
 W(m)=g V_0^{-1}1_{(m,N)=1}1_{\forall p\le y,\ p\nmid N:\ p\nmid x},
 \qquad
 \Delta(m)=W(m)\lambda(m)1_{P^-(m)>Y},\qquad W_1=W+\Delta,
\]
其中 \(\lambda(n)=(-1)^{\Omega(n)}\)。由 Mertens 与 \(\sum_{p\mid N,p>y}1/p\ll L/y\)，有 \(0\le W_1\le 2W\ll\ell^2\)。两列模拟的是 \(1_{x\ {\rm prime}}\log x\)，活动余类用 \(x=N-m\) 书写。对每个素数 \(m\in I\)，均有 \(W_1(m)=0\)。

对 \(F=W,W_1\) 同时有下列结论，\(J\subset I\) 为任意实区间，取 \((d,N)=1\) 时使用 \(x\equiv N\bmod d\)。

1. 对每个预先给定的对数幂精度，按 [Vaughan 稿 (1)](C-complete-kc-vaughan.zh.md) 选择足够的固定带数与足够大的起始带下限，用 \(F(az)\) 替换 \(T_z(J)\) 中的真素数权，该稿 (1) 仍成立。这里 \(a\) 为标记乘积。事实上对每个标记乘积及每个 \(z\) 都有 \(\Delta(az)=0\)。
2. 对任意固定 \(A>0\)，有
\[
 \sum_{d\le\sqrt N\,e^{-\ell^4}}
 \max_{(r,d)=1}\sup_{J\subset I}
 \left|\sum_{\substack{x\in J\\x\equiv r\bmod d}}F(N-x)
                   -\frac{|J|}{\varphi(d)}\right|\ll_A NL^{-A}.       \tag{1}
\]
3. 对每个固定 \(\gamma>0\) 及所有 \(d\le N/e^{L^\gamma},\ (d,N)=1\)，令 \(X=N/d\)，有
\[
 \sum_{\substack{m\in J\\d\mid m}}F(m)
 =\frac{|J|}{\varphi(d)}+O_A(X L^{-A})+O(X\ell^2/\sqrt L).          \tag{2}
\]
最后一个误差仅 \(F=W_1,\ Y<X<\exp(B_A\sqrt L\,\ell)\) 需要，\(B_A\) 为足够大的固定数。故在 [大模数稿](C-complete-kc-moduli.zh.md) 和 [大素模稿](C-complete-kc-prime-moduli.zh.md) 所取倍长段上，甚至逐模均有相对于 \(H/\varphi(d)\) 的 \(o(1)\) 精度。这里的大模数只检验指定的 \(N\) 类。
4. 对任意固定 \(K,A>0\)，\(1\le a\le L^K,\ (a,N)=1\)，取真实对数权定义
\[
 U_a(F)=H^{-1}\sum_{\substack{q\ {\rm prime}\\a q\in I}}F(aq)\log q,\qquad
 M_a=\mathfrak S_{Na}/a .
\]
有
\[
 U_a(W)=M_a+O_{K,A}(L^{-A}/a),\qquad
 U_a(W_1)=1_{a>1}U_a(W).                                          \tag{3}
\]
即使对所有 \(2\le a\le L^K\) 一次性补足任意对数幂精度，仍能把整个单位商抹去。

下面说明遗漏的质量具体转到了哪里。对素数 \(q\nmid N\) 置
\[
 E_q=\sum_{\substack{m\in I,\ q\mid m\\m/q>1}}\Delta(m),\qquad
 t_q=\frac{\log(N/q)}{\sqrt L}.
\]
记 \(\rho\) 为 Dickman 函数，\(\rho(u)=1\) 于 \([0,1]\)，且 \(u\rho'(u)=-\rho(u-1)\) 于 \(u>1\)。本稿的精度结论为
\[
 \boxed{\begin{aligned}
 \frac{\sum_{a\le t_q\le b} (\log q) E_q}{H\mathfrak S_N}
     &\longrightarrow\rho(a)-\rho(b) &&(1\le a<b<\infty),\\
 \frac{\sum_q(\log q)(E_q)_+}{H\mathfrak S_N}
     &\longrightarrow1,\qquad
 \frac{\sum_q(\log q)(E_q)_-}{H\mathfrak S_N}\longrightarrow0 .
 \end{aligned}}                                                   \tag{4}
\]
其中 \(z_\pm=\max(\pm z,0)\)，所有和限于上述素数 \(q\le3N/4\)。尤其 \(1\le t_q\le2\) 一段承接了 \(\log 2\) 倍单位商质量。在承接超额的每个模数上相对偏差都趋零，累计的单侧超额却恰好达到单位商的全额。

## 2　轮筛底权与小商

按需要的误差指数选 \(j=\lceil C\ell\rceil\)，截断 \(p\le y,\ p\nmid N\) 的包含排除，所用平方自由模数 \(h\le y^{j+1}\le e^{O_C(\ell^3)}\)。凡下文出现这种截断，包含排除的下一阶非负和控制逐点误差。按 \(1/p\) 或 \(1/(p-1)\) 求和时，其尾由
\[
  \frac{(\sum_{2<p\le y}1/(p-1))^{j+1}}{(j+1)!}
\]
控制，可以省任意指定 \(L\) 的幂。

先对 \(W\) 计算任意单位类 \(x\equiv r\bmod d\)，\(X=N/d\ge e^{L^\gamma}\)。可暂略去 \(p\mid N,\ p>y\)，成本至多 \(O(\ell^2 L(X/y+1))\)，其中 \(p\mid d\) 时没有成本。剩余条件正是 \(x\) 不被任何 \(p\le y\) 整除。用上面的截断，算术级数中 \(h\mid x\) 的条件在 \((h,d)=1\) 时密度 \(1/h\)，其余为零。全部取整损失 \(e^{O_C(\ell^3)}\)。主系数为
\[
 g V_0^{-1}\prod_{p\le y,\ p\nmid d}(1-1/p)
        =\frac{d}{\varphi(d)}(1+O(L/y)).
\]
故 \(W\) 满足 (2) 而无需最后一项，甚至在任意单位类成立。对 (1) 的范围按 \(d\) 求和亦得所要上界。

标记列上 \((m,N)=1\) 自动满足。在 \(p\le y,\ p\nmid N\) 上截断，全部行的截断误差至多
\[
 gV_0^{-1}\sum_{x\in I}\tau(N-x)
     \binom{\#\{p\le y:p\mid x,\ p\nmid N\}}{j+1}
      \ll_A NL^{-A}.
\]
这是 [Vaughan 稿 §4](C-complete-kc-vaughan.zh.md) 同样的 Cauchy 估计，二项式由 \(\tau(x)\) 控制且其总和有阶乘尾。用 \(1_{h\mid x}=h^{-1}\sum_{t\mid h}c_t(x)\) 展开，Ramanujan 系数绝对值至多 \(gV_0^{-1}O(L)/t\)。对 \(t\le R=L^{D_0},\ (t,N)=1\) 是
\[
                g\mu(t)/\varphi(t)+O_E(L^{-E}),
\]
因为 \(R<y\)，按 \(j-\omega(t)\) 截断的余项仍能任意压小。先按 [逐列稿 (4)、(5)](C-complete-kc-columns.zh.md) 选 \(D_0\)，后定 \(E,C\) 和起始带下限。由这两式得所需标记列绝对误差，\(\Delta\) 对这些列逐项为零。

以后还需一条素数求和。对 \((u,N)=1,\ 1\le u\le N\)，区间 \(J'\subset [Y, N]\) 最高端点为 \(Z\)，且 \(up\in I\) 于所有 \(p\in J'\)，有
\[
 \sum_{p\in J'\ {\rm prime}}(\log p)W(up)
   =\mathfrak S_{Nu}|J'|+O_A(ZL^{-A}).                            \tag{5}
\]
删去 \(p\mid N\) 至多付 \(O(L\ell^2)\)。对 \(r\le y,\ r\) 素数且 \(r\nmid Nu\)，筛掉 \(p\equiv N\bar u\bmod r\)，其余小素数条件自动。截断后，项目 GRH 的单位类素数定理逐项给 \(O(\sqrt Z L^2)\)，合计 \(e^{O_C(\ell^3)}\sqrt Z L^{O(1)}\) 可以吸收。主系数
\[
  g V_0^{-1}\prod_{\substack{r\le y\\r\nmid Nu}}
        (1-1/(r-1))
       =\mathfrak S_{Nu}(1+O(L/y))
\]
由逐素数相乘得出，\(r>y\) 的未校正部分对 \(r\mid Nu\) 用 \(O(L)\) 个因子，其余用 \(\sum_{n>y}n^{-2}\)。取 \(u=a\le L^K,\ J'=I/a\) 证明 (3) 的主项。\(a>1\) 时含 \(Y\) 以下的素因子，故 \(\Delta(aq)=0\)，这给出其余断言。

## 3　有号项对低模数的检验

令
\[
 b(n)=\lambda(n)1_{(n,N)=1}1_{P^-(n)>Y},\qquad b(1)=1 .
\]
此函数完全乘法。对每个 \(A>0\) 可取固定 \(B,D\) 足大，使得
\[
 \begin{split}
 e^{B\sqrt L\,\ell}\le X\le N,\quad Q=\sqrt X L^{-D}
 \quad\Longrightarrow\quad
 \sum_{s\le Q}\tau(s)^2
     \max_{c\bmod s}\sup_{J'\subset[X/4,3X/4]}
     \left|\sum_{\substack{n\in J'\\n\equiv c\bmod s}}b(n)\right|
         \ll_A X L^{-A}.                                         \tag{6}
 \end{split}
\]
这里包括非单位类。以下给出推导以检查依赖。

先去掉 \(\tau(s)^2\)。令 \(k=(s,c)\)，写 \(s=kd\)。若 \(b(k)=0\) 则该项为零。其余以 \(n=kv\) 化为 \(v\) 的单位类和，尺度 \(Z=X/k\ge\sqrt X\)，模数限制 \(d\le Q/k\le\sqrt Z L^{-D}\)。放宽为对 \(k\) 求和只需 \(\sum_{k\le Q}X/k\ll XL\)。因此只证单位类版本，允许 \(Z\ge e^{(B/2)\sqrt L\,\ell}\)。

主特征所需的是对 \(d\le\sqrt Z\) 一致的
\[
 \sup_{J''\subset [Z/4,3Z/4]}
          \left|\sum_{v\in J'',(v,d)=1}b(v)\right|\ll_E ZL^{-E}.
\]
记 \(\mathcal P\) 为所有 \(p\le Y\) 及 \(p\mid Nd\)。左侧系数等于 \(\lambda*h\)，其中 \(h\) 是仅含 \(\mathcal P\) 中素因子的平方自由数的指标。由 \(\lambda(n)=\sum_{j^2\mid n}\mu(n/j^2)\) 和 [Davenport 估计的调用](C-complete-kc-vaughan.zh.md) 得 \(\sum_{n\le z}\lambda(n)\ll_F z(\log z)^{-F}\)。卷积中 \(h\) 的变量不超过 \(\sqrt Z\) 时用此式，因 \(\log Z\gg\sqrt L\)，取 \(F\) 足够大。其余由
\[
 \sum_u h(u)u^{-1+1/\sqrt L}\ll L^{C_0},\qquad
            Z^{-1/(2\sqrt L)}\le L^{-B/4}
\]
控制，\(C_0\) 绝对，第一式用 \(p^{1/\sqrt L}\le e\) 于 \(p\le Y\)，较大素因子至多 \(O(L)\) 枚。因此先按所需精度取 \(B\) 足够大即可。主特征再求和只损 \(\sum_{d\le\sqrt Z}1/\varphi(d)\ll L\)。

非主部分在 \(b(v)\) 上乘 \(\log v\)，最后分部求和。使用精确恒等式
\[
        b(v)\log v=\sum_{r w=v} b(r)\Lambda(r)b(w).
\]
\(w=1\) 的部分在此区间内除掉 \(p\mid N\) 与高次素数幂后为负的素数对数权。普通 Bombieri–Vinogradov 定理在 \(d\le\sqrt Z L^{-D}\) 对最大单位类和移动端点给任意预定精度，因 \(\log Z\gg\sqrt L\) 可将 \((\log Z)^{-2E}\) 换作 \(O_E(L^{-E})\)，再取足 \(D\)。主特征中心化只多付 \(O(L^{O(1)})\) 的整除例外及素数定理误差。高次幂及 \(p\mid N\) 直接按每模 \(O(\sqrt Z L^2)\) 付费，能由 \(L^{-D}\) 吸收。

当 \(w>1\) 时，非零项的 \(r,w\) 均大于 \(Y\)。用比例 \(1+L^{-M}\) 的区间切成矩形，\(M\) 先按所需精度固定。穿过两个移动乘积端点的部分按每模
\[
 O\big(L(ZL^{-M}/d+1)+L(ZL^{-M}+1)/\varphi(d)\big)
\]
控制，因为每个整数上卷积绝对值之和不超过 \(\log v\)。内格共有 \(O(L^{2M+2})\) 个，按 [乘积集合稿 §2](C-conditioned-rows.zh.md) 处理。具体地，对 \(r\asymp R,\ w\asymp W'\)，\(RW'\asymp Z\)，非主特征按 \(d=jt\) 分解，\(t>1\) 为导子，\((r w,j)=1\) 吸入两列，外乘 \(1/\varphi(j)\)。当 \(t\le L^{D_1}\)，项目 GRH 给 \(b(r)\Lambda(r)\) 的非主扭和 \(O(\sqrt R L^2+L^2)\)，其中高次幂按绝对值，删 \(p\mid Nj\) 直接计费。\(R\ge Y/2\) 支付任意对数损失。当 \(t\asymp T>L^{D_1}\)，本原特征大筛和 Cauchy 给每个 \(j\) 在未乘外因子前的上界
\[
 L^{O(1)}\left(\frac ZT+\frac Z{\sqrt R}
                  +\frac Z{\sqrt {W'}}+T\sqrt Z\right).
\]
先取 \(D_1,D\) 足大，\(T\ll\sqrt Z L^{-D}\)，故可支付所有格、导子倍长段及 \(\sum_j1/\varphi(j)\) 的损失。内格的估计可以全数相加，统一于选取的端点。证毕无除数权的版本。最后每模绝对上界 \(O(X/s)\)，而 \(\sum_{s\le X}\tau(s)^4/s\ll L^{16}\)，以 Cauchy 和预留精度得到 (6)。

对 (1) 的 \(\Delta\)，将 \(p\le y,\ p\nmid N\) 的筛截于 \(j\) 阶。截断误差由第 2 节单位类的下一阶计数控制，因为 \(|b|\le1\)。内项要求 \(x\equiv r\bmod d,\ x\equiv0\bmod h\)。相容时 \(m\) 位于一个模 \(s=[d,h]\) 的余类，可能非单位。由于
\[
 s\le\sqrt N e^{-\ell^4} e^{O_C(\ell^3)}
                      \le\sqrt N L^{-D},
\]
每个 \(s\) 的来源至多 \(\tau(s)^2\) 个，由 (6) 即得。

对 (2) 取 \(m=dv,\ X=N/d\)。若 \(b(d)=0\)，则无有号项。否则 \(b(dv)=b(d)b(v)\)。当 \(X\ge e^{B\sqrt L\,\ell}\) 时 \(h\le e^{O_C(\ell^3)}\le\sqrt X L^{-D}\)。在 \((h,d)=1\) 的情形，\(v\equiv N\bar d\bmod h\)，其余情形没有解。用 (6) 及截断即得任意预定精度。当 \(X\le Y\) 时 \(v\in[X/4,3X/4]\) 大于 1 且小于 \(Y\)，故有号项为零。其间用
\[
       \#\{v\le X:P^-(v)>Y\}\ll X/\log Y\qquad (X\ge Y)
\]
和 \(\sup W\ll\ell^2\)。此粗数界也可直接对所有 \(p\le Y^{1/10}\) 作 Selberg 上筛，平方权半径 \(Y^{1/10}\)，主分母 \(\sum_{r\le Y^{1/10}}\mu^2(r)/\varphi(r)\gg\log Y\)，取整误差 \(O(Y^{1/5}L^{O(1)})\)。这就证明 (2)。

## 4　大素模的有号转移

固定 (2) 中足以给出 \(A=5\) 的常数 \(B=B_5\)。对 \(q\nmid N\) 素，\(X=N/q\ge e^{B\sqrt L\,\ell}\)，式 (2) 的证明给 \(|E_q|\ll X L^{-5}\)，因为不可能有 \(m=q\)。这部分乘 \(\log q\) 求和总量 \(o(N)\)。若 \(X\le Y\)，非单位商无贡献。若 \(Y<X<4Y\)，用粗数界得 \(|E_q|\ll\ell^2 X/\sqrt L\)，因为要求 \(m/q>1\)。这个固定倍长段合计 \(o(N)\)。

其余 \(4Y\le X\le e^{B\sqrt L\,\ell}\) 上设 \(t=\log X/\sqrt L\)。此时 \(q>Y\)，且所有 \(v\in [X/4,3X/4]\) 均大于 1。在这一段将证明一致公式
\[
       E_q=\frac{H\mathfrak S_N}{q\log X}
          \left(\rho(t-1)+O_B\big(\ell^2/\sqrt L\big)\right).     \tag{7}
\]
对每个 \(v\)，符号是 \(-\lambda(v)\)。先以 \(\log v\) 加权，将 \(v\) 展成有序的 \(j+1\) 枚 \(Y\) 以上素数之积，标出最后一枚的对数。无重复时由对称性权因子为 \(1/j!\)。有重复时同一式给出的权小于等于原权的绝对值，而含大素数平方的 \(v\) 数至多 \(O(X/Y)\)，总误差 \(O(X\ell^2 L/Y)\)。于是写 \(u=p_1\cdots p_j,\ p_i>Y,\ (u,N)=1\)，所得和为
\[
 \sum_{j\ge0}\frac{(-1)^j}{j!}
   \sum_{p_1,\ldots,p_j}
     \sum_{\substack{p>Y\ {\rm prime}\\X/4\le up\le3X/4}}
                      (\log p)W(qup)
       +O(X\ell^2 L/Y).
\]
空积 \(u=1\)。对内和用 (5)，其中参数为 \(qu\)，满足 \(qu\le N/Y\) 且 \((qu,N)=1\)。因其素因子都大于 \(Y\)，可将 \(\mathfrak S_{Nqu}\) 换为 \(\mathfrak S_N\)，相对误差 \(O(L/Y)\)。用
\[
 \sum_{j\ge0}\frac1{j!}
   \left(\sum_{Y<p\le X}1/p\right)^j\ll t
\]
吸收所有内和误差。主项可补回 \(p_i\mid N\) 的情形，代价 \(O(\mathfrak S_N X t L/Y)\)。故加权和等于
\[
 \mathfrak S_N\int_{X/4}^{3X/4}
 \left(\sum_{j\ge0}\frac{(-1)^j}{j!}
       \sum_{\substack{p_i>Y\\\prod p_i<z/Y}}
             \frac1{\prod p_i}\right)dz + O_A(X L^{-A}).         \tag{8}
\]

对 \(Y<p\le X\) 用坐标 \(s=\log p/\sqrt L\)，测度 \(\sum_p p^{-1}\delta_s\) 的每个前缀与 \(ds/s\) 在 \([1,t]\) 上相差 \(O(1/\sqrt L)\)，由 Mertens 倒数和或分部求和得到。逐个坐标替换，固定其余坐标时限制为一个前缀，故第 \(j\) 项绝对误差
\[
      \ll \frac{j}{j!\sqrt L}
              (\log t+O(1/\sqrt L))^{j-1},\qquad j\ge1.
\]
总误差 \(O(t/\sqrt L)\)。因此 (8) 括号内的主项为
\[
 D(w)=\sum_{j\ge0}\frac{(-1)^j}{j!}
       \int_{\substack{s_i>1\\\sum_i s_i<w}}\prod_i\frac{ds_i}{s_i},
 \qquad w=\frac{\log z}{\sqrt L}-1\ge0 ,
\]
零阶项定为 1，个别端点不影响积分。于 \(0\le w\le1\) 有 \(D(w)=1\)。对 \(w>1\) 作 \(s_i=w v_i\)，逐个下端 \(1/w\) 求导，给 \(wD'(w)=-D(w-1)\)，故 \(D=\rho\)。为核验符号，递推积分得 \(w\rho(w)=\int_{w-1}^w\rho(v)\,dv\) 于 \(w\ge1\)。若有第一个零，右侧仍严格为正，矛盾。因此 \(0<\rho\le1\)，且 \(w\rho(w)\le1\)，\(\rho\) 递减到零且 Lipschitz 常数不超过 1。于是 \(\rho(w)=\rho(t-1)+O(1/\sqrt L)\)。

将 \(\log v\) 换为 \(\log X\) 的成本由粗数界至多 \(O(\ell^2 X/\sqrt L)\)。用 \(H/q=X/2,\ t\le B\ell,\ \mathfrak S_N\gg1\)，得 (7)。特别在紧子段 \(1<t\le b\) 离开 1 时，右侧主项系数有固定正下界。

最后用素数定理和分部求和。在整个 \(4Y\le X\le e^{B\sqrt L\,\ell}\) 上，
\[
        \sum_q\frac{\log q}{q\log(N/q)}
              \ll 1+\log(B\ell).
\]
故 (7) 的误差可在绝对值下求和为 \(o(H\mathfrak S_N)\)。主项非负。对任意子段 \(a\le t_q\le b\) 与上述范围相交，归一化主项与
\[
       \int_{\max(a,1+\log4/\sqrt L)}^{\min(b,B\ell)}
                        \rho(t-1)\frac{dt}{t}
\]
相差 \(o(1)\)，空交时积分取零。确实 \(\sum_{q\le z}(\log q)/q=\log z+O(1)\)，而 \(\rho(t-1)/\log(N/q)\) 随 \(q\) 单调，大小 \(O(1/\sqrt L)\)。排去 \(q\mid N\) 的影响可忽略。上式在固定段收敛至 \(\rho(a)-\rho(b)\)，在整个范围趋于 1。结合其余模数段的绝对误差，(4) 成立。

## 5　可用之处与边界

对所有 \(q\) 的带符号总和另有核验。恒等式 \(\log m=\sum_{q^j\mid m}\log q\) 中，\(j\ge2\) 在 \(\Delta\) 上总计 \(O(N\ell^2 L/Y)\)。由 (1) 的 \(d=1\) 分部求和，\(\sum_{m\in I}\Delta(m)\log m=o(N)\)。在 \(m=q\) 的素数部分由 (3) 恰少 \(H\mathfrak S_N+o(N)\)。故全部 \(m/q>1\) 的有号净值必为 \(H\mathfrak S_N+o(N)\)。仅靠恒等式无法推出 (4) 的位置和负部小量。

两列在任意固定 \(0<\gamma<1/2\) 的 [空带条件](C-complete-kc-empty.zh.md) 下，全部标记之外的修正仅有 \(\sum|\Delta|\ll N\ell^2/\sqrt L=o(HP_0)\)。实际条件总量也可用 (2) 的任意对数幂精度和该稿第 1 节的截断求出。条件投影由第 1 节第 1 项的标记估计、条件总量与同样的非丰富层覆盖得到。这里比较的是分布结论，两列自身均不具备真素数的逐点取值。特别是 [空带稿 (3)](C-complete-kc-empty.zh.md) 关于真素数支撑的最大总变差不在本对照的模拟范围内。

若在固定过渡段 \(1<a<b<\infty\) 证明实际真素数相对 \(W\) 的正超额严格小于 (4) 对应质量，即可排掉本组对照。只在这一段获得节省还没有排除别处的补偿。要以有号总和直接推出指定偶数的中段表示，必须控制所有可能补偿的总成本。若只把总成本重新写成恒等式中其余项之和再假设其严格不足，逻辑上正是原中段目标。此处没有得到这一缺失的真实上界，也没有推出大模数任意单位类的分布定理。
