# R90r · 移位素数与双除数的中点权：小素记录提高到任意次幂以下

**纸面命题。** 由[工具笔记的互补除数恒等式及 R88r](../../round88/repository/signed-tables.md) 出发，仍是同一 X、同一 \(h=\pm2\) 的两端真样本。不靠 Hughes 改写。关键分开两件事：合并小素子集以后，非空记录按**绝对值之和**计不再损失一个对数；跨平方根的真实素数模数中，通常有一枚不太小的内部因子，余下的没有这段因子，按稀薄度付。结合起来不再受原 BFI III 账户 \(\log Y\ll\sqrt L\) 的限制。不声称原尖角在大范围的**全表**，亦不声称有了正孪生下界。

## 1. 结论

固定 \(h=2\) 或 \(-2\)，\(I=(X,2X],m=n+h,\ L=\log X,\ell=\log L,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\)，
\(H=\mathfrak S X/L^2,\ B_X=H^{-1}\sum_{n\in I}1_P(n)1_P(n+2)\)。
取
\[
       W=L/u,\quad Y=e^W,\quad u\to\infty,\quad u\le L^{9/10}.
\]
令 \(z(n)=\prod_{p\le Y}p^{v_p(n)}\)。取任意固定偶光滑概率密度 \(\phi\) 支撑在 \([-1,1]\)，设
\[
 K(x)=\int (x+Wt)_+\phi(t)\,dt,\quad
 U(n)=\sum_{d\mid n}\mu(d)K(\log(\sqrt n/d)),\quad
 V=\mu^2 U,\quad E=1_{\mu=1}U,\quad P_*(n)=1_P(n)\log n .
\]
允许每一轴的 \(\phi\) 不同。写
\[
 \mathcal M(A,B)_{r,s}=(\mathfrak S X)^{-1}
       \sum_{\substack{n\in I\\z(n)=r,\ z(m)=s}}A(n)B(m),\qquad
 {\bf e}=1_{(r,s)=(1,1)}.
\]
则在整个矩阵的 \(\ell^1\) 范数下，
\[
 \boxed{\quad\mathcal M(V,P_*)={\bf e}+o(1),\qquad
 \mathcal M(V,V')={\bf e}+o(1).\quad}                                    \tag{1}
\]
单真素移到首轴同样成立。更小的 Y 也能保其全部记录，只须以 \(W=L^{1/10}\) 做权后忘掉高标签。若只要**双空档**一格，(1) 允许任意一轴直接取原尖角 \(K(x)=x_+\)，这对任意 \(2\le Y=X^{o(1)}\) 成立（小 \(Y\) 见 §6）。固定而充分大的 u 的版本是
\[
 \limsup_X\|\mathcal M(V,P_*)-{\bf e}\|_1\ll_\phi \frac{(1+\log u)^3}u,
 \qquad
 \limsup_X\|\mathcal M(V,V')-{\bf e}\|_1\ll_{\phi,\phi',A} e^{-Au}          \tag{2}
\]
对任意固定 \(A>0\)，同样适用于上述尖角单格。常数不为有限 X 设计。

由 \(K(x)-K(-x)=x\)，平方自由上互补配对给逐点 \(V=E+P_*/2\)，\(n>1\)。故上述全表和单格各自在许可条件下满足
\[
 \mathcal M(E,P_*)=(1-B_X/2){\bf e}+o(1),\qquad
 \mathcal M(E,E')=(B_X/4){\bf e}+o(1) .                                 \tag{3}
\]
固定 u 的上极限误差沿用 (2) 第一档。这里 \(P_*P_*\) 的替换只用 \(B_X=O(1)\) 的二根上筛及端点。相差 2 时偶 n 有一端为 4 的倍数，所以始终只需奇 n。E 有正有负；(3) 第二项仍含未知 \(B_X\)，不能用 (1) 的两个 1 相减再冒充新主项。

## 2. 先合并标签：任意尺度的绝对估计

下文只取奇平方自由 r。对所有 \(2\le Z\le Y,\ w=\log Z\) 令
\[
 F_r(x)=\sum_{b\mid r}\mu(b) K(x-\log b),\quad
 G_*(r)=\prod_{p\mid r}p/(p-2).
\]
置 \(A(1)=2L\)（只在 \(x\le L\) 用它），\(A(p)=\log p\)，\(\omega(r)\ge2\) 时 \(A(r)=\sup_{\mathbb R}|F_r|\)。前二者分别用 K 增长界及 \(0\le K'\le1\)。后者 \(F_r\) 支撑于 \([-W,\log r+W]\)，因为 K 在两端分别为零与线性。对每个固定 \(b_*>0\)，
\[
 \sum_{\substack{r>1,\ P^+(r)\le Z\\r\ {\rm odd\ squarefree}}}
       \frac{G_*(r)A(r)}r\,r^{b_*/w}\ \ll_{\phi,b_*}\ W .                   \tag{4}
\]
真素 r 的部分由 Mertens 即得。其余对 \(F_r''\) 作傅里叶变换后除以频率平方；因 \(K''(x)=W^{-1}\phi(x/W)\)，频率取 \(t/W\)（弧度制），
\[
 A(r)\le\frac W{2\pi}
 \int_{\mathbb R}\frac{|\widehat\phi(t)|}{t^2}
         \prod_{p\mid r}\min(2,|t|\log p/W)\,dt .
\]
确实 \(F_r\) 紧支撑，零频处至少二次消失的乘积消掉奇性。按 (4) 的权把 \(\omega(r)\ge2\) 的乘积求和，\(|t|\le1\) 给 \(O_{b_*}(t^2)\)，因为一次因子和 \(\ll e^{b_*}|t|\)。\(|t|>1\) 给 \((1+|t|)^{O_{b_*}(1)}\) 的常数倍：按 \(\log p\le W/|t|\) 与其余拆，前者用 \(\sum\log p/p\)，后者用 Mertens。积分收敛。此步是磨光用处；没有先对每个 b 取绝对值。若只证明空档，始终只有 r=1，不需 (4)。

对 \(z(n)=r\) 的平方自由 n 有精确式
\[
 V(n)=\sum_{\substack{d\mid n/r\\P^-(d)>Y}}\mu(d)
                       F_r\big(\log(\sqrt n/d)\big).                     \tag{5}
\]
若先按更小 Z 取 \(r=z_Z(n)\)，将式中 Y 改为 Z，F 仍用同一 W，等式不变。用约定 \(P^-(1)=\infty\)。


## 3. 大记录不能粗乘总除数矩

固定 \(\kappa=10^{-5}\)，以下要求 u 足够大。只要任一 V 轴的 \(z(n)>X^\kappa\)，该部分在 (1) **逐项取绝对值**的归一总价 \(\ll_A e^{-Au}\)，任意固定 A。证明如下。

**粗上筛约定。** 两端分别要求某些互素奇整数 \(b_1,b_2\le X^{2\kappa}\) 整除，且两端各自的 \(Z_i\)-小素已在 \(b_i\) 的素因子内，\(2\le Z_i\le X^{.001}\)。不要求精确重数。则在 I 的上价
\[
 \ll \frac{X G_*(b_1)G_*(b_2)}{b_1b_2 \log Z_1\log Z_2}.                      \tag{6}
\]
在奇类及指定两条件上，略去 \(p\mid b_1b_2\) 的筛，在剩余素上按两端各排一个不同根。双根因子 \((1-2/p)\le(1-1/p)^2\)；略去 \(p\mid b_1b_2\) 处至多付 \(p/(p-2)\)，故 (6) 中取 \(G_*\) 而不只取 \(\prod(p-1)/(p-2)\)。精确主项仍须按各根重算。取 [R89r-B §2](../../round89/repository/short-records.md) 的上筛，按最大截点的二分块、截度 \(2(24+i)\)，每块素数倒数和有界，主项相对费用 \(O(1)\)，展开模 \(\le X^{.100}\)，每模重数 \(X^{o(1)}\)，取整余足够。同法用于仅一端、长度 \(\gg X^{.43}\) 的独立变量，允许 p 在给定子段；亦允许 \(k,ak+h\) 上筛，此时再乘 \(G_*(a)\) 即足。系数是否含某素必须在该素处先判定。

**记录缩级。** 对每个 V 轴真平方自由整数 n，置 \(Z_j=Y^{2^{-j}}\)，取最小 j 使 \(r_j=z_{Z_j}(n)\le X^\kappa\)。写 \(w_j=\log Z_j,\ u_j=L/w_j=2^j u\)。若截点降至 2 以下，前一截点 <4，平方自由条件下对应小部 ≤6，故终不需要用这一层。当 \(j\ge1\)，取若干 \(Z_j<p\le Z_{j-1}\) 的真因子乘积 f（依序首次超过即可）使
\[
 X^\kappa< b=r_j f\le X^\kappa Y\le X^{2\kappa}.
\]
当 \(j=0\) 取 \(f=1,\ b=r_0\)。每固定 j，
\[
 |V(n)|\le 2^{u_j+1} A(r_j)
\]
由 (5) 及余商的素因子数即得。若某一轴是 \(P_*\)，就用 \(b=1,\ Z=X^{.001},\ |P_*|\le2L\)。于是 (6)（用 \(G_*\)）分离两轴；每 V 轴的因子上价，取 \(C_*>0\) 任意固定，为
\[
 \begin{split}
 &\frac{2^{u_j+1}}{w_j}
 \sum_{r_j,f}\frac{G_*(r_j f)A(r_j)}{r_j f}
 \ \ll_{C_*}\ u_j\,2^{u_j}\exp(-1_{j\ge1} C_*\kappa u_j).
 \end{split}
\]
对 \(j\ge1\) 插入 \((b/X^\kappa)^{C_*/w_j}\)，r 部分由 (4) 及 \(A(1)=2L\)，f 部分的欧拉积 \(\ll_{C_*}1\)，因为仅一段、\(p^{C_*/w_j}\le e^{2C_*}\)。对 \(j=0\) 舍掉这个插入。素数轴因子 \(2L/\log(X^{.001})\ll1\)。若一轴起码 \(j\ge1\)，取 \(C_*\) 足够大即可对这条及另一条轴的 j 求和，得到宣称的界。没有把平滑部超过定幂的概率与 \(\tau(n)^2\) 的全局矩直接相乘。

此后可限 \(r=z(n),s=z(m)\le X^\kappa\)，且平方自由。对 V 轴去掉余商的大素平方禁令，即在这些格上采用 (5) 的右侧，误差在两式都是 \(o(1)\)：平方例外 \(\ll X/Y+\sqrt X\)，每个 V 轴原式和右侧 \(\ll L\tau(n)\)，Cauchy 配固定次除数矩给 \(L^{O(1)}(Y^{-1/2}+X^{-1/4})\)。这里只需对允许的 u 一致趋零，固定 u 档在取上极限时这部分也消失。

## 4. 有号调和层及其归一

以下 r 的和只取奇平方自由 Y 光滑 \(r\le X^\kappa\)。对于 \(\psi(d)=d\) 或 \(\varphi(d)\)，\(y\in[.9X,2.1X]\)，\(x=\tfrac12\log y\)，定义
\[
 T_{r,\psi}(y)=\sum_{P^-(d)>Y}\frac{\mu(d)}{\psi(d)}F_r(x-\log d),
 \qquad
 T^+_{r,\psi}(y)=\sum_{P^-(d)>Y}\frac{|F_r(x-\log d)|}{\psi(d)}.
\]
因核的左支界，各和只需 \(d\le 2\sqrt X Y\)，含 \(d=1\)。有一致界
\[
 \begin{aligned}
 \sum_r\frac{G_*(r)}r
  \left|T_{r,\psi}(y)-e^\gamma W\,1_{r=1}\right|
      &\ll_A W e^{-Au}+o(W),\\
 \sum_r\frac{G_*(r)}rT^+_{r,\psi}(y)&\ll u^2W.                         \tag{7}
 \end{aligned}
\]
其中 \(\gamma\) 为 Euler 常数，\(o(W)\) 可被 \(W L^{-B}\) 控制，对任意固定 B。仅需空档时只取 \(r=1\)。

这里给出统一推导，以免把固定 u 时的大常数移植到增长 u。用变量 \(t=(\log d)/W\) 至 \(.6u\)。[R89r §4](../../round89/repository/central-rows.md) 的调和反演在此给
\[
 \sum_{P^-(d)>Y}\frac{\mu(d)}d\,\delta_{\log_Y d}
       \longmapsto \delta_0+\rho'(t)dt,\qquad
 \sum_{P^-(d)>Y}\frac1d\,\delta_{\log_Y d}
       \longmapsto \delta_0+\omega_{\rm B}(t)dt ,                    \tag{8}
\]
\(\rho\) 为 Dickman 函数，\(\omega_{\rm B}\) 为 Buchstab 函数，在 \(0<t<1\) 定义为 0。区间误差 \(O(L^C e^{-c\sqrt W})\)。证明：素数测度以 \(dt/t\)（\(t>1\)）替换，逐区间误差由经典 PNT 给出，k 项卷积代换 k 次，取系数 \((\pm1)^k/k!\)。每列截至 \(.6u\) 的总质量至多 \(\log u+O(1)\)，故代换误差只乘 \(O(u)\)。重素漏项在原和中至多 \(O(L/Y)\)，产品卷积中按两位置重合也只 \(O(u/Y)\)。且 \(d/\varphi(d)=1+O(u/Y)\) 在此一致。所得连续部分密度 \(g_\pm(t)\) 满足 \(t g_\pm(t)=\pm(1+\int_0^{t-1}g_\pm(v)dv)\)（\(t>1\)），正负正是 (8) 两项。因 \(0\le\omega_{\rm B}\le1\)，任意长度 b 的 t 窗内无号质量 \(\ll 1+b\)。对 (7) 求和时，F 及其绝对值在相应段的上界与变差至多 \(O(L\tau(r))\)，且 \(\sum G_*(r)\tau(r)/r\ll W^2\)。因此分部求和的累计代换费确为任意对数节省；无号式再用 (4) 及总质量 \(O(u)\) 得证。

由 \(v\rho(v)=\int_{v-1}^{v}\rho(t)\,dt\)（v≥1）及单调性，\(\rho(j)\le1/j!\)。并且 \(\int_0^\infty \rho=e^\gamma\)：其 Laplace 变换 R 满足 \(sR'(s)=-(1-e^{-s})R(s)\)，而 \(sR(s)\to1\) 当 \(s\to\infty\)，再用 \(\int_0^s(1-e^{-v})\,dv/v=\log s+\gamma+o(1)\)。对 \(r=1\)，负号测度与 K 的积分分部后恰为
\[
             W\int_0^\infty\rho(t) K'(x-Wt)\,dt .
\]
在 \(t<.45u\) 导数为 1，故等于 \(e^\gamma W+O_A(W e^{-Au})\)。尖角同解（用几乎处处导数）。\(r=p\) 时，换为 \(F_p'\)，它非负、积分 \(\log p\)，只在 \(t\ge.45u\) 有效，故误差 \(O_A(e^{-Au}\log p)\)，不是每 p 各付 W。其余 r 直接在 (8) 上用 \(F_r\) 的支撑，只有 \(t\ge.45u\)，无零点原子，价 \(\ll_A A(r)e^{-Au}\)。配 (4) 即为 (7)。

## 5. 混合真素项：近层先取内因子，远层补足筛阶

证明未归一混合式逐 r 的内和为
\[
 \int_I \frac{\Pi_1(r)}{\varphi(r)}T_{r,\varphi}(y)\,dy                \tag{9}
\]
加上总误差；此处 \(s=1\) 是真素自动满足的，且
\[
 \Pi_1(r)=\prod_{2<p\le Y}(1-g_p),\quad
 g_p=\begin{cases}1/(p-1)&p\nmid r,\\1/p&p\mid r.\end{cases}
\]
确实若 \(n=rdk\)，\(P^-(d)>Y\)，则在 \(n+h\) 真素、\(rd\mid n\) 的单位类模型上，\(p\mid k\) 使进程模从 rd 升为 rdp。p 已在 r 内时提升了一次幂，密度比为 \(1/p\)。故
\[
 \Pi_1(1)\sim\mathfrak S e^{-\gamma}/W,\qquad
 \Pi_1(r)/\Pi_1(1)=\prod_{p\mid r}\big(1+1/[p(p-2)]\big)=O(1).
\]
因 \(1/\varphi(r)\le G_*(r)/r\)，(7) 已足以处理 (9)。

**截记录。** 先固定大整数 \(R\ge 32\)，再固定 \(0<\delta<.0005\)，要求 \(u\ge100(R+1)/\delta\) 及前述各绝对下限。若 \(Y^R<r\le X^\kappa\)，则 r 含至少两素。由紧支撑
\[
 \sqrt X/(2rY)\le d\le2\sqrt X Y,\qquad k\gg\sqrt X/(rY).
\]
在每个 d 上以 (6) 的两根上筛筛 k 至 Y、筛 \(rdk+h\) 至 \(X^{.001}\)，每项计数 \(\ll XG_*(r)/(rd WL)\)，因为 \(G_*(d)=1+O(u/Y)\)。对 d 调和求和至多 \(O(2+\log_Y r)\)，故乘 \(P_*\) 的 \(\le 2L\) 与 \(A(r)\)，真项与 (9) 中的对应段各自总绝对价
\[
 \ll \frac XW\sum_{r>Y^R}\frac{G_*(r)A(r)}r(2+\log_Y r)
       \ll X e^{-R},                                                  \tag{10}
\]
最后由 (4) 取 \(b_*=2\)。这里及下文讨论 \(r>1\) 的段在尖角单格完全不用取。

**小素分块。** 余下 \(r\le Y^R\)。用 \(v=\log_Y(\sqrt X/d)\) 分层，因支撑 \(v\ge-2\)。在 \(-2\le v<100R\)（近层）令 \(l=R\)；远层 \(j=\lfloor v\rfloor\ge100R\) 令 \(l=\lfloor j/8\rfloor\)。对 \(k\) 不含奇素 \(p\le Y\) 的要求，按块
\[
     Y^{1/2^{i+1}}<p\le Y^{1/2^i},\quad k_i=2(l+i),\quad i\ge0
\]
用 \(U_i\) 为块内避坏的容斥至 \(k_i\) 阶，\(D_i\) 为第 \(k_i\) 阶无符号项。\(U_0^{\rm all}=\prod_iU_i,\ \mathcal D=\sum_iD_i\prod_{j\ne i} U_j\)，仅取非空块。逐项
\[
 0\le U_0^{\rm all}-1_{\rm pass}\le\mathcal D,\quad
  g=\text{追加的无平方模数}\le Y^{4l+4}.
\]
在独立率 \(g_p\) 下，\(U_0^{\rm all}\) 均值与 \(\Pi_1\) 差、\(\mathcal D\) 均值均
\(\ll \Pi_1(r)\eta_l,\quad\eta_l=C\exp(-c l\log(l+1))\)。
这是因块内 \(\sum g_p=O(1)\)、避坏率下界为正常数及 \(D_i\) 均值至多 \(C_0^{k_i}/k_i!\)，各块相乘；对 §6 的两根率 \(g_p\le2/p\) 同样成立。两式展开后每个 g 的系数绝对值 \(O(L)\)，因素数分块唯一。此处 2 不再筛，真素条件已迫 n 奇。

**真正的进程输入。** 展开上述两项的 \(q=rdg\) 皆为奇数，固定真素余类 h。远层
\[
 q\le\sqrt X Y^{R+4-j/2}\le\sqrt X/L^{B}
\]
对任意固定 B 且 X 大，直接用普通 BV。近层暂要求 d 在
\([X^\delta,X^{.001}]\) 中有一枚素因子 f；不按 f 的个数收费。于是
\(q\le\sqrt X Y^{5R+6}\)，对任意公共端点 \(x=y+h\asymp X\)，均符合
[Maynard I, Corollary 1.2，v2 p.3](https://arxiv.org/pdf/2006.06572v2#page=3)：
取 \(\delta'=\delta/8,\ \eta=\delta/4\)，满足 \(0<\delta'<1/42,\ 0<\eta<(1-42\delta')/4\)，且
\[
       q\le x^{1/2+\delta'},\qquad
 x^{2\delta'+\eta}< f<
 \min(x^{1/10-7\delta'/5-\eta},x^{1/2-19\delta'-\eta}).
\]
此处 \(Y<X^\delta\)。得到各公共端点上
\(\sum_q|\pi(x;q,h)-\pi(x)/\varphi(q)|\ll_{B,\delta}XL^{-B}\)。
合并到 q 后所有系数、分解数及相对于 \(\log y\) 的一阶变差，至多 \(L^{O(1)}\tau(q)^{O(1)}\)：对 r 用 \(F_r,|F_r|\ll L\tau(r)\)，导数几乎处处 \(\ll \tau(r)\)，因子分解 \(q=rdg\) 只有三列。Cauchy 配平凡的 \(O(X/\varphi(q))\) 与定次除数矩仍给任意对数节省。故可分部求和，**在每个共同 y 先合计模数，不取逐模最大**。PNT 把 \(d\pi(y+h)\log(y+h)\) 换成 dy；模型中 \(1/\varphi(rdg)\) 恰为
\((\varphi(r)\varphi(d))^{-1}\prod_{p\mid g}g_p\)。上述论证同样适用于用绝对系数乘 \(\mathcal D\) 的误差账，不把有号测试当作正项。

**缺带与相对误差。** 近层 d 若没有 f，先对 d 本身作 (6) 的单根上筛，筛掉 \(p\le Y\) 与 \(X^\delta\le p\le X^{.001}\)。这些 d 均 \(\gg X^{.48}\)，截度 \(2(24+i)\) 相对于 \(X^{.001}\) 分块，Mertens 给每 dyad 的调和价 \(O(\delta/W)\)，绝对常数，故整近层 \(O(\delta(R+1))\)；此处固定 \(\delta\) 后让 X 趋大。对 k 再用 (10) 所用的两根上筛；r=1 近层上用 \(|F_1|\ll (R+1)W\)，其余用 (4)。失去的真项与相应 (9) 段总价 \(O(X\delta(R+1)^2)\)。未失去的近层对所有 d 的调和价 \(O(R+1)\)，故容斥模型相对误差总付 \(O(X(R+1)^2\eta_R)\)。远层每 j 的 d 调和价 \(O(1)\)，包括 d=1，\(F_1\ll(j+1)W\)。容斥模型相对误差总付
\[
 O\left(X\sum_{j\ge100R}(j+1)\eta_{\lfloor j/8\rfloor}\right)
      \ll X e^{-R}.
\]
故 (9) 的归一总误差在 §3 剔除后至多
\(O(e^{-R}+\delta(R+1)^2)+o_{R,\delta}(1)\)。增长 u 时依次令 \(\delta\downarrow0,R\to\infty\)；固定而充分大的 u 取
\(R=\lceil2\log u\rceil,\ \delta=100(R+1)/u\)，先令 X 趋大，即得 (1)、(2) 的混合结论。

## 6. 双除数项：先付频率，后作乘积

两轴记录 \(r,s\le X^\kappa\) 只取奇平方自由 Y 光滑，且 \((r,s)=1\)。写 \(n=rdk,\ m=sfk'\)，d、f 为 Y 粗，含有 (5) 的符号 \(\mu(d)\mu(f)\)。真支持上 \((d,f)=1\)。在奇类与上述整除下，对 \(kk'\) 用 §5 的同一分块避小素，取 \(l=\lfloor\kappa u/10\rfloor\)，追加模 \(g=g_1g_2\le Y^{4l+4}\le X^\kappa\)，按两端分配根。若 \(p\mid r\) 则只许追加到左端（升一次），\(p\mid s\) 反之。CRT 坏率及精确避坏因子为
\[
    g_p=(2-1_{p\mid rs})/p,\qquad
    \Pi_2(r,s)=\prod_{2<p\le Y}(1-g_p)
          \ll G_*(rs)/W^2,\qquad
    \Pi_2(1,1)\sim 2\mathfrak S e^{-2\gamma}/W^2 .                     \tag{11}
\]
双根的 \(1/p^2\) 项没有略去：\(1-2/p=(1-1/p)^2(1-1/(p-1)^2)\)。

以 \(U_0^{\rm all}\) 代真条件作有号和，误差用 \(\mathcal D\) 乘 \(A(r)A'(s)\) 的正上包，d、f 保持在 \(2\sqrt X Y\) 内而不要求 \(|F|\) 光滑。取任意按 r,s 变的测试符号以验全表。两项均固定 \(r,s,g_1,g_2\)，置 \(D=rdg_1,\ F=sfg_2\)，列长 \(\le X^{.50003+o(1)}\)。每列独立有界系数，主式另含实振幅
\[
       F_r(\log(\sqrt n/d))\,F'_s(\log(\sqrt{n+h}/f)),
\]
这里撇指第二套核，不是导数。按 [R89r §2 (2)](../../round89/repository/central-rows.md#2-共同的算术误差输入) 的 Poisson 与 [Bettin–Chandee (1.2)](https://arxiv.org/pdf/1502.00769v1#page=2) 输入，每双 dyad 非零频合计 \(O(X^{.993+o(1)})\)。具体说，令 \(\tau=10^{-6}\)，将 n 区间端点在 \(n/X\) 尺度以宽 \(X^{-2\tau}\) 磨光；尖角单格若有折点亦在对数变量上以此宽磨光，点态误差 \(O(X^{-2\tau})\)。振幅对 \(n/X,D,F\) 的对数混合导数总阶 \(j\le30\) 为 \(O_j(X^{2\tau j+o(1)})\)，因每个 r 上最多 \(\tau_{\rm div}(r)=X^{o(1)}\) 项。所有展开在每个真实 n 上的绝对重数不超过定次除数幂乘对数幂，因此磨光误差总计 \(o(X)\)。积分中的对应误差也同阶：按 \(1/(DF)\) 求和，所有分解计数同样受定次除数幂控制。固定元组数至多 \(X^{3\kappa+o(1)}\)，故全表非零频总价 \(o(X)\)。特别没有把 μ(d) 或 μ(f) 替成均值，也不在 d、f 两轴之间任意选择联合系数。

零频为 \(dy/(2DF)\)。\(\mathcal D\) 的上包及主式的模型截断误差，由 (11)、§5 块误差、\(\sum_r G_*(r)A(r)/r\ll L\) 与 \(\sum_{d\le2\sqrt X Y, P^-(d)>Y}1/d\ll u\) 给归一总价
\(O(u^4\eta_l)=O_A(e^{-Au})\) 对任意固定 A。零频中去掉 \((d,f)=1\) 只需 \(O(L^C/Y)\)，由 \(\sum_{p>Y}1/p^2\) 及两列调和和。于是未归一主项恰为
\[
     \frac{\Pi_2(r,s)}{2rs}\int_I
            T_{r,\mathrm{id}}(y)\,T'_{s,\mathrm{id}}(y+h)\,dy .
\]
按 (7) 与三角不等式，除 (1,1) 的 \(\mathfrak S X\) 外所有误差的绝对和 \(\ll_A X e^{-Au}+o(X)\)，保留 \((r,s)=1\) 不增价。完成 (1)、(2)。两个混合方向取整端点只差 \(O(1)\) 个整数，单项至多 \(X^{o(1)}\)。

若 \(2\le Y<Y_0=\exp(L^{1/10})\)，平滑核可取 \(W=L^{1/10}\)，忘去 \((Y,Y_0]\) 的记录为 \(\ell^1\) 收缩。双空单格要用原尖角，则用 [R88r §1 全表](../../round88/repository/signed-tables.md) 在 \(Y_0\) 先作同样合并；单 V 混合项用 [R88r](../../round88/repository/signed-tables.md) 原权或 [R88r-B](../../round88/repository/smoothed-tables.md) 窄版。仅双 V 一尖一光要额外说明：沿 R88r §§2–3 独立在光轴积分对称平移 \(v\)，\(|v|\le L^{1/10}\)。模型的 Möbius 调和和中只把 \(z=\sqrt y/a\) 换成 \(\sqrt y e^v/a\)，\(a\le X^{.2}\) 时仍 \(z\ge X^{.29}\)，原点值及尾费不变；单列上限伸长至 \(2\sqrt X Y_0\)，非零频仍有原幂余。所用的是全表绝对误差收缩，而非逐格未量化的小 o。
