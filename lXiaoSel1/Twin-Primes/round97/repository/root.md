# R97r-M · 原平方 Volterra 分母的精确零点与高秩系数

**类型。** 这是 [R97j (4)–(7)](../lead/volterra.md) **原核** 的确定性恒等式；不是素数形状猜测。下一稿转到同一个真 \(n+h\) 素数样本。沿用 [R97k (3)](../lead/bulk.md) 和 [R97ℓ (10)](../lead/annulus.md) 的平方等距。无孪生下界声明。以下常数不依赖秩。

## 1. 结论

写 \(f_a(x)=(1-x/a)_+\)，\(x\ge0\)，
\(\Delta_y f(0)=\sum_{E\subset[j]}(-1)^{|E|}f(\sum_{r\in E}y_r)\)（含全集），\(d\mu_j^t\) 是总量 t 的 \(1/(j!\prod y_r)\) 单纯形切片，末坐标为差额。沿用
\[
 K_j(t)=\int|\Delta_y f_{1/4}(0)|^2d\mu_j^t,\qquad
 \kappa_j(w)=K_j(1-e^{-w}),\quad K(z,w)=\sum_{j\ge1}z^j\kappa_j(w).
\]
令 \(A_i(w)\) 是 R97j (4)–(7) 的有号首向量切片，\(E_i\) 为绝对值切片，\(w=\log(1/(2u)),\ \beta=1/2-u\)。卷积为正半轴卷积；帽表示 Laplace 变换。则
\[
 \boxed{1+\widehat K(-s,s)=0\qquad(0<s<1),}                         \tag{1}
\]
其中第一变量为秩参数 z，第二变量为 Laplace 参数。进而有绝对 \(r,c>0\) 和 \(|z|\le r\) 邻域内解析函数 D，\(D(0)=1\)，使
\[
 \boxed{ \sum_{i\ge1}A_i(w)z^i
       = 2zD(z)e^{-zw}+O(|z|e^{-cw}),\qquad |z|\le r .}             \tag{2}
\]
记 \(N_i(w)=2w^{i-1}/(i-1)!\)。在 \(w\to\infty,\ i=o(w)\) 上一致地
\[
     A_i(w)=(-1)^{i-1}N_i(w)(1+O(i/w)),\qquad
     E_i(w)\ll N_i(w)\exp(C i^2/w).                               \tag{3}
\]
不能把第一式的相对精度套给绝对值，也不能将小圆盘解析式直接代到 \(z=1\)。例如 \(i\asymp\sqrt w\) 时，逐块绝对上界中二阶费不可视为 \(o(1)\)，而有号系数中它精确消失。

## 2. 未用坐标的卷积消失

固定 \(0<s<1\)，先把每个坐标截成 \(y_r>\epsilon>0\)，得 \(K_{j,\epsilon}\)。将
\[
   M_\epsilon=\delta_0+
        \sum_{j\ge1}(-s)^j K_{j,\epsilon}(t)\,dt
\]
与 \(G_s(dt)=1_{t>0}t^{s-1}dt\) 卷积；\(\delta_0\) 是原点单位质量。紧区间内截断和有限。展开平方的两子集，逐坐标分成只在左、只在右、两边都在、都不在四类，相应的阶乘正好拆开。前三类并为有号测度 \(V_\epsilon\)，最后类与 \(G_s\) 合成
\[
 R_\epsilon=G_s*\sum_{j\ge0}\frac{(-s)^j}{j!}
        (1_{y>\epsilon}dy/y)^{*j}.
\]
于是 \(G_s*M_\epsilon=V_\epsilon*R_\epsilon\)。两个 \(f_{1/4}\) 非零就要求已用坐标的总长度小于 \(1/2\)，且值的绝对值不超过 1。故
\[
    {\rm supp}\,V_\epsilon\subset[0,1/2],\qquad
    \|V_\epsilon\|_{\rm TV}\le
       \exp(3s\int_{\epsilon}^1dy/y)=\epsilon^{-3s}\quad(0<\epsilon<1).
\]

**关键是 \(R_\epsilon\) 并非任意有号卷积。** 令 \(Y_\epsilon\) 是 \((0,\epsilon]\) 上强度 \(s\,dy/y\) 的 Poisson 点之和。可逐二分带独立构造，总期望 \(s\epsilon\)，故几乎必然有限。有
\[
   R_\epsilon=C_s\epsilon^s\,\mathcal L(Y_\epsilon),\qquad C_s>0.      \tag{4}
\]
事实上对 \(p>0\)，两侧去掉常数后的变换分别为
\[
 \Gamma(s)p^{-s}\exp\left(-s\int_\epsilon^\infty e^{-py}\,dy/y\right),
 \qquad\exp\left(s\int_0^\epsilon(e^{-py}-1)\,dy/y\right).
\]
对数导数同为 \(-s(1-e^{-p\epsilon})/p\)，在 \(p=1/\epsilon\) 的比为 \(C_s\epsilon^s\)，且变换均绝对存在。唯一性同 R97k §2（先乘 \(e^{-t}\) 化为有限测度）。由 \(\mathbb E e^{Y_\epsilon/\epsilon}=\exp(s\int_0^1(e^v-1)dv/v)\)，故在任意紧区间 \([1/2+d,R]\)，\(d>0\)，有
\[
   \|G_s*M_\epsilon\|_{\rm TV,[1/2+d,R]}
         \ll_s\epsilon^{-2s}e^{-d/\epsilon}\longrightarrow0.
\]
另一方面 R97ℓ (10) 给 \(\sum_{j\ge1} K_j(t)\le4\) 在所有 \(t>0\) 成立，故 \(M_\epsilon\to M_0\) 局部总变差收敛，卷积亦然。于是
\[
    t^{s-1}+\int_0^t(t-x)^{s-1}\sum_{j\ge1}(-s)^j K_j(x)\,dx=0
           \quad(t>1/2).
\]
起初只需几乎处处；卷积项连续，因紧区间上有界密度与可积核的卷积可用核的平移连续性。取 \(t=1,\ x=1-e^{-w}\) 即 (1)。这里截断后**先**合未用项再去截断，不能对发散的单独坐标积分逐项去截断。

## 3. 分母的局部分解，且误差在 w 方向指数衰减

令 \(K_\infty(z)=\sum_{j\ge1}z^jK_j(1),\ E(z,w)=K(z,w)-K_\infty(z)\)，E 无秩下标时不是绝对切片。对 \(|z|\le1\)，
\[
             |E(z,w)|\ll |z|e^{-w/2}.                             \tag{5}
\]
确实，\(t=1-e^{-w}\ge1/2\) 时，将总量 t 化为 1，得 \(K_j(t)=t^{-1}\int|\Delta_y f_{1/(4t)}|^2 d\mu_j^1\)。对两平方差用 Cauchy 和 R97ℓ (10) 的函数版；两导数的 \(L^2[0,1]\) 差的平方为 \(O(1-t)\)（斜率差 \(O(1-t)\)，端点错层宽 \(O(1-t)\)），各自身能量至多 4。再付 \(t^{-1}-1\)；小 t 直接用全平方上界。

由 (1)、(5) 和解析唯一性，邻域 \(|z|<1/2\) 上
\[
 K_\infty(z)=z(1+\widehat E(z,-z)).
\]
所以在小 \(|z|\) 和 \(\Re p>0\) 有
\[
  1+\widehat K(z,p)=\frac{p+z}{p}(1+\widehat h(z,p)),\qquad
  h(z,w)=E(z,w)+z\int_w^\infty e^{z(v-w)}E(z,v)\,dv .               \tag{6}
\]
对第二项直接换序，其变换为 \(z(\widehat E(z,-z)-\widehat E(z,p))/(p+z)\)。特别 \(|h(z,w)|\ll|z|e^{-w/2}\)，取 r 充分小，\((\delta_0+h)^{*-1}=\delta_0+l\)，
\[
 l=\sum_{m\ge1}(-1)^m h^{*m},\qquad |l(z,w)|\ll |z| e^{-w/3}.
\]
这是由第 m 项 \(\le(C|z|)^m w^{m-1} e^{-w/2}/(m-1)!\) 直接得出，故各式在略大闭盘上一致解析。

R97j (7) 写为 \(A=f-A*K\)，\(f(z,w)=2z(1+e^{-w})+2z^2(1-e^{-w})\)。级数先按正迭代控制，在 \(\Re p\) 充分大时变换；代 (6)，
\[
 \widehat A(z,p)=2z\left(\frac1{p+z}+\frac1{p+1}\right)(1+\widehat l(z,p)).
\]
故 \(A=2z(e^{-z\cdot}+e^{-\cdot})*(\delta_0+l)\)，由卷积连续性对 \(w>0\) 成立。第一项用全积分代替到 w 的积分，余和第二项均为 \(O(|z|e^{-w/4})\)。这就给 (2)，其中 \(D(z)=1+\widehat l(z,-z)\)。取系数：D 的第 j 项 \(O(r^{-j})\)，与主项比后几何和至多 \(O(i/w)\)，余函数给的系数 \(O(r^{1-i}e^{-w/4})\) 在 \(i=o(w)\) 亦足。得 (3) 第一式。

## 4. 正链的量与无中标的尾

保留从 \(g_1,g_2\) 开始按 R97j (4) 逐块添坐标的展开，把每一条链取绝对后和。对称切片总量 \(M_i(w)\) 满足
\[
 E_i\le M_i=\sum_{\substack{d_1+\cdots+d_m=i\\d_1\in\{1,2\},\ d_j\ge1}}
    f_{d_1}*\kappa_{d_2}*\cdots *\kappa_{d_m},\qquad
 f_1(v)=2(1+e^{-v}),\quad f_2(v)=2(1-e^{-v}).
\]
限制首向量形状时，式右按每条链的**实际**坐标限制再积分；没有额外次序因子，因为 R97j (7) 的阶乘已逐块分配。令 \(D_0=i-m\) 为超额。因 \(\kappa_j(v)\le4\)，\(\kappa_1(v)\le 1+C e^{-v}\)，单链由
\[
  2\cdot4^{D_0}\frac{w^{m-1}}{(m-1)!}
           \big\{\exp(Cm^2/w)+C^m e^{-w}\big\}                       \tag{7}
\]
上界。在 \(s_1+\cdots+s_m=w\) 上展开 \(\prod(1+C e^{-s_j})\)。选 h<m 项指数，先对它们积到无穷，其余价至多 \(w^{m-h-1}/(m-h-1)!\)；全选给末项。乘 \(\binom{i-1}{D_0}\) 并用 \((i-1)!/(m-1)!\le i^{D_0}\)，得 \(M_i\ll N_i\exp(C' i^2/w)\) 在 \(i=o(w)\) 上，证明 (3)。

还需要正链的局部尾。令 \(i\to\infty,\ i=o(w)\)，\(\theta=i^{-1/2}\)。在
\[
        \text{没有坐标位于 } [e^{-\theta w},.099]                      \tag{8}
\]
的首向量上，记绝对切片为 \(E_i^{\rm miss}(w)\)，有
\[
  E_i^{\rm miss}(w)\ll N_i(w)e^{C''i^2/w}
                         (i/w+e^{-c'\sqrt i}).                       \tag{9}
\]
证明如下。\(m<i/2\) 的 (7) 和相对 \(N_i\) 多付 \(O((16i/w)^{\lfloor i/2\rfloor})\)，由 \(\binom{i-1}{D_0}\le2^i\) 即得。\(m\ge i/2\) 中首块或第二块非单时，组合数可换 \(2\binom{i-2}{D_0-1}\)，故总费多 \(O(i/w)\)。各为单时，头两个增量 \(s_1,s_2\) 对第二枚真坐标给出
\[
                       x_2=e^{-s_1}(1-e^{-s_2})/2
\]
（见 R97j (7) 换元）。若 \(2\le s_1\le\theta w/2,\ s_2\ge1\)，则 \(x_2\) 已在 (8) 所缺区间。任一头增量 \(<2\) 时把它独立积掉，余链用 (7) 在 \(w-s_j\ge w-2\) 的同法上界，故总价多 \(O(i/w)\)。若 \(s_1>\theta w/2\)，先减 \(\theta w/2\)，按 (7) 在 \(w'=w(1-\theta/2)\) 上估；首指数因子只减小，余量比 \((w'/w)^{m-1}\ll e^{-c'\sqrt i}\)。以上各项相加即 (9)。这个尾对 \(i=o(\sqrt{w\log w})\) 相对主尺度为 \(o(1)\)，不称所有小秩都满足 (8) 的反面。

**核验。** [root97.py](root97.py) 独立检验 (1) 的离散消失、二阶抵消和正链计数。脚本不证明 (4) 的连续极限；(4) 到 (6) 才是处理整秩生成函数所需的步骤。
