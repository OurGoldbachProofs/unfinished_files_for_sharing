# LD59 · 从互补短标签到原素模：两端都是真素，但还隔着自由商

沿 [LD58](gap-power.md) 的固定 \(h=\pm2\)、\(L=\log X\)、\(\pi_X\)、奇模段 \(\mathcal I=(Q,Q']\) 及归一有号误差 \(\varepsilon_d\)。取 **先固定** 的充分小 \(0<\Delta\le10^{-6}\)，\(100\Delta<\delta_0\)。新桥梁：在 \(m-h=d t\) 的模 d 微部上，另取一份**以微部调和密度作基准的小平方包**。它在转置到 \(t\) 后有真总价，在换回 d 后有逐项正性；无需用 \(z\downarrow0\) 交换极限来辨认素模。

## 1. 原素模、任意小素删留与连续变量 z

\(Y=X^{.1-2\Delta}\)，\(A=A(d)\) 为 d 的所有 \(\le Y\) 素因子含重之积。\(d=A b\)，故 \((A,b)=1\)。任取逐素 \(0\le u_p\le1\)，允许随 X 或所选模段而变，置
\[
       U(A)=\prod_{p\mid A}u_p,\qquad
       T(u)=\prod_{2<p\le X^{2\Delta}}\left(1+u_p\frac p{(p-1)^2}\right),
 \qquad D_*=40e^{\gamma_E}(\log2)\omega(5)c_*<2301 ,
\]
其中 \(c_*=44+96\log(3/2)\)，\(\omega\) 为 Buchstab 函数。定义 \(U(1)=1\)。则
\[
 \boxed{\displaystyle
  \limsup_{X\to\infty}\sup_{\mathcal I,u}
     \frac{L}{T(u)}\sum_{d\in\mathcal I} U(A(d))\,|\varepsilon_d|
       \le D_*\Delta^2+O(\Delta^3).}                                \tag{1}
\]
首项及 O 常数均绝对。特别 \(u_p=0\) 给全部 \(P^-(d)>Y\)，因而也给素模。可让所有固定 \(u_p=z\in[0,1]\) 同时变动，则还有
\[
 \limsup_X\sup_{\mathcal I,\ 0\le z\le1}
      \frac L{T(z)}\sum_{d\in\mathcal I} z^{\omega_0(d)-1}|\varepsilon_d|
     \le D_*\Delta^2+O(\Delta^3),                                \tag{2}
\]
\(\omega_0\) 计不同素，\(0^0=1\)，\(T(z)\ll(1+2\Delta L)^z\) 一致。这里 0 保留全体素数幂，不要求仅一次素因子。注意把 [LD58](gap-power.md) 的固定正 z 公式形式外推到 0 或先除 z 再换极限均不合法。

例如任意上述倍长段（允许最后截短），
\[
 \limsup_X\sup_{\mathcal I}\frac{L^2}{X}
 \sum_{\substack{d\in\mathcal I\\d\ {\rm prime}}}
  \left|\sum_{t:X<dt+h\le2X}1_{\mathbb P}(dt+h)-\frac{\pi_X}{d-1}\right|
     \le D_*\Delta^2+O(\Delta^3).                                  \tag{3}
\]
每一项都是真素数，但 t 是自由商，大小在临界倍长段约 \(X^{1/2-\Delta}\)，并不是 1。此为 \(H=\mathfrak S_2 X/L^2\) 尺度的素模估计，**非**孪生下界。另一个不涉及素性替换的整体推论见 §5。

## 2. 截断调和权上的初等平方

给 \(2<R<T\)。只取奇数。以 \(1/\phi(k)\) 为未归一权，在所有 \(P^+(k)\le T\) 的 k 上求和；其总质量
\[
 {\cal Z}(T)=\prod_{2<p\le T}(1+h_p)\sim e^{\gamma_E} C_o\log T,\qquad
 h_p=p/(p-1)^2,\quad \rho_p=h_p/(1+h_p).
\]
\(C_o=\tfrac12\prod_{p>2}(1+1/[p(p-1)])\) 如 LD57。此式因 \((1-1/p)(1+h_p)=1+1/[p(p-1)]\) 及 Mertens。归一后各事件 \(p\mid k\) 独立，概率为 \(\rho_p\)。写 \(h_d,\rho_d\) 为方自由 d 的逐素乘积，并令
\[
            J_R=\sum_{d\le R}^{*} h_d\sim C_o\log R ,
\]
星号限奇方自由。最后的等价式可直接把 \(1_{2\nmid d}\mu^2(d)d h_d\) 的级数提出 \(\zeta(s)\)，其余 Euler 积在 \(\Re s>1/2\) 绝对收敛，1 处正是 \(C_o\)（同 LD58 §3）。

有实权 \(\lambda_r\) 支撑奇方自由 \(r\le R\)，\(\lambda_1=1,\ |\lambda_r|\le2^{\omega_0(r)}\)，使
\[
      W_R(k)=\Big(\sum_{r\mid k}\lambda_r\Big)^2,\qquad
      \sum_{P^+(k)\le T,\ k\ {\rm odd}}\frac{W_R(k)}{\phi(k)}
          =\frac{{\cal Z}(T)}{J_R}
          =(e^{\gamma_E}+o(1))\frac{\log T}{\log R}.                 \tag{4}
\]
确实，
\[
 \sum_{r,s}^{*}\lambda_r\lambda_s\rho_{[r,s]}
 =\sum_{d\le R}^{*}\frac{y_d^2}{h_d},\qquad
 y_d=\sum_{d\mid r}^{*}\rho_r\lambda_r,
\]
因为 \(1/\rho_{(r,s)}=\sum_{d\mid(r,s)}1/h_d\)。取 \(y_d=\mu(d)h_d/J_R\) 反演，则 \(\lambda_1=\sum\mu(d)y_d=1\)，且
\[
 |\lambda_r|\le \frac{1}{\rho_r J_R}
          \sum_{d\le R,\ r\mid d}^{*}h_d
 \le\frac{h_r}{\rho_r}=\prod_{p\mid r}(1+h_p)\le 2^{\omega_0(r)} .
\]
这给 (4)。此处只做模型平方最小化，非在素数误差上假设独立。

## 3. 任意微部的正质量嵌入

照 LD58 §1 取任意序列的子列，\(\log_XQ\to .5+\lambda,\ 0<\lambda\le\Delta\)。选固定 \(0<\eta<\lambda^2\)，
\[
 T_\pm=X^{2\lambda\pm\eta},\qquad \mathcal G=\{d\in\mathcal I:A(d)<T_+\}.
\]
其补恰有 \(e\mid d,\ T_+\le e\le Y\)，由 LD58 §2 的首次过界法。把那里的 v 改为 \(.1-2\Delta\) 仍合：第二式左边 \(7(.5+\lambda)+5v\le4-3\Delta\)，另两式不劣。故补集逐模绝对和有任意对数节省（包括固定除数幂权）。(2) 中只在 \(\mathcal G\) 上用 \(z^{\omega_0(d)-1}\le z^{\omega_0(A)}\)，因 \(b>1\)；补集用上述强余。

以下为 (1) 的核心，允许任意 \(0<\xi<\lambda,\ 0<\eta<\xi/2\)。对随 X 后择、只受
\[
   0\le \alpha_s\ll \tau(s)^B,\qquad 2\nmid s,\qquad s\le X^{2\lambda-\xi}
\]
约束的微部权，取
\[
 R_s=(T_-/s)^{1/2},\qquad
 V(d)=\sum_{s\mid d}\alpha_s W_{R_s}(d/s).
\]
\(V\ge0\) 在全体奇 d 上成立。在余模上 \(V(d)\ge\alpha_{A(d)}\)，因取 \(s=A(d)\) 时 \(P^-(d/s)>Y>R_s\)，此项的平方为 1；超过截点的 \(\alpha_A\) 按零。由展开 \(V=\sum_{j\mid d}c_j,\ j=s[r,r']\le T_-\)，\(|c_j|\ll\tau(j)^{B+O(1)}\)，允许 s 与 \([r,r']\) 相交。因此由 [LD58 (2)](gap-power.md) 的互补商级别及补集强余
\[
    \sum_{\mathcal G}V(d)\varepsilon_d\ll_{N,\lambda,\eta,B} L^{-N}
                    \quad(\forall N>0).                            \tag{5}
\]
短权是作用在 d 上，再转置还原；不是把原真素分布提升到单模。

用 [LD57 (3)](nested.md) 在 \(\varepsilon_d>0\) 的余模上合并 V，再用 (5) 把正部的两倍转为绝对和，得
\[
 \sum_{\mathcal G}\alpha_{A(d)}|\varepsilon_d|
   \le 2(c_*\Delta^2+O(\Delta^3)+o_X(1))
          \sum_{\mathcal G}\frac{V(d)}{\phi(d)}+O_N(L^{-N}).
\]
对 \(s\mid d\) 的项写 \(A=sk\)，\(\phi(sk)\ge\phi(s)\phi(k)\)；由于 \(r,r'\le R_s\) 不碰 b，\(W_{R_s}(d/s)=W_{R_s}(k)\)。先按 b 用 LD58 (6)，再对 \(k<T_+/s\) 放宽到 (4) 的**全光滑**模型，得到
\[
 \begin{split}
 \sum_{\mathcal G}\frac{V(d)}{\phi(d)}
 &\le \frac{10\log2}{L}(\omega(5)+O(\Delta)+o_X(1))
               \sum_s \frac{\alpha_s}{\phi(s)}
                    \frac{{\cal Z}(T_+/s)}{J_{R_s}}\\
 &\le \frac{10\log2}{L}(\omega(5)+O(\Delta)+o_X(1))
             (2e^{\gamma_E}+o_X(1))\,\frac{\xi+\eta}{\xi-\eta}
                       \sum_s\frac{\alpha_s}{\phi(s)}.               \tag{6}
 \end{split}
\]
这里 \(s<T_-<Y\)，\(\log T_\pm/s\) 表示 \(\log(T_\pm/s)\)；两尺度全都趋无穷且比值由 \(\xi\) 控制。于是对 **任意单独选出的微部子集**（不只 U 型权），先取 X 极限再令 \(\eta\downarrow0\)，有
\[
 \limsup_X
   \left\{L\sum_{d\in\mathcal I}\alpha_{A(d)}|\varepsilon_d|
        -(D_*\Delta^2+O(\Delta^3))\sum_s\frac{\alpha_s}{\phi(s)}\right\}
 \le0                                                          \tag{7*}
\]
若总价 \(\sum_s\alpha_s/\phi(s)\) 有界。若不有界或趋零，同一式两项分别除以 \(L^{-B'}+\sum_s\alpha_s/\phi(s)\)，任给固定 \(B'>0\) 仍成立（取 \(N>B'+1\)）。O 的意思是取一个共同的绝对上界常数。这里 (6) 的第一行用 \(U_b=\log(Q/A)/\log Y=5+O(\Delta)+o_X(1)\)，不要求 \(\lambda=\Delta\)。该式已是新的半级外微部定位，未断言每个固定大 s 的相对误差。

## 4. 临界微部和包括零的整段

在 (6) 取 \(\alpha_s=U(s)1_{s\le X^{2\lambda-\xi}}\)，则 \(\sum\alpha_s/\phi(s)\le T(u)\)。余下 \(X^{2\lambda-\xi}<A<T_+\) 用 \(|\varepsilon_d|\ll1/\phi(d)\) 和 (6) 第一行的 b 价，只需
\[
 \sum_{X^{2\lambda-\xi}<A<T_+,\ A\ {\rm odd}}\frac{U(A)}{\phi(A)}
 \ll \frac{1+(\xi+\eta)L}{\lambda L}\ T(u).
\]
在左边插入 \(\log A/(\lambda L)\ge1\) 并写 \(A=p^j w,\ p\nmid w\) 遍计所有精确素幂。给定 w，允许的 \(p^j\) 乘法区间比为 \(X^{\xi+\eta}\)；\(\sum j\log p/\phi(p^j)\) 在此区间为 \(O(1+(\xi+\eta)L)\)，一次幂用 Mertens，高次全和收敛。余 w 按 Euler 积收，截到 \(T_+\) 只比 \(T(u)\) 多一个一致有界因子。先 X，再 \(\eta\)，最后 \(\xi\downarrow0\)，得 (1),(2) 在本子列的界。

若 \(\lambda<0\) 用 BV。若 \(\lambda=0\) 先选任意很小固定 \(\lambda'\in(0,\Delta/2)\)，以 \(A<X^{3\lambda'}\) 为余模，其余仍 Maynard 强余；余模的模型质量 \(\sum U(A)/\phi(d)\ll T(u)/L\) 同 (6) 第一行不放平方即得。对该族按模定符号，用 [LD56 (1)](true-prime.md) 取超半宽度 \(\lambda'\)、主误 \(O(\lambda')\)，故归一绝对和趋零。至此全部子列通过。由 Mertens 得 \(T(z)\ll(1+2\Delta L)^z\)。

## 5. 过半段的总素模价

把 \(\sqrt X<d\le X^{.5+\Delta}\) 分成指数宽 \(\Delta/J\) 的 J 个段，J 先固定，每段再切倍长段，端点可截。对每个小段用该段**上端**给出的 (3)，同段的倍长段数至多 \(\Delta L/(J\log2)+1\)。先 \(X\to\infty\) 后令 \(J\to\infty\)，得到
\[
 \limsup_X\sum_{\sqrt X<d\le X^{.5+\Delta},\ d\ {\rm prime}}
       |\varepsilon_d|\le \frac{D_*}{3\log2}\Delta^3+O(\Delta^4).
\]
故在同一段除去绝对值、把主项还原，所有 \(P(d)P(dt+h)\) 的自然和除 \(\pi_X\) 为
\(\log(1+2\Delta)+O(\Delta^3)+o_X(1)\)，并可对真实 d 任取子集（模型相应换成这组 d 的 \(1/\phi(d)\) 和）。**没有限制 t 的奇偶层、素数性或粗性。** 该代价不能用来补任意剩余真素行的下界。

复算 [rough59.py](rough59.py) 含 (4) 的精确小模型、含重 s 的除数扩张、临界带 \(\eta/\xi\) 方向和两种 h 的自由商计数。
