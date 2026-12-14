# R89r-B · 同格、同余、双侧小部相同的正号替身

**整数纸笔结论。** 这是 [R89r](central-rows.md) 在不追一枚指定大除数时的另一种用法，改用逐模 CRT 直接估计以保两侧、短格和固定幂粗度。保留 \(n-2,n,n+2\) 的所有小素身份和**每个重数**；不是保留三者的素性。以下只有最后的二择调用 [R75](../../round75/lead/overview.zh.md)，其余不用分布假设或 BFI、BC。

## 1. 精确量词与两档

写 \(L=\log X,\ \ell=\log L,\ I=(X,2X]\)。取一档：

* 宽档 W：\(a=.304,\ D=X^a\)。固定 \(h=2\) 或 \(-2\)，输入为 \(n=pq\in I,\ D<p<q\) 且 **\(n+h\) 为素数**；p,q 为素数。
* 平衡档 C：\(a=1/2,\ D=\sqrt X/2\)。输入为 \(n=pq\in I,\ D<p<q\)，p,q 为素数；不要求移位为素数。这一档至少 \(\gg X/L^2\) 个输入，例如取 \(.70\sqrt X<p\le.80\sqrt X,\ 1.50\sqrt X<q\le1.60\sqrt X\)，用 PNT。

两档均可取 \(0\le t<a\)，\(0<\epsilon<\min(.05,a-t)\)。每个 X **先取一个**任意奇模 \(1\le Q\le X^t\)（可为 1），同一 X 的全部输入共用它。记
\[
 \lambda=1-a+t+\epsilon,\quad \kappa=\epsilon/100,\qquad
 Y=X^{1/u},\quad z(v)=\prod_{\ell'\le Y,\ \ell'\ {\rm prime}}
                (\ell')^{v_{\ell'}(v)} .
\]

对任意 \(\eta>0\)，存在依赖 \(\eta,\epsilon\) 的充分大的**固定** u，使对充分大的 X，除至多 \(\eta X/L^2\) 个输入外，每个输入都有至少 \(X^{1-a+\epsilon/2}\) 个不同的 \(n'\in I\)，满足
\[
\begin{split}
&0<|n'-n|\le X^\lambda,\qquad n'\equiv n\pmod Q,\\
&z(n'+j)=z(n+j)\quad(j=-2,0,2),\\
&n'=d_1d_2,\qquad d_i>D,\qquad \mu(n')=\mu(d_1)=\mu(d_2)=1 .
\end{split}                                                              \tag{1}
\]
此外它们满足下节的有号和 \(C_D(n')>0\)。特别 \(n'\) 是平方自由、至少四素、偶数枚素因子的整数；\(n'\) 与 \(n'+h\) 在 W 档都无 \(\le X^{1/u}\) 的素因子，故各自的总因子数至多 \(\lfloor u\rfloor+1\)。没要求不同输入使用互不相交的替身。也可改用 \(u=\ell\)，此时例外数对每个固定 A 都为 \(O_A(X/L^A)\)，牺牲了**固定**幂粗度。两档的例外界均对预先给定的 Q 一致，非同一批例外对全部 Q 同时有效。

## 2. 同一记录上的有号总差

分 I 为 \(\lceil X^{1-\lambda}\rceil\) 个等长半开格 B。只看奇 n 且 \((n,Q)=1,\ z(n)=1\)；写 \(s_\pm=z(n\pm 2)\)。标签是
\(v=(B,n\bmod Q,s_+,s_-)\)。W 档另要求 \(s_h=z(n+h)=1\)（此处下标 h 按符号识别）。p,q 终大于 Q 及 Y，故输入满足。令
\[
 C_D(n)=\mu^2(n)\sum_{\substack{d\mid n\\ D<d<n/D}}\mu(d).
\]
互补 d 与 n/d 同在窗中，\(\mu(n)=-1\) 时相消。每个输入恰给 \(-2\)。若 \(C_D(n')>0\)，则 \(\mu(n')=1\) 且至少一对互补除数同为正号，即 (1) 的因子条件。

令 \(u\) 为充分大的常数或 \(u=\ell\)。以下估计均可取某个 \(c_\epsilon>0\)。只需证明
\[
\begin{split}
 \sum_{v:\,s_+,s_-\le X^\kappa}\left|\sum_{n\ {\rm in}\ v} C_D(n)\right|
       &\ll_\epsilon \frac{X}{L^2}\exp(-c_\epsilon u\log u),\\
 \#\{\text{输入}:\max(s_+,s_-)>X^\kappa\}
       &\ll_\epsilon \frac{X}{L^2}\exp(-c_\epsilon u\log u).
\end{split}                                                               \tag{2}
\]
小格内不再要求输入的两个素数或 W 档的真素移位，只保上述标签。通用筛：沿 [R89r §4](central-rows.md) 的二分小素块，\(l=\lfloor\kappa u/10\rfloor,\ k_i=2(l+i)\)。在每块取至 \(k_i\) 阶的上容斥 \(U_i\)，其末阶无号项 \(D_i\)；合成 \(U=\prod U_i\) 及 \(E=\sum D_i\prod_{j\ne i}U_j\)。对过筛指示有 \(0\le U-1_{\rm pass}\le E\)。对块 \(i\) 的奇素坏率 \(g_p\le3/p,\ g_p<1\)，局部无坏因子乘积 \(\Pi\) 满足 U 与 E 的独立模型均值分别为 \(\Pi(1+O(\delta_u)),O(\delta_u\Pi)\)，
\(\delta_u\ll\exp(-2c_\epsilon u\log u)\)。
这是因每块 \(\sum g_p\ll1,\prod(1-g_p)\gg1\)，末阶相对误差 \(\ll C^{k_i}/k_i!\)，各块相加后乘积误差同阶。此处实际非零坏率至少一根、最多三根，3 处若三根全占则该格直接为空，绝不给它分母。附加模 \(g\le Y^{4l+4}\le X^\kappa\)，每 g 的展开重数（含可选根）至多 \(X^{o(1)}\)。坏率为零的素可直接忽略。

## 3. 对小标签逐格求和

可先去 \(\mu^2(n)\)；粗条件下平方例外数 \(\ll X/Y+\sqrt X\)，按 Cauchy 和 \(\sum\tau(n)^2\ll XL^3\) 的绝对代价远低于 (2)。保留 \(P^-(d)>Y\)。固定格内的 \(a_0=n\bmod Q,s_\pm\)；两小部互素且皆奇，若不相容直接舍弃。先合
\[
 n\equiv a_0\pmod Q,\qquad n\equiv\mp2\pmod{s_\pm},\quad
 M=[Q,s_+,s_-].
\]
其共同类 \(a_*\bmod M\) 是单位类。若 \((d,M)>1\) 该项空，故以下只取 \((d,M)=1\)。还要 n 奇且 \(d\mid n\)，这给出模 \(2Md\) 的单类。剩余小素条件是各 \(p\le Y,\ p>2\) 不除
\[
 n\,[(n+2)/s_+]\,[(n-2)/s_-].
\]
若 \(p\nmid M\)，则排三根。若 \(p\mid s_j\)（\(j=+\) 或 \(-\)），只需该端不要再多一层 p。若 \(v_p(M)>v_p(s_j)\)，由 \(a_*\) 已判定成败；若二者相等，排掉一个升幂根，坏率 \(1/p\)。若 \(p\mid M,\ p\nmid s_+s_-\)，也已由 \(a_*\) 判定。故筛因子 \(\Pi_{a_0,Q}(s_+,s_-)\) 与 d 无关，支持所有重数；遇到确定失败、相容性失败或 3 根全占时约定为 0。

**合模的费用不能再乘 Q。** 对均匀奇 n，\(M^{-1}\Pi_{a_0,Q}\) 正是给定 \(a_0,s_+,s_-\) 及 \(z(n)=1\) 的相对密度，因它只涉及有限次 CRT 条件。忘掉 Q 的单位要求直接得
\[
 \sum_{a_0\bmod Q}^{*}\frac{\Pi_{a_0,Q}}{M}
 \le \frac{1}{s_+s_-}\!
 \prod_{\substack{2<p\le Y\\p\nmid s_+s_-}}(1-3/p)
 \prod_{p\mid s_+s_-}(1-1/p)
 \ll \frac{G_3(s_+)G_3(s_-)}{s_+s_-\log^3Y},
 \qquad G_3(s)=\prod_{p\mid s,\ p>3}\frac{p-1}{p-3}.                \tag{3}
\]
若 \(3\nmid s_+s_-\)，右侧第一个乘积实际为 0。对一个自由小部 \(s\) 累加，\(\sum_{P^+(s)\le Y}G_3(s)/s\ll\log Y\)，按欧拉因子首项 \(1+1/p+O(p^{-2})\) 即得。于是 (3) 合计为 W 档 \(\ll\log^{-2}Y\)，C 档 \(\ll\log^{-1}Y\)。

用 U 代替真实筛，有号差用 E 作无权上界。每个 d 的 n 区间是 \(B\cap(Dd,\infty)\)，d 最大 \(2X/D\)。每一 CRT 单类的计数余 \(O(1)\)；逐个格、余类、两小部、d、g 全付，总计至多
\[
 X^{1-\lambda+t+2\kappa+(1-a)+\kappa+o(1)}
       =X^{1-\epsilon+3\kappa+o(1)} .                                  \tag{4}
\]
因此主要积分为
\[
 \frac{\Pi_{a_0,Q}}{2M}
 \int_B\sum_{\substack{D<d<y/D\\P^-(d)>Y,\ (d,M)=1}}\frac{\mu(d)}{d}\,dy,
\]
另有 \(O(\delta_u)\) 倍的相应无权积分。撤掉 \((d,M)=1\) 绝对损 \(\ll \tau_0 L/Y\) 于内和，\(\tau_0=1+\log M/\log Y=O(1+u)\)，因为仅 \(p>Y\) 有关。由 [R89r (4)](central-rows.md) 的素数积分（W 档可先拆为 \(O(L)\) 个单位对数段，或直接对整段用同一 PNT），有号内和为区间 \(\log_Y d\) 上 \(\rho'\) 的积分，无号为 \(\omega\) 的积分，误差 \(\ll L e^{-c\sqrt{\log Y}}\)。这里 W 档区间可至 \(.696u+O(1/\log Y)\)，故将原证明的素数积分上端由 \(.6u\) 改至 \(.71u\)，没有别的改动。两档下端均 \(\ge.30u\)。由 \(\rho'(v)=-\rho(v-1)/v\) 和 \(\rho(m)\le1/m!\)（后者由 \(v\rho(v)=\int_{v-1}^v\rho(s)\,ds\) 归纳），有号密度 \(\ll e^{-2c_\epsilon u\log u}\)，无号密度有界。W 档区间长度 \(O(u)\)，C 档 \(O(1/\log Y)\)。配合 (3)，B 的长度只累计一遍，\(\log Y=L/u\) 带来的 u 的固定次幂全部可用减小 \(c_\epsilon\) 吸收。这给出 (2) 第一式。

## 4. 真输入的大标签尾

超过 \(X^\kappa\) 的只能是自由标签 \(s=z(n+j)\)，W 档 \(j=-h\)，C 档任一。无需保留格和 Q。若 \({\rm rad}(s)\le X^{\kappa/2}\)，则 \(n+j\) 有 \(b^2\) 整除，\(b>X^{\kappa/4}\)，总价 \(\ll X^{1-\kappa/4}+\sqrt X\)。否则令 \(a_1=\lfloor\kappa u/4\rfloor\)，对 \(s\) 的不同素因子 \(\log p/\log Y\) 作 \(a_1\) 阶初等对称多项式，值至少 \((\kappa u/4)^{a_1}/a_1!\)，见 [R89r §3](central-rows.md)。展开后附加条件 \(b\mid n+j\)，其中 b 为 Y 光滑平方自由数，\(\omega(b)=a_1,\ b\le X^{\kappa/4}\)；b 上权是 \(\prod_{p\mid b}\log p/\log Y\)。

以无权的 \(D<d<n/D,\ d\mid n,\ P^-(d)>Y\) 上包输入（每输入有两枚）。保留 n 奇且 \(z(n)=1\)，W 档再保 \(z(n+h)=1\)。对固定 b,d 先取模 \(2bd\) 的一类。每奇 \(p\le Y,\ p\nmid b\) 须排 w 个根，W 档 \(w=2\)，C 档 \(w=1\)；若 \(p\mid b\) 则这些根均已排除，因 j 与 0（及 W 档的 h）模奇 p 互异。取 §2 的 U 上筛，所有取整余至多 \(X^{1-a+\kappa+\kappa/4+o(1)}\)，对称多项式下界之倒数不超过 1。固定 b 的无权主价
\[
 \ll \frac{X}{b\log^w Y}
          \prod_{p\mid b}(1-w/p)^{-1}
          \sum_{\substack{D<d\le 2X/D\\P^-(d)>Y}}\frac1d
 \ll \frac{Xu^3}{bL^2}\,3^{a_1}.
\]
最后用了 §3 的两档区间长度差异。由 \(\sum_{p\le Y}\log p/(p\log Y)\ll1\)，权合计 b 后再除掉对称多项式下界，至多给 \(O_\epsilon(Xu^3(C_\epsilon/u)^{a_1}/L^2)\)，即 (2) 第二式。

## 5. 从小有号差严格转出不同整数

记小标签每格的输入数为 \(N_v\)。若格内有号和绝对值超过 \(N_v\)，把整格列为例外，输入总损失不超过 (2) 第一式。再去掉 \(N_v< X^{1-a+3\epsilon/4}\) 的格，按格数总损失
\[
 \ll X^{1-\lambda+t+2\kappa+1-a+3\epsilon/4}
 = X^{1-\epsilon/4+2\kappa}.
\]
余格有至少 \(2N_v\) 的负质量，故有至少 \(N_v\) 的**正部质量**。每一正部整数仅贡献 \(\le\tau(n')\le2^{u+1}\)，因 \(z(n')=1\)。所以不同整数至少 \(N_v/2^{u+1}\ge X^{1-a+\epsilon/2}\)，全与输入不同，且有 (1)。先定 \(\eta,\epsilon\)，再按 (2) 的常数定 u，最后取足够大的 X；若 \(u=\ell\)，(2) 的右侧可比任何 \(XL^{-A}\) 小。此处不能对每个 n 单独选择 Q，亦没有宣称新整数的另一端是素数。

**一次实际固定差代入（依赖 R75 的项目纸稿）。** 取 W 档，\(Q=1,\epsilon=.002\)。对任一固定方向，R75 给 \(\liminf N_{.304}/H_X>.005858\)，其中 \(N_{.304}\) 是素或半素的 n 且 \(n+h\) 是素数，\(H_X=\mathfrak S_2 X/L^2\)。忽略 \(O(\sqrt X)\) 个平方后，取 \(\eta\) 使本稿输入例外数 \(<.0001H_X\)。故充分大 X 上，或有 \(>.0028H_X\) 个真双素，或有 \(>.0029H_X\) 个 (1) 的真半素输入，每个都至少有 \(X^{.697}\) 个距离 \(\le X^{.698}\) 的替身；也可任选一个共同奇模 \(Q\le X^{.2}\)，距离改为 \(X^{.898}\)，其余数值不变。此二择的第二项不是双素，不能用同记录的正部当成原先的真素移位。C 档则不靠 R75，例如 \(Q=1,\epsilon=.002\)，距离 \(\le X^{.502}\)，每个成功输入至少 \(X^{.501}\) 个替身。
