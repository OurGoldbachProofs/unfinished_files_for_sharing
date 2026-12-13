# C　缩短共用平移区间后的必要精度

沿用 [共用平移稿](C-complete-kc-shift-gram.zh.md) 的 \(N,L,\beta,\eta,M,W,y,V,P,U\)，采用项目 Dirichlet GRH 及 [短区间均方 (2)](C-step-log-square.zh.md)。这里把平移区间缩到每个固定第二坐标只剩多对数个候选，单独比较任意第二列权能达到的精度。

## 1　两类符号和两个中心

取 \(1\le a,b\le M,\ (ab,W)=1,\ a\ne b,\ 9/10\le a/b\le11/10\)。写
\[
 s=|b-a|W,\qquad \sigma=\operatorname{sgn}(b-a),\quad
 \kappa=s/\varphi(s)\asymp\log L,\quad
 1\le K\le L^4,\quad H=bWK,\quad \gamma=K\kappa/L .
\]
\(H\) 在本页已改变。\(s=N^{1/10+o(1)}\)，含 \(L/10\) 以下全部素数。\(I=[N/3,2N/3],\ X=|I|=N/3\)。取固定非负 \(w\in C_c^\infty((1,2))\)，\(\int w=1\)。对 \(m\in I\) 定义
\[
 \mathcal T B(m)=\frac1K
   \sum_{\substack{W\mid h\\h\equiv m\bmod b}}w(h/H)
             B\left(h+a\frac{m-h}b\right).
\]
记真素数平均及两个中心为
\[
       Y=\mathcal T P,\qquad Z=\mathcal T U,\qquad
       C_s(m)=\kappa 1_{(m,s)=1}.
\]
以下同时讨论误差 \(D=Y-C_s\) 及 \(D=Y-Z\)。对第二个误差，
\(\sum_{m\in I}D(m)g(m)\) 就是共用平移稿的配对乘以 \(\sqrt{b/a}\)，第一轴去掉原稿的光滑因子，因为所有出现的第一坐标已在 \([N/4,3N/4]\) 中。这里第一轴的 \(P,U\) 直接按定义在这个较大区间取值。

\(\sigma\) 只表示窗口向哪边移动。另一个符号选择来自检验权。定义
\[
 B_\pm(D)=X^{-1}\sum_m (D(m))_\pm,\qquad
 B_{\rm abs}(D)=X^{-1}\sum_m |D(m)|.
\]
\(B_{\rm abs}\) 是允许 \(|g|\le1\) 时绝对配对除以 \(X\) 的上确界。若只允许 \(0\le g\le1\)，则正向和反向上确界分别为 \(B_+,B_-\)，绝对配对的上确界是两者较大者。下列各式同时允许 \(\sigma=1,-1\)。

* 若 \(\gamma\to c\in[0,\infty)\)，则
\[
       \liminf B_{\rm abs}(D)\ \ge\ 2\int (w(u)-c)_+\,du,\qquad
       \liminf B_\pm(D)\ \ge\ \int(w(u)-c)_+\,du.                 \tag{1}
\]
  若 \(\gamma\to0\)，左右极限分别为 2 和 1，另有
\[
                \sum_m |D(m)|^2
                   \sim X\,\frac{L}{K}\int w(u)^2\,du.          \tag{2}
\]
* 对任意上述 \(K\)，一致有
\[
            B_{\rm abs}(D)\ll_w
                 \frac{L}{\sqrt{\kappa K}}+L^{-1/2}.            \tag{3}
\]
因此，若要求对每个固定的归一光滑窗口和所有有界检验权均有 \(o(1)\)，则 \(\gamma\to\infty\) 必要，因为可把 \(w\) 的高度选得超过任何给定有限 \(c\)。\(\gamma/L\to\infty\) 充分。这里还差一个 \(L\) 因子，未确定中间区间的确切界。

## 2　稀疏时真素数的质量与对角

设 \(n=h+a(m-h)/b\)。固定 \(h\)，整数 \(n\) 遍历
\[
      n\in(a/b)I+(1-a/b)h,\qquad n\equiv h\bmod a .
\]
对 \(P\) 或 \(U\)，若 \((h,a)>1\) 则没有贡献，因为 \(a<y\)。其余类的总量均为
\[
           \frac{aX}{b\varphi(a)}+O_C(N e^{-C L^\beta})
\]
对任意固定 \(C>0\)。真素数用项目的算术级数素数定理。对 \(U\) 按 [共用平移稿 §2](C-complete-kc-shift-gram.zh.md) 的阶数 \(\lceil L^\beta\rceil\) 截断小素数，逐项计数，\(p\mid a\) 的小素数已被自动排除，其余的 Euler 积给 \(a/\varphi(a)\)。全部取整误差 \(N^{o(1)}\)。因 \(ab\le M^2\)，这些绝对误差可吸收后续求和。

对有界变差的 \(\xi\) 支撑在 \([1,2]\) 且变差和上确界有界，
\[
  \sum_{W\mid h,\ (h,a)=1}\xi(h/H)
            = bK\,\frac{\varphi(a)}a \int \xi + O(\tau(a)).
\]
由 \((W,a)=1\) 作除数反演即可。两标记不同且可比，故 \(a,b>L/10\)，因为 \(1<a\le L/10\) 将违反互素，若 \(a=1\) 则只能 \(b=1\)。又 \(a/\varphi(a)=1+o(1)\)，由 \(\log a\le3 L^\beta\) 及素因子均大于 \(L/10\) 得到。利用 \(\tau(a)\le2\sqrt a\)，有
\[
  \sum_m Y(m),\ \sum_m Z(m)
       =X\big(1+O_w(1/(K\sqrt L))\big),\qquad
  \sum_m C_s(m)=X+O(\kappa\tau(s)).                              \tag{4}
\]
第一式的写法表示两个总和各自满足同一估计。

对 \(Y-C_s\)，若 \(Y(m)>0\) 必有 \((m,s)=1\)，见 [共用平移稿 (8)](C-complete-kc-shift-gram.zh.md)。用一个位置上所有非负原子之和与 \(\kappa\) 取小，不超过各个原子分别与 \(\kappa\) 取小之和。因 \(\log n=L+O(1)\)，得到
\[
 \sum_m\min(Y(m),C_s(m))
       \le X\int\min(w(u),\gamma)\,du+o(X).
\]
确实右侧使用与 (4) 相同的真素数计算，只需把 \(w\) 换成 \(\min(w,\gamma)\)，变差一致有界。\(\min(w\log n,\kappa K)\) 与 \((\log n)\min(w,\gamma)\) 的差在 \(\gamma\) 有界时为 \(O(1)\)，故相对总损失 \(O(1/L)\)。代入 (4) 即得 (1) 对常数中心的结论。若 \(\gamma\to0\)，(4) 还给出匹配的上界。

对 \(\sum_m Y(m)^2\) 展开，两个 \(h\) 相同的主项按 (4) 换权为 \(w^2\)，且 \(P(n)^2=(L+O(1))P(n)\)，故为 \((1+o(1))X(L/K)\int w^2\)。其余项中 \(h'=h+bWj,\ 0<|j|\le K\)，相应 \(n'=n+\sigma sj\)。固定 \(n\) 时 \(h\) 在模 \(aW\) 的一个类中，至多 \(O(K)\) 个。于是非对角总量
\[
       \ll K^{-1}\sum_{0<|j|\le K}
           \sum_{N/4\le n\le3N/4}P(n)P(n+\sigma sj)
       \ll N\kappa .
\]
末步为两线性式 Selberg 上筛。具体地，对差 \(d=\sigma sj\) 用平方权半径 \(R=N^{1/20}\)，每素数的禁类数 \(\nu_p\) 在 \(p\mid d\) 时为 1，其他为 2。主分母
\(\sum_{r\le R}\mu^2(r)\prod_{p\mid r}\nu_p/(p-\nu_p)\gg L^2/\mathfrak S_{|d|}\)。
可只取 \(p\le R^{1/10}\) 的 Euler 积，在归一积中 \(\log r\) 的均值为 \(\sum\nu_p\log p/p\le(1/5+o(1))\log R\)，故至少半数质量保留。Selberg 系数绝对值至多 \(\prod_{p\le R}(1-\nu_p/p)^{-1}\ll L^2\)，取整误差 \(O(R^2 L^{O(1)})\)。又 \(s\) 含所有 \(p\le L/10\)，\(j\le L^4\) 在其外只有有界枚素因子，故
\[
                   \mathfrak S_{|sj|}=\kappa(1+O(1/L)).           \tag{5}
\]
可将局部因子先除以 \(\prod_{p\mid s}p/(p-1)\)，余下用 \(O(1/p^2)\) 的尾及 \(j\) 额外引入的 \(O(1/p)\) 项。中心化只多付 \(O(N\kappa)\)。当 \(\gamma\to0\) 时这些都是 \(o(NL/K)\)，证得 (2) 对常数中心的结论。

## 3　粗数中心与常数中心的比较

有一致上界
\[
        \sum_m (Z(m)-C_s(m))^2
                       \ll_w N\left(\frac{L^\eta}{K}
                                         +\frac{\kappa}{L}\right). \tag{6}
\]
因为 \(s\) 的全部素因子都小于 \(y\)，\(Z\) 也只支撑在单位类。展开 \(\sum Z^2\)，同一 \(h\) 的项由 \(U^2=V^{-1}U\) 至多 \(O(N L^\eta/K)\)。对 \(j\ne0\) 固定 \(n\)，放宽 \(n\) 的范围至
\(I_*=(a/b)I+[-2sK,2sK]\)，再放宽 \(h\) 至 \(W\mid h,\ h\equiv n\bmod a\) 的整个类，其带权个数为
\[
             \frac{bK}a B_j+O_w(1),\qquad
             B_j=\int w(u) w(u+j/K)\,du.
\]
[共用平移稿 (9)](C-complete-kc-shift-gram.zh.md) 的同一小素数截断适用于 \(n,n+\sigma sj\)，只需把每个素数的两个禁类换成 \(0,-\sigma sj\)。所以
\[
 \sum_{n\in I_*}U(n)U(n+\sigma sj)
       = |I_*|\mathfrak S_{|sj|}+O_C(N e^{-C L^\beta}).
\]
因 \(|I_*|=(a/b)X+O(sK)\)，\(\sum_j B_j=K+O_w(1)\)，用 (5) 得异 \(h\) 部分上界 \(X\kappa+O_w(N\kappa(1/K+1/L))\)。式 (4) 与 \(\sum C_s^2=\kappa\sum C_s\) 给 (6)。

当 \(\gamma\to0\)，(6) 为 \(o(NL/K)\)，所以 (2) 也适用于 \(Y-Z\)。由第 2 节固定 \(h\) 的真素数计数，\(\#\{m:Y(m)>0\}\ll NK/L\)。故在这一支撑上
\[
    \sum_{Y>0} Z\le
        \big(\#\{Y>0\}\sum Z^2\big)^{1/2}
              \ll N\sqrt{\gamma+L^{\eta-1}}=o(N).
\]
这就给出 \(Y-Z\) 的饱和值。若 \(\gamma\to c>0\)，用 \(\#\{m:(m,s)=1\}\ll N/\kappa\) 和 (6) 得 \(\sum|Z-C_s|=o(N)\)，故 (1) 仍成立。

## 4　长端均方上界

由共用平移稿 (8)，对固定 \(m\) 的候选 \(n\) 在模 \(s\) 的一个精确余类 \(r(m)\)，且 \(m\bmod s\mapsto r(m)\) 为单位乘法置换。反算 \(h/H=\sigma(n-(a/b)m)/(sK)\)。令
\[
     \Delta=sK,\quad x_m=(a/b)m+3\sigma\Delta/2,\quad
     \xi(v)=w(3/2+\sigma v),
\]
并置
\[
 E_r(x)=\sum_{n\equiv r\bmod s}P(n)\xi((n-x)/\Delta)
                 -\frac{\Delta}{\varphi(s)}1_{(r,s)=1}.
\]
则 \(Y(m)-C_s(m)=E_{r(m)}(x_m)/K\)。由 [短区间稿 (2)](C-step-log-square.zh.md) 与 [其独审](C-step-log-square-independent.zh.md)，
\[
   \int_{N/5}^{4N/5}\sum_r
              \big(|E_r|^2+\Delta^2|E_r'|^2\big)\,dx
        \ll_w N\Delta L^2.
\]
这里 \(\Delta\le N/500,\ s\le N/8\) 对充分大 \(N\) 成立。导数项应用于 \(-\xi'\)，可写成两个固定归一光滑非负函数之差的常数倍，主项相消。

每个固定 \(m\bmod s\) 的取样点间隔为 \(as/b\ge0.9s\)，且在积分区间内部。用长度 \(s/2\) 的不交小段在中心估值，由微积分和 Cauchy 得
\[
 \sum_m |Y(m)-C_s(m)|^2
 \ll K^{-2}\int\!\sum_r(s^{-1}|E_r|^2+s|E_r'|^2)
           \ll N L^2/K.
\]
再用单位类支撑与 (6) 得到 (3)。

本页没有单独估计反射素数列的有号相关。在极稀时最坏权可逐 \(m\) 选择测试符号，这类权未必是某一列真素数。把这里的必要条件用于任意有界权是合法的，用以断言给定真素数权必有同样亏损则没有依据。\(a=b\) 时 \(s=0\)，上述余类置换和取样全部失效，原位置的反射配对仍由共用平移稿 (2) 单独描述。
