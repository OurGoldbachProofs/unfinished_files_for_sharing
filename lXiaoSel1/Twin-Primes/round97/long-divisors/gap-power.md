# LD58 · 固定差二，一般模段三次余；每个额外有序除数矩再省一阶

**口径。** 固定 \(h=2\) 或 \(-2\)，真素的固定单位类，不对换成任意类；按 [LD57](nested.md) 取充分小的固定 \(0<\Delta\le10^{-6}\)，\(100\Delta<\delta_0\)。\(L=\log X,\ \pi_X=\pi(2X)-\pi(X)\)，记
\[
 \varepsilon_d=\frac{\pi(2X;d,h)-\pi(X;d,h)}{\pi_X}-\frac1{\phi(d)}
 \qquad(2\nmid d).
\]
下面的模段 \(\mathcal I=(Q,Q']\) 总取奇数，\(1\le Q<Q'\le\min(2Q,X^{.5+\Delta})\)，上确界允许端点随 X 变。上游仅需 LD57 (1),(2),(6)，[Maynard I v2 p.3 定理 1.1](https://arxiv.org/pdf/2006.06572v2#page=3)、标准 BV 与 PNT；尤其**不预设**任何超半级的全模强误差。新桥梁是把**任意短除数标签**转置到 Maynard 两因子级别，刚好达到未付模微部的开端点。

令 \(z\ge1\) 为固定整数，\(g\ge0\) 乘性，\(g(p)=z,\ g(p^\nu)\ll_g(1+\nu)^{O_g(1)}\)。定义
\[
 C_g=2^{-z}\prod_{p>2}(1-p^{-1})^z
   \left(1+\sum_{\nu\ge1}\frac{g(p^\nu)}{\phi(p^\nu)}\right),\quad
 c_*=44+96\log(3/2),\quad B_z=10c_*\omega(5)z^3 4^z ,
\]
\(\omega\) 为 Buchstab 函数。则
\[
 \boxed{\displaystyle
 \limsup_{X\to\infty}\ \sup_\mathcal I
 \frac{\sum_{d\in\mathcal I}g(d)|\varepsilon_d|}
      {C_g(\log2)(L/2)^{z-1}/(z-1)!}
 \le B_z\Delta^{z+2}+O_g(\Delta^{z+3}).}                       \tag{1}
\]
分母是完整倍长段在半级的常规模型价，不是所取任意短段的质量。具体地：

* \(g=1\)：\(C_g=C_o\) 如 LD57，\((C_o\log2)B_1<838\)，所以一般模段的**绝对**和主界 \(838\Delta^3\) 对充分小固定宽度成立，不需再乘 log 或主密度。
* \(g=\tau_j=1^{*j}\)（有序 j 元正因子）：\(z=j\)。尤其 \(g=\tau\) 给四次余。\(g=\tau^b\) 逐点幂（b 非负整数）则 \(z=2^b\)。\(g=1_{\mu^2=1}z^{\omega_0}\)，\(\omega_0\) 计不同素因子，亦可。
* 本文不把固定 \(\Delta\) 下的有界余比说成任意 log 节省；不将 \(\Delta\) 随 X 代入，除非只取迭代极限或无速率趋零。未证孪生正下界。

## 1. 一个无损的短标签交换

以下沿任意序列 \(X\to\infty\) 取子列，令 \(\log_X Q\to.5+\lambda\)。若 \(\lambda<0\)，标准 BV 配固定除数幂由 Cauchy 恢复任意 log 节省（逐模误差用整数粗界即可）。若 \(\lambda=0\)，按 [LD56 (1)](true-prime.md) 用 \(w_d=g(d)\operatorname{sgn}\varepsilon_d\) 与 \(V(n)=\sum_{d\in\mathcal I,d\mid n}g(d)\)，任意先定的小宽度均可；\(\sum g(d)/\phi(d)\ll_g L^{z-1}\) 见 §3，先取 X 极限再使该宽度趋零，归一绝对和趋零。故只论
\[
   0<\lambda\le\Delta,\quad 0<\eta<\lambda^2,\qquad
   a_-=2\lambda-\eta,\quad a_+=2\lambda+\eta,\quad v=.1-2\lambda .
\]
用 \(Y=X^v\)。常数可依赖固定 \(\lambda,\eta\) 的估计均在 X 取极限后消失。

任给 \(|c_r|\ll\tau(r)^b\)，在上述子列有
\[
 \sum_{\substack{r\le X^{a_-}\\2\nmid r}} c_r
       \sum_{\substack{d\in\mathcal I\\r\mid d}}\varepsilon_d
        \ll_{A,b,\lambda,\eta} L^{-A}\quad(A>0).                    \tag{2}
\]
**证明。** 其实可以对每个 r 的内和先取绝对值。写 \(m-h=dt\)，d,t 自动同奇，固定 r,t 改数 \(m\equiv h\bmod rt\) 的真素，区间
\[
     I_t=(X,2X]\cap(Qt+h,Q't+h].
\]
只有 \(t\asymp X/Q\) 的奇 t 有贡献。按 Maynard I 定理 1.1 取 \(Q_1=X^{a_-}, Q_2=3X/Q\)。三条左指数为
\[
     1-\eta+o(1),\quad 3.5+17\lambda-12\eta+o(1),\quad
     9.5+21\lambda-20\eta+o(1),
\]
故可取 \(\epsilon=\eta/500\)。整数 r,t **不必互素**。原定理按共同端点使用：把 \(I_t\) 的两端各移到 \(O(L^D)\) 个等距网格点之一。移位误差逐对为 \(O(X L^{-D}/(rt)+1)\) 加相应模型价；以 \(\tau(r)^b\) 合计可用 \(D\) 先取得任意 log 节省，因为 \(Q_1Q_2\le X^{.51}\)。网格点上的固定除数幂由 Cauchy 恢复：逐对原计数与模型均 \(\ll X/\phi(rt)\)，\(\sum_{r,t}\tau(r)^{2b}/\phi(rt)\ll L^{O_b(1)}\)，定理先取任意强精度。没有把端点上确界直接塞入定理。

故真计数主项可用 \(\int_{I_t} dm/(\phi(rt)\log m)\)，由 PNT 误差可任意强。固定 m，t 在 \([(m-h)/Q',(m-h)/Q)\)，对照 d=rb 时 \(b\in(Q/r,Q'/r]\)。对任意奇 r，
\[
 \sum_{\substack{A<t\le A'\\t\ {\rm odd}}}\frac1{\phi(rt)}
 =\frac{C_o(r)\log(A'/A)+O(A^{-1/2})}{\phi(r)},\quad
 C_o(r)=\tfrac12\!\prod_{p>2,p\nmid r}\left(1+\tfrac1{p(p-1)}\right),
 \quad 1\le A\le A'\le2A .
\]
展开 \(\phi(r)/\phi(rt)=t^{-1}\sum_{e\mid t,(e,r)=1}\mu^2(e)/\phi(e)\) 即得，一致且无碍换开闭。两区间比相同且下端均超过 \(X^{.48}\)。再按 m 积分、求 r 和，得 (2)。特别是这一步比较的是**未加任何粗性约束**的全 b；在换 t 后不能仍称 b 有原来的素因子限制。

## 2. 只在未付模上恢复一条小部总价

称 d **有见证**若它有除数 \(e\in[X^{a_+},Y]\)。对这一族的 \(\sum\tau(d)^b|\varepsilon_d|\) 仍有任意 log 节省：按 e 倍长，\(Q_1\) 覆盖 e，\(Q_2\) 覆盖 \(d/e\)，记 \(T=.5+\lambda+o(1),\ u=\log_Xe\)。Maynard 三式左指数至多
\[
        2T-u\le1-\eta+o(1),\quad 7T+5u\le4-3\lambda+o(1),
        \qquad 19T+u\le9.6+17\lambda+o(1).
\]
固定 h，在 X 与 \(2X\) 分别用定理，照 §1 付权。故 (2) 可以在换回 d 后剔除所有有见证者。

如 [R86r §2](../../round86/repository/long-mask.md)，余模恰唯一写为
\[
       d=Ab,\qquad A<X^{a_+},\qquad P^-(b)>Y.                       \tag{3}
\]
A 是 d 的所有 \(\le Y\) 素因子含重之积；若非小于下限，则因没有单素见证，取前缀首次达到下限就会给出 \(<X^{2a_+}<Y\) 的见证。反向显然。

令 \(c=\mu*g\)（Dirichlet 卷积），\(g_+=1*|c|\)。两者均具固定除数幂界；\(g_+\ge g\) 且 \(g_+(p)=z\)，包括 \(z=1\) 在内。对 (3)，r 只要 \(\le X^{a_-}\) 就只能整除 A 而不会碰 b。故
\[
 \sum_{r\mid d,\ r\le X^{a_-}}c_r=g(A)\quad(A\le X^{a_-}),
\]
较大 A 上则绝对值至多 \(g_+(A)\)。由 (2) 得到恢复的总价
\[
 \left|\sum_{\mathcal I,\ (3)} g(A)\varepsilon_d\right|
 \le 2\!\!\sum_{\mathcal I,\ (3),\ A>X^{a_-}}\!\!g_+(A)|\varepsilon_d|
        +O_{g,\lambda,\eta,H}(L^{-H})\qquad(H>0).                   \tag{4}
\]
这里恢复的是 g(A)，**不是** g(d)；未引入带 \(g(b)\) 的 Titchmarsh 假设。边带只须 \(|\varepsilon_d|\ll 1/\phi(d)\)（Brun–Titchmarsh，或 LD56 (1) 对应正包求总价），§3 给出归一 \(O_g(\eta\lambda^{z-1})\)。由 (4) 和 \(|e|=2e_+-e\) 得
\[
 \sum_{\mathcal I,\ (3)} g(A)|\varepsilon_d|
 \le 2(c_*\Delta^2+O(\Delta^3)+o_X(1))
            \sum_{\mathcal I,\ (3)}\frac{g(A)}{\phi(d)}
     +O_g(\eta\lambda^{z-1} L^{z-1})+o_X(L^{z-1}).                 \tag{5}
\]
具体用 LD57 (3)：在 \(\varepsilon_d>0\) 的余模放 \(w_d=g(A)\)，非负包合并一次；\(\pi_XL/X=1+o(1)\) 只在求比末步转回。此处已算原素的双向绝对误差。

## 3. 余模质量与转回原权

对 \(g\) 与 \(g_+\) 都有（常数分别取自身的欧拉积）
\[
 \sum_{\substack{A\le T\\2\nmid A}}\frac{g(A)}{\phi(A)}
 =C_g\frac{(\log T)^z}{z!}+O_g((1+\log T)^{z-1}).
\]
确实 \(1_{2\nmid A}g(A) A/\phi(A)\) 的 Dirichlet 级数为 \(\zeta(s)^z G(s)\)，G 的系数在 \(\Re s>1/2\) 绝对可和（一阶余 \(z/(p-1)\)，高次多项式增长），\(G(1)=C_g\)。与 \(\tau_z\) 作卷积，对 \(\tau_z(n)/n\) 用重复调和求和，代换 \(\log(T/d)\) 时多出的 \(\log d\) 可和，便得公式。完整半级倍长模型的等价式同理：\(\sum_{T<n\le2T}\tau_z(n)/n\sim(\log 2)(\log T)^{z-1}/(z-1)!\) 由固定一腿后对余腿归纳得（\(z=1\) 直接调和和），与 G 卷积用绝对主控。

对每个奇 \(A<X^{a_+}\)，令 \(U=\log(Q/A)/\log Y=5+O(\lambda)+o_X(1)\)。在 (3) 的 b 段，
\[
 \sum_{\substack{Q/A<b\le Q'/A\\P^-(b)>Y}}\frac1{\phi(b)}
 =\frac{\log(Q'/Q)}{v L}\left(\omega(U)+o_X(1)\right)+o_X(1/L)
 \le\frac{10\log2}{L}\left(\omega(5)+O(\lambda)+o_X(1)\right).       \tag{6}
\]
统一地可取 \(\Omega(b)\le5\)。重素在整数调和和上合计 \(O(Y^{-1}+X^{-.2})\) 并用 \(b/\phi(b)=1+O(1/Y)\)，无重 j 素按有序 j 元组除 \(j!\)。末素在乘积指定的比例区间用 PNT，余素用 Mertens。具体令 \(S=\sum_{i<j}u_i,\ u_i=\log_Yp_i\)，所得系数
\[
 \omega_j(U)=\frac1{j!}\int_{\substack{u_i\ge1\\S\le U-1}}
         \frac1{U-S}\prod_{i<j}\frac{du_i}{u_i},
 \qquad \omega_1(U)=1/U\quad (U\ge1).
\]
末素的截断带 \(U-1<S\le U-1+O(1/L)\) 有 \(o(1)\) 调和价，故不影响。统一性可对任意参数子列用紧性或固定网夹逼。由末坐标补回 \(u_j=U-S\) 并对称，\(U\omega_j(U)=\int_1^{U-1}\omega_{j-1}(w)dw\)（\(j\ge2\)，空区间作零）；总和就是 \(\omega\)，在 5 附近 Lipschitz。尤其 \(\omega_5(U)=O(\lambda^4)+o_X(1)\) 由四维体积给出。

在 (5) 右端用 \((A,b)=1\)、(6) 和上面的 A 和式。对 (4) 的边带，A 和的两个主项之差是 \(O_g(\eta\lambda^{z-1}L^z)\)；再乘 \(O(L^{-1})\) 即所需。对无重 \(\Omega(b)\le4\)，\(g(d)=g(A)z^{\Omega(b)}\le z^4 g(A)\)。余下重素与五素用 \(|\varepsilon_d|\ll1/\phi(d)\)，其归一贡献仅 \(O_g(\lambda^{z+4})+o_X(1)\)。故在 X 取上极限后再让 \(\eta\downarrow0\)，未除 (1) 分母但已除 \(L^{z-1}\) 的上界为
\[
 2z^4 (c_*\Delta^2+O(\Delta^3))\cdot
      10\log2\,(\omega(5)+O(\lambda))\, C_g (2\lambda)^z/z!
       +O_g(\lambda^{z+4}).
\]
用 \(\lambda\le\Delta\) 得 (1)。因为可对近取上确界的任意序列再抽 \(\log_XQ\) 收敛子列，结论确对全部倍长段成立。

[gap58.py](gap58.py) 复算 Euler 上端、Buchstab 夹值、两套 Maynard 余量及有限真素的短标签转置与余模反演；不复证外部上游。
