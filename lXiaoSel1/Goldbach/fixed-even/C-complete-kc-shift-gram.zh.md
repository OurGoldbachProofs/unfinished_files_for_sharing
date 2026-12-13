# C　共用平移的真素数二阶矩及反射项的精确反演

本页使用项目的 [Dirichlet 全特征前缀估计](C-complete-kc-vaughan-independent.zh.md) 及其对 Dirichlet 函数的解析推论。给出两个检验。把真素数放在同一族平移上，所有不同标记之间的相关都可按绝对误差消去，保留的对角能量可以区分真素数与 [奇偶对照](C-complete-kc-parity.zh.md)。把第二列换成真正的反射素数后，同一计算会精确还原指定点，并没有独立确定它的符号。

## 1　结论和归一化

令 \(N\) 为充分大偶数，\(L=\log N\)。固定 \(0<\beta<1/2,\ \beta<\eta<1-\beta\)，取
\[
 W=\prod_{p\le L/10}p=N^{1/10+o(1)},\quad H=N^{1/5},\quad
 M=e^{3L^\beta},\quad y=e^{L^\eta},\quad
 V=\prod_{p\le y}(1-1/p).
\]
在 \(I=[N/3,2N/3]\) 上置
\[
 P(n)=(\log n)1_{\mathbb P}(n),\quad
 U(n)=V^{-1}1_{P^-(n)>y},\qquad F(n)=P(n)-U(n).
\]
取实非零 \(\psi\in C_c^\infty((1/3,2/3))\)，并记 \(f(n)=\psi(n/N)F(n)\)，在 \(I\) 外延零。固定非负 \(w\in C_c^\infty((1,2))\)，\(\int w=1\)。对 \(1\le a,b\le M,\ (ab,W)=1\)，记
\[
 \mathcal B_{a,b}(f,g)=\frac{W\sqrt{ab}}{H}
   \sum_{\substack{h\in\mathbb Z\\W\mid h}} w(h/H)
          \sum_{z\in\mathbb Z} f(h+az)\overline{g(h+bz)} .
\]
允许 \(a,b\) 含重复素因子或有公因子。\(g\) 可为任意支撑在 \(I\) 上且 \(|g|\le L^{C_0}\) 的复列，\(C_0>0\) 固定。对任意固定 \(C>0\)，有一致公式
\[
 \boxed{\displaystyle
 \mathcal B_{a,b}(f,g)=
         1_{a=b}\sum_n f(n)\overline{g(n)}
                    +O_C\!\left(N e^{-C L^\beta}\right).}          \tag{1}
\]
常数还依赖已固定的参数和光滑函数。\(g\) 可以因 \(a,b,N\) 而异，不能再任意依赖 \(h,z\)。归一化以后 (1) 可对至多 \(M^2\) 对标记累加，先将 \(C\) 增加 7 即可。

写 \(J=\int \psi(u)^2\,du>0\)。特别有
\[
 \begin{aligned}
 \sum_n f(n)^2
    &= N\left((L-V^{-1})J+\int\psi(u)^2\log u\,du\right)
                      +O_C(N e^{-C L^\beta}),\\
 \mathcal B_{a,b}(f,\check f)
    &=1_{a=b}\left(R_\psi(N)-\mathfrak S_N N J\right)
                      +O_C(N e^{-C L^\beta}),                    \tag{2}
 \end{aligned}
\]
第二式要求 \(\psi(u)=\psi(1-u)\)，并记
\[
  \check f(n)=f(N-n),\qquad
  R_\psi(N)=\sum_{n\in I}\psi(n/N)^2 P(n)P(N-n).
\]
这里的 \(\mathfrak S_N\) 为通常哥德巴赫奇异级数。两式中第一项的归一化量级为 \(NL\)，第二项的待测差在 \(N\mathfrak S_N\) 尺度。

## 2　全频平方估计

以下记 \(T=N^{21/25}\)。对任意整数 \(1\le s\le MW\)，其素因子假设都不超过 \(y\)。对光滑 \(\Psi\) 支撑在固定的 \((1/4,3/4)\) 内，允许对每个固定 \(j\) 有
\(\|\Psi^{(j)}\|_\infty\le\exp(O_j(L^\beta))\)。则对每个固定 \(C>0\)，
\[
 \boxed{\displaystyle
 \sum_{\chi\bmod s}\int_{-T}^{T}
    \left|\sum_{n\ge1}\Psi(n/N)F(n)\chi(n)n^{it}\right|^2dt
             \ll_C N^2 e^{-C L^\beta}.}                           \tag{3}
\]
此处 \(P,U,F\) 按原式在正整数上定义，后文应用时 \(\Psi\) 都含 \(\psi\)。

先列一个不需算术假设的混合大筛估计。对 \(c_n\) 支撑在 \([N/4,3N/4]\)，有
\[
 \sum_{\chi\bmod s}\int_{-T}^T
     \left|\sum_n c_n\chi(n)n^{it}\right|^2dt
      \ll (sT+NL)\sum_n|c_n|^2.                                  \tag{4}
\]
由特征正交只剩 \(n\equiv n'\bmod s,\ (nn',s)=1\)。对角系数 \(2T\varphi(s)\)，非对角按每行 \(\ll\varphi(s)\sum_{j\le N/s}N/(js)\)。用 \(2|c_n c_{n'}|\le|c_n|^2+|c_{n'}|^2\) 即得。尤其 \(sT\le N^{.94+o(1)}\)。

对 \(\chi\bmod s\) 包括非本原特征，写 \(\delta_\chi=1_{\chi\ {\rm principal}}\)。由项目的前缀
\(\sum_{n\le x}\Lambda(n)\chi(n)=\delta_\chi x+O(\sqrt x\log^2(2sx))\)
得到在 \(\sigma\ge .51\) 至 \(2\) 上
\[
  -\frac{L_\chi'}{L_\chi}(\sigma+iu)
  =\frac{\delta_\chi}{\sigma+iu-1}
                         + O(\log(2s(2+|u|))).                   \tag{5}
\]
为说明全频依赖，前缀的 Mellin 积分先排除 \(\Re z>1/2\) 的零点。令 \(D_\chi(z)=L_\chi(z)((z-1)/(z+1))^{\delta_\chi}\)。在以 \(2+iu\) 为心、半径 \(1.499\) 的圆盘中，它解析且非零，周期求和给 \(|D_\chi|\ll s(2+|u|)\)。在中心由绝对收敛的 Euler 级数选 \(\log D_\chi\) 的有界分支。用 Borel–Carathéodory 缩到半径 \(1.495\)，再用 Cauchy 估计缩到 \(1.49\) 即得 (5)。此论证只用固定的圆盘间距。

于是对 \(|t|\le T\)，有
\[
 \sum_n P(n)\Psi(n/N)\chi(n)n^{it}
       =\delta_\chi\int_0^\infty\Psi(x/N)x^{it}\,dx
                              + O(N^{.51+o(1)}).                 \tag{6}
\]
先用 \(\Lambda(n)\)，对 \(-L_\chi'/L_\chi(z-it)\) 的 Mellin 积分移至 \(\Re z=.51\)，只有主特征在 \(z=1+it\) 的留数。(5) 与 \(\widehat\Psi_{\rm Mellin}(z)\ll_j e^{O_j(L^\beta)}(1+|\Im z|)^{-j}\) 足以控制水平段和新竖线。再去高次素数幂，误差 \(O(\sqrt N L^2 e^{O(L^\beta)})\)。这里没有用会额外损失 \(1+|t|\) 的直接分部求和。

对 \(U\) 先把所有 \(p\le y\) 的包含排除截到 \(j_0=\lceil L^\beta\rceil\) 阶。截断后的列记为 \(U_0\)。模数至多
\[
   D_0=y^{j_0+1}=\exp(O(L^{\eta+\beta}))=N^{o(1)}.
\]
记 \(E(n)=\binom{\#\{p\le y:p\mid n\}}{j_0+1}\)。由 \(E\le\tau(n)\)，
\[
 \begin{aligned}
 |U-U_0|&\le V^{-1}E(n),\\
 \sum_{n\le N}E(n)&\le N\,
      \frac{(\sum_{p\le y}1/p)^{j_0+1}}{(j_0+1)!}
                    \ll N\exp(-c_\beta L^\beta\log L),\\
 \sum_{n\le N}E(n)^2
    &\le\Big(\sum_{n\le N}E(n)\Big)^{1/2}
                   \Big(\sum_{n\le N}\tau(n)^3\Big)^{1/2}.
 \end{aligned}
\]
\(\sum\tau^3\ll NL^7,\ V^{-1}\ll L^\eta\)。由 (4)，截断的总平方损失比 (3) 的目标还小。不可对 \(N^{.94+o(1)}\) 量级的频率和特征逐一硬付这一误差。

对 \(d\mid n\) 的内项，若 \((d,s)>1\) 则扭和为零。否则在模 \(ds\) 上按余类求和，满足 \(d\mid n\) 的主密度为 \(1/d\)，特征均值为 \(\delta_\chi\varphi(s)/s\)。更确切地，
\[
 \sum_{n\ge1,\ d\mid n}\Psi(n/N)\chi(n)n^{it}
  =\frac{\delta_\chi\varphi(s)}{sd}
          \int_0^\infty\Psi(x/N)x^{it}\,dx+O(N^{-10})
                    \quad (d\le D_0,\ (d,s)=1),                  \tag{7}
\]
左边按所有正整数 \(n\) 求和。Poisson 展开后，全部非零频率的绝对总和至多
\[
     O_j\left(\frac Nd\, e^{O_j(L^\beta)}
              \left(\frac{ds(1+T)}{N}\right)^j\right).
\]
这是对光滑函数的第 \(j\) 次分部积分并对 \(s\) 个余类相加。由于 \(ds(1+T)/N\le N^{-.06+o(1)}\)，取固定足大的 \(j\) 即可。

(7) 的总主系数除去 \(\delta_\chi\) 等于
\[
 V^{-1}\frac{\varphi(s)}s
       \prod_{p\le y,\ p\nmid s}(1-1/p)
              +O(\exp(-c'_\beta L^\beta\log L))=1+O(\exp(-c'_\beta L^\beta\log L)).
\]
同一阶乘尾给出乘积的补全误差，最后一步使用 \(p\mid s\Rightarrow p\le y\)。该误差仅乘主特征的一次积分，按 Mellin Plancherel 或两次分部积分有
\[
 \int_{-T}^T\left|\int_0^\infty\Psi(x/N)x^{it}\,dx\right|^2dt
                        \ll N^2 e^{O(L^\beta)}.
\]
因此 (6) 与 (7) 的主项可相消，其余素数误差平方总计至多 \(N^{1.02+.94+o(1)}\)。合并上述截断即得 (3)。

## 3　不同标记对应精确的余类置换

当 \(a=b\)，每个 \(n=h+az\) 允许的 \(h\) 构成模 \(Wa\) 的一个余类，于是
\[
 \sum_{W\mid h,\ h\equiv n\bmod a}w(h/H)
           =H/(Wa)+O_w(1).
\]
因为 \(Wa/H\le N^{-.1+o(1)}\)，这已经给 (1) 的对角项。

以下固定 \(a\ne b\)。记 \(a=d u,\ b=d v,\ (u,v)=1\)，置
\[
       s=|b-a|W=d|v-u|W.
\]
有 \(s\le MW\)，所有 \(p\mid s\) 均 \(\le y\)，因为 \(M<y\)。从 \(n=h+az,\ n'=h+bz\) 还原
\[
           z=(n'-n)/(b-a),\qquad h=(v n-u n')/(v-u).
\]
所以整数 \(z\) 及 \(W\mid h\) 等价于
\[
 n'\equiv n\bmod d|v-u|,\qquad
 n'\equiv v\bar u\,n\bmod W|v-u|.
\]
后式用 \((u,W|v-u|)=1\)。因 \((d,W)=1\)，两个模数的最大公因数是 \(|v-u|\)，而 \(v\bar u\equiv1\bmod |v-u|\)。故存在固定单位 \(c\bmod s\)，上述条件恰好为
\[
                         n'\equiv c n\bmod s.                    \tag{8}
\]
\(f(n)\ne0\) 保证 \(n\) 与 \(s\) 互素。因此即使 \(g\) 没有互素支撑，也可对 (8) 作乘法特征正交。该处理保留了 \(a,b\) 的公因子。

## 4　薄区间与二阶矩

先不乘归一化系数。设 \(\varepsilon=\exp(-C_1L^\beta)\)，在 \(n/N\) 上用 \(O(\varepsilon^{-1})\) 个光滑非负函数作单位分解，中心 \(\xi_j\)，各支撑宽 \(O(\varepsilon)\)，第 \(i\) 阶导数 \(O_i(\varepsilon^{-i})\)。固定 \(C_1\) 后这些函数乘 \(\psi\) 都可作 (3) 的 \(\Psi\)。将
\[
 w\left(\frac{n(b-a n'/n)}{(b-a)H}\right)
       \quad\text{换为}\quad
       K_j(\log(n'/n)),\qquad
 K_j(t)=w\left(\frac{N\xi_j(b-ae^t)}{(b-a)H}\right).
\]
误差为 \(O(\varepsilon)\)，且只出现在 \(h\asymp H\)。在此支撑上若 \(n,n'\in I\)，必有 \(a\asymp b\)，并且 \(z\asymp N/a\)，否则原和及替换后的和均为零。因此归一化后的总误差为 \(O(\varepsilon N L^{O(1)})\)，可先取 \(C_1>C+2\)。

置 \(\delta=|b-a|H/(aN)\)。函数 \(K_j\) 支撑在 \(\log(b/a)\) 附近长度 \(O(\delta)\) 的区间，第 \(i\) 阶导数 \(O_i(\delta^{-i})\)。若 \(a,b\) 不可比，则前面已经略去这一对。以 \(e^{-irt}\) 为 Fourier 核，
\[
                  |\widehat K_j(r)|
                        \ll_i\delta(1+\delta|r|)^{-i}.
\]
因为 \(\delta T\ge N^{.04-o(1)}\)，截于 \(|r|\le T\) 的点态误差可做到 \(O(N^{-10})\)，足以支付全部整点。用 (8) 和 Fourier 反演，每一格在未归一时的绝对值至多
\[
 \frac{O(\delta)}{\varphi(s)}
  \left(\sum_{\chi\bmod s}\int_{-T}^T
     \left|\sum_n \Psi(n/N)F(n)\chi(n)n^{ir}\right|^2dr\right)^{1/2}
  \left(\sum_{\chi\bmod s}\int_{-T}^T
     \left|\sum_{n'}g(n')\chi(n')n'^{ir}\right|^2dr\right)^{1/2}
      +O(N^{-7}).
\]
第一项用 (3)，第二项用 (4)。注意
\[
     \frac{\delta}{\varphi(s)}\frac{W\sqrt{ab}}H
        =\frac1N\sqrt{\frac ba}\frac{s}{\varphi(s)}
        \ll\frac{\log L}N.
\]
在 (3) 预先多取足以支付平方根及 \(O(e^{C_1L^\beta})\) 格数的精度，得到 (1)。这一步只需第一轴的全频素数扭和。反射后的第二轴不需任何相消输入。

## 5　反射项的局部常数与精度边界

先取 \(g=f\)。对 \(f^2\) 展开即可。带 \(\psi^2\) 的 \(P^2\) 和由素数定理等于
\(N\int\psi(u)^2(L+\log u)\,du\) 加幂次小量。因支撑上的真素数大于 \(y\)，有 \(P U=V^{-1}P,\ U^2=V^{-1}U\)。第 2 节相同截断与取整给
\(\sum\psi(n/N)^2 U(n)=NJ+O_C(N e^{-C L^\beta})\)，故得 (2) 首式。

在反射时，设 \(\psi\) 对称。两个交叉项 \(P(n)U(N-n)\) 和 \(U(n)P(N-n)\) 与 \(U(n)U(N-n)\) 的带权和均为
\[
  NJ\,\prod_{p\le y}
       \frac{1-\nu_p/p}{(1-1/p)^2}
       +O_C(N e^{-C L^\beta}),\qquad
       \nu_p=\begin{cases}1&p\mid N,\\2&p\nmid N.\end{cases}     \tag{9}
\]
对第一项，在 \(N-n\) 的小素因子上用 \(j_0\) 阶截断。若截断模数与 \(N\) 不互素，支撑上没有真素数项。其余模数使用项目的单位类素数定理，最大 \(D_0=N^{o(1)}\) 个模数，平方根误差可付。局部主系数为 \(V^{-1}\prod_{p\le y,p\nmid N}(1-1/(p-1))\)，即 (9) 的乘积。第二项对称。第三项直接把 \(n\bmod p\) 的禁止类 \(0,N\) 合并，作同阶截断。每个模数 \(d\) 最多 \(2^{\omega(d)}\) 个余类。总取整误差 \(N^{o(1)}\)，完整积的尾仍由 \((2\sum_{p\le y}1/p)^{j_0+1}/(j_0+1)!\) 等级控制。三个截断的实际误差可由下一阶计数或第 2 节的二项式估计控制。补齐奇异级数时，大于 \(y\) 的 \(p\mid N\) 的因子总对数 \(O(L/y)\)，其余 \(O(1/y)\)，均满足所需精度。故三项等于 \(NJ\mathfrak S_N+O_C(N e^{-C L^\beta})\)。展开 \(f(n)\check f(n)\) 再用 (1)，证明 (2) 末式。

这里有两个可分别检验的用途。

* 在给定 \(n'=h+bz\in I\) 后，(1) 对 \(g\) 取相位。对任意固定 \(C>0\)，除 \(O_C(N e^{-C L^\beta})\) 个 \(n'\) 外，所有 \(a\ne b\) 同时有
\[
 \left|\frac{Wb}H
    \sum_{\substack{W\mid h\\h\equiv n'\bmod b}}
       w(h/H)\, f\!\left(h+\frac{a(n'-h)}b\right)\right|
                          \le e^{-C L^\beta}.
\]
这是 (1) 的绝对和、Markov 与至多 \(M^2\) 对取并，先增加精度以吸收 \(\sqrt{b/a}\) 和阈值。可以在 \(n'\) 上限制到任意特别集合，包括真素数。若 \(a=b\)，同一表达式的内值直接恢复 \(f(n')\)。
* 单轴真实平方能量 \((1+o(1))NLJ\) 区分了 [奇偶对照](C-complete-kc-parity.zh.md) 的稠密小权。若把 \(P(n)\) 换成该稿 \(W_1(N-n)\)，因 \(W_1\ll(\log L)^2\) 且 \(\sum_{n\in I} U(n)^2\ll NL^\eta\)，相应平方能量只有 \(O(N(L^\eta+(\log L)^4))=o(NL)\)。这是对模型的实际排除。若再要求第二列是第一列的反射，情况由 (2) 末式精确决定。

更具体地，对非零系数向量 \(v=(v_a)\) 且 \(\sum |v_a|^2=1\)，按 (1) 双线性叠加，反射配对
\(\sum_{a,b}v_a\overline{v_b}\mathcal B_{a,b}(f,\check f)\)
仍等于 \(R_\psi(N)-\mathfrak S_NNJ+O_C(N e^{-C L^\beta})\)。单轴平方和则等于 \(\sum f^2+O_C(N e^{-C L^\beta})\)。若指定 \(N\) 缺少表示，反射配对除以单轴能量只需取
\[
             -(1+o(1))\,\mathfrak S_N/L .
\]
普通 Cauchy 对其实部只给 \([-1-o(1),1+o(1)]\) 的约束。两组系数若正交，则两边同时失去目标系数和奇异级数系数。故去掉不同标记的相关虽可到达远超目标所需的精度，仍不能把同一标记的相关替换为零。若直接对这个配对要求上述阈值以上的固定比例余量，就等价于要求原带权素数对已有固定比例的正下界。本页没有得到这一独立输入。
