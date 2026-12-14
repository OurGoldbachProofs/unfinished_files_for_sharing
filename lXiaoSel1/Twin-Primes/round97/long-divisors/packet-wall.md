# LD53 · 真邻素半级外的有号除数包：把输出碰撞带还回输入本身

**范围。** 每个固定 \(h=\pm2\) 分别处理，\(X<n\le2X,\ m=n+h,\ L=\log X,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2),\ H=\mathfrak S X/L^2\)。只需原输入包在**当下 dyad 的奇整数**非负，不需每个除数系数非负，不假设其他区间或其他赋值上非负。这里将 [R97r-P §§1–2](../repository/first.md)、[R97r-Q §§1–2](../repository/joint.md) 的输出分布当作输入，含所列 Fouvry/Maynard 定理；本稿不以 Q 的墙处理、第 3–5 节的标记或秩假设为输入。另用 [Bettin–Chandee Thm 1](https://arxiv.org/pdf/1502.00769v1#page=2)。不是说原素数在所有模上已有超半级绝对等分布；也不主张已有文献没有别的给上下夹的定理。

取充分小的**固定** \(0<\delta\le10^{-3},\ \Delta=\delta^2\)（也可取 \(0<\Delta\le\delta^2\)）。\(P,R,D,C,U\) 完全按 Q §1：P 为素数，R 为 m 有三个不同素因子，指数 \(x<y<z\) 按 \(\log_X\) 读，\(x>.22,\ x+y>.57\)；D 在两不同素因子的较小指数为 \(.22<x\le.43\) 时取 \((x-.22)/.17\)，其余取 0。\( .69491140<C<.69493002,\ 1.57187182<U<1.57187183\)。给定
\[
 W(n)=\sum_{d\mid n}w_d,\quad
 d\ \text{奇},\quad d\le X^{.5+\Delta},\quad |w_d|\le c\,\tau(d)^b,
 \quad M(W)=\sum_d\frac{w_d}{\phi(d)},\quad
 \langle W,f\rangle=\frac L X\sum_{n\ {\rm odd}}W(n)f(m).
\]
此处及以下 n 的和一律在所给 dyad。固定 b、c，可依 X 任选这些实系数。若 \(W\ge0\) 于这些 n，则对每个固定 A，
\[
\begin{split}
 M(W)&\ge-O_A(L^{-A}),\\
 |\langle W,P-2R\rangle-CM(W)|+
 |\langle W,P+D\rangle-UM(W)|
 &\ll \delta |M(W)|+O_{A,\delta,b,c}(L^{-A}).                 \tag{1}
\end{split}
\]
主误差常数绝对。故例如有 \(\eta>0\) 时取足小 \(\delta\) 就有
\[
 (.69491140-\eta)M(W)-O_A(L^{-A})\le
 \langle W,P\rangle\le (1.57187183+\eta)M(W)+O_A(L^{-A}).
\]
(1) 亦允许左侧 W 有号甚至复数，但这时右侧的 \(|M(W)|\) 换成 \(|M(V)|\)，V 为同类包且 \(V\ge |W|\) 在这些 n 上。等价地，有上包时右侧可换成
\[
 \mathcal M(V)=\frac{\mathfrak S}X\sum_{n\ {\rm odd}} V(n)\alpha(n),
 \qquad \alpha(n)=\prod_{p\mid n,\ p>2}\frac{p-1}{p-2}              \tag{2}
\]
不把 V 自动取成不属于这类包的逐点绝对值。

## 1. 输入端的算术还原和两次短平方

先按 (2) 的线性形式计算。对任意 W 有
\[
 \frac{\mathfrak S}X\sum_{n\ {\rm odd}} W(n)\alpha(n)=M(W)+O(X^{-.02}). \tag{3}
\]
确因 \(\alpha(n)=\sum_{r\mid n}a_r,\ a_r=\mu^2(r)\prod_{p\mid r}1/(p-2)\)（r 奇）。先截 \(r\le X^{.1}\)；尾在实际输入 n 上由 \(a_r\ll r^{-1+o(1)},\ \tau(n)=X^{o(1)}\) 省幂。固定 d 时密度 \(1/(2[d,r])\)（方括号内两数指 lcm），取整余总和 \(O(X^{.5+\Delta+o(1)})\)。密度尾乘 \(r^{1/2}X^{-.05}\) 后，局部非恒项在 \(p\nmid d\) 为 \(O(p^{-3/2})\)，在 \(p\mid d\) 为 \(O(p^{-1/2})\)，总乘积 \(\ll X^{o(1)}\)。完整内和给
\[
 \sum_{r\ {\rm odd}}a_r/[d,r]=\frac1d\prod_{p>2}\left(1+\frac1{p(p-2)}\right)
 \prod_{p\mid d}\frac p{p-1}=\frac{2}{\mathfrak S\,\phi(d)}.
\]

固定 \(\lambda=.006,\ Z=X^\lambda,\ l=\log Z\)。只在奇 e 上取
\(c_e=\mu(e)(1-\log e/l)_+\)，合
\(A_f=\sum_{[e,e']=f} c_ec_{e'}\)，有 \(|A_f|\le3^{\omega(f)},\ f\le Z^2\) 方自由。则对全部奇 \(n\sim X\) 一致有
\[
 \xi(n)=\sum_{(n,f)=1}A_f/\phi(f)
    =(1+o(1))\frac{\mathfrak S\alpha(n)}l.                    \tag{4}
\]
这里是纯模型式，没有输出素数假设。后文只需上半，但主常数可同算。

证明 (4)。在 \(\phi([e,e'])^{-1}\) 中展开公因子，公因子 r 上的乘子为 \(\prod_{p\mid r}(p-2)\)；于是
\[
 \xi(n)=l^{-2}\!\!\!\sum_{\substack{r\le Z\\(r,2n)=1}}
 \frac{\mu^2(r)\prod_{p\mid r}(p-2)}{\phi(r)^2}
   \left(\sum_{(u,2nr)=1}\frac{\mu(u)}{\phi(u)}(\log(Z/r)-\log u)_+\right)^2 .
\]
括号一致 \(\ll\alpha(nr)\)，若 \(r\le Z^{1-\epsilon}\) 则为
\((1+o_\epsilon(1))\mathfrak S\alpha(nr)\)。将内权 Dirichlet 级数写成
\(\zeta(1+s)^{-1}\) 乘
\[
 \prod_{p\mid2nr}(1-p^{-1-s})^{-1}
 \prod_{p\nmid2nr}\left(1-\frac1{p-1}\sum_{j\ge1}p^{-j(1+s)}\right).
\]
后者在 0 的总值 \(\mathfrak S\alpha(nr)\)，绝对系数和 \(\ll\alpha(nr)\)，加权 \(\log\) 的一阶绝对矩 \(\ll\alpha(nr)\log L\)；用 \(\sum_{p\mid2nr}\log p/(p-1)\ll\log L\)，可在 \(p=L^2\) 处分。无校正的 \(\sum\mu(u)(y-\log u)_+/u\) 由 Möbius PNT 有界且 \(y\to+\infty\) 时趋 1；将卷积校正的 \(\log\) 位移在 \(\epsilon l/2\) 处分即可。

代入后 r 的剩余权为 \(a_r\) 且 \((r,n)=1\)。一致地
\[
 \sum_{r\le e^y,(r,2n)=1}a_r
     =y/(\mathfrak S\alpha(n))+O((1+\log L)^2),\quad 0\le y\le l.
\]
用 \(1/u\) 卷积：校正乘积为
\(\prod_{p\mid2n}(1-p^{-1-s})\prod_{p\nmid2n}(1-p^{-1-s})(1+p^{-s}/(p-2))\)。
其总值为 \(1/(\mathfrak S\alpha(n))\)，绝对和与一阶绝对矩分别 \(O(1+\log L),O((1+\log L)^2)\)，因为 \(\prod_{p\mid2n}(1+1/p)\ll1+\log L\)。直接用 \(\sum_{u\le e^z}1/u=z_++O(1)\) 得式。故 r 的末 \(\epsilon l\) 只费 \(O(\epsilon)+o(1)\) 相对量，令 \(\epsilon\downarrow0\) 得 (4)。

## 2. 两端模数的非零频与正主项

只用 [R86r §2](../../round86/repository/double-wall.md) 非零频部分，**绝不沿用该稿零频的 Möbius 消去**。若奇 \(D,E\le X^{.515}\) 各有任意固定除数幂有界的独立权 \(u_D,v_E\)，则对任意固定 B
\[
 \sum_{n\ {\rm odd}}\sum_{D\mid n,E\mid m}u_Dv_E
  =\frac X2\sum_{(D,E)=1}\frac{u_Dv_E}{DE}+O_B(XL^{-B}).   \tag{5}
\]
为明确量词：先以 \(L^{-C(B)}\) 宽在 n 的两个公共端点磨光，对 \(\tau(n)\tau(n+h)\) 的足高固定矩用 Cauchy；模型绝对质量只损固定对数幂。按倍长 M,N 分 D,E，\(MN<X^{.99}\) 直接取整。其余因 \(D,E\) 都奇，两根同时可解当且仅当 \((D,E)=1\)。在 \(n=Dl'\) 对奇 \(l'\) Poisson，整块非零频 \(k\asymp A\) 的相位为
\((-1)^k\exp(-2\pi i k(h/2)\overline D/E)\)，振幅
\(Y\widehat V(kY),\ Y=X/(2DE)\)。按 M,N,A 各一次的对数导数同有
\(L^{O_b(1)}Y(1+AY)^{-b}\) 上包（此 b 可任取固定大数）。\(A>X^{.06}\) 频尾可忽略。余下三重分部求和后用 Bettin–Chandee (1.2)，\(\vartheta=\pm1,\ A/(MN)\ll1\)，三个独立二范数乘积 \(\ll(AMN)^{1/2}X^{o(1)}\)。如 R86r 消去 \(AY\)，得到任意 \(\epsilon>0\) 下
\[
 \ll_\epsilon X^\epsilon
 \{X^{.15}(MN)^{.70}(M+N)^{.25}+(MN)^{.875}(M+N)^{.125}\}
 \ll_\epsilon X^{.99975+\epsilon}.
\]
端点与零频按前述总量还原即得 (5)。

令 \(\mathcal B\) 是任意子集
\(1\le b'\le X^{.502},\ P^-(b')>X^{.165}\)（独立于 n），
\(J=\sum_{b'\in\mathcal B}1/b'\ll1\)。对 W 非负，
\[
 \frac L X\sum_{n\ {\rm odd}}W(n)
    \sum_{\substack{b'\mid m\\ b'\in\mathcal B}}
       \left(\sum_{e\mid m/b'}c_e\right)^2
   =(1+o(1))\,\frac J\lambda\,M(W)+O_A(L^{-A}).                 \tag{6}
\]
(6) 中的 \(o(1)\) 一致。证明：合并每个 \(E=b'f\) 的系数，仍受固定除数幂控制，\(E\le X^{.514}\)。用 (5)，由于 \(P^-(b')>Z\)，去掉零频的 \((d,b')=1\) 仅费 \(X^{-.165+o(1)}\)，因为在 d 的调和和中指定 \(p\mid b'\) 先付 \(1/p\)。所以主项是
\[
 \frac{LJ}2\sum_{d,f}\frac{w_d A_f}{df}1_{(d,f)=1}.
\]
此时已不含 b'。关键是下面的重新取样：
\[
 \frac{1_{(d,f)=1}}{df}
  =\frac2X\sum_{n\ {\rm odd}}\frac{1_{d\mid n}1_{(n,f)=1}}{\phi(f)}
     +O\!\left(\frac{\tau(f)}{X\phi(f)}\right).
\]
因只剩 \(d\le X^{.5+\Delta}, f\le Z^2\)，总取整误差省幂。于是主项成为 \((LJ/X)\sum W(n)\xi(n)\)。在**这一步**用非负与 (4)；由 (3) 恰得 (6)。若把 (5) 的零频先逐 d 绝对化，或把 f 各项先绝对化，均没有此相对结论。

## 3. 与两个输出的接缝

取 Q 代理的粗权 \(\psi=1_{P^-(m)>X^{.165}}\)。全墙由 (6) 取
\(X^{.5-2\delta}\le b'\le X^{.5+2\delta}\) 的全部粗数覆盖，对粗 m 有 \((\sum_{e\mid m/b'}c_e)^2=1\)。
此时 \(J\ll\delta+o_X(1)\)：b' 至多三素，固定前几素，各调和和有界，最后一素在宽 \(4\delta\) 的指数段且下端至少 .165，Mertens 即可。类似地，输出单一指数 .43 的 \(O(1/L)\) 边带取相应素数 b'，\(J=o(1)\)；若另设同类的 .22 端口亦同。R 判定 \(x+y=.57+O(1/L)\) 即 \(z=.43+O(1/L)\)。m 粗而非方自由总费 \(O(X^{-.165+o(1)})\)。取 \(\mathcal B=\{1\}\) 则 \(O(\psi/L)\) 的误差总计 \(O(|M(W)|/L)+O_A(L^{-A})\)。若有号，以上全以 V 支付。

具体的分布输入为 P (3) 及 Q §2：\(\rho,\sigma\ll\psi\) 对 \(q\le X^{.5+\Delta}\) 奇惟一固定余类 h 的绝对误差之和任意对数幂可省，
\(L X^{-1}\sum_{m\sim X}(\rho,\sigma)=(C,U)+O(\delta)+o_X(1)\)，
除前述墙、重素、边带外
\[
          \rho=P-2R,\qquad \sigma=P+D+O(\psi/L).
\]
这里换用 \(\Delta=\delta^2\) 只依赖 P §2 中 \(9\Delta<\delta,\ 4\Delta<.165,\ \Delta\ll.00125\)，及 Q §2 三分时 \(2\delta\) 超过所需 \(\Delta+O(\delta/100)\)；不涉及变 k 的极限。逐模误差乘 \(w_d\) 用单模粗界与固定除数矩 Cauchy；主项 \((m,d)=1\) 可去，因 m 粗；端点平移 h 损 \(X^{-1+o(1)}\) 归一量。两代理直接给各自主项常数乘 \(M(W)\)。为控制有号时的主系数误差，由 (3) 有 \(|M(W)|\le M(V)+O(X^{-.02})\)。合 (6) 得 (1)。

## 4. 真平方与全选择；尚欠的数

任取一批奇数 \(t\le X^{.5+\Delta}\)，取
\[
 W(n)=\sum_{t\mid n}\zeta_t \left|\sum_{d\mid n/t}u_{t,d}\right|^2,
 \qquad |u_{t,d}|\ll\tau(td)^b,\quad td^2\le X^{.5+\Delta}.
\]
系数与截至点可任意依 t，\(|\zeta_t|\le1\)；V 取全部 \(\zeta_t=1\)。按 \(t[d,e]\) 合模即可用 (1)。故各行按真输出**事后**挑符号，两个等式的误差也能逐行取绝对值后求和。上界中乘 \(\delta\) 的是
\[
      M(V)=\sum_t\sum_{d,e}
        \frac{u_{t,d}\overline{u_{t,e}}}{\phi(t[d,e])},
\]
而非内项绝对值之和。要逐行估两个误差可分别取一次符号。选 \(u_{t,d}=\mu(d)(1-\log_Xd/a_t)_+\)，\(a_t\) 在任意固定正紧段，\(t X^{2a_t}\le X^{.5+\Delta}\)，且 \(P^-(t)>X^\epsilon\) 或 \(t=1\)。按 [R97m §4](../lead/moment.md) 的纯模型，
\(M(V)=(1+o(1))(\mathfrak S/L)\sum_t1/(a_t\phi(t))\)；因此换成 \(H^{-1}\) 计数即把每行的模型换为 \(1/(a_t\phi(t))\)，包括 \(\log_X t\ge .5\) 的新行，后者需 \(2a_t\le\Delta\)。这是代理身份式而不是 BV 在这些原真素行上的延伸等式。

更一般若有许多非负包 \(W_i\)，逐 d 满足 \(\sum_i|w_{i,d}|\le c\tau(d)^b\)，则 \(\sum_i\) 同样可逐包取绝对值，只需对所选符号用 \(V=\sum_i W_i\)；含任意签名展开的单包甚至不要求有平方分解。不能在含原素性的稀薄子样本上才验证正性。不能因固定 \(\delta\) 可任意小就把两种输出都替成 P；真 R、D 的同一输入相关未分别确定。故未得孪生素数下界。

复核入口：同目录 wall53.py。只检验有限代数、级数与有号项，不代替上游解析证明。
