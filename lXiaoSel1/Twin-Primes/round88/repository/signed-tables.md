# R88r · 中点短和的双空档：真合数签名可留两端全部小素身份

**范围与原件。** 每个 \(h=\pm2\) 分开，\(\mathcal I=(X,2X],\,m=n+h,\ L=\log X,\ \ell=\log L,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak SX/L^2,\ B_X=H^{-1}\sum_{\mathcal I}1_P(n)1_P(n+2)\)。
用整数奇偶工具笔记 `user-parity-toolkit.zip`《整数破奇偶工具包.md》L7–13，内件 SHA256 13fdeb8520f49b844b9e768a3ceb0027696f38c1633400e315adbcba462e5631，见[源核 §2](../../round86/repository/shared-source.md)。下述双记录、Mellin 合并及有号转移是本稿推论，不是该文件的命题。只调常规 PNT、BV、Brun–Titchmarsh、BFI III 和 Bettin–Chandee。无 Lean。**不是**双素正下界。

## 1. 逐记录的结论

令 \(f_d(x)=(\log(\sqrt x/d))_+,\ U(x)=\sum_{d\mid x}\mu(d)f_d(x)\)，对整数 \(x>1\) 记
\[
 V(x)=\mu^2(x)U(x),\qquad E(x)=1_{\mu(x)=1}U(x),\qquad P_*(x)=1_P(x)\log x .
\]
原式是 \(\Lambda(x)=\sum_{d\mid x}(\mu(d)-\mu(x/d))f_d(x)\)。在平方自由 x 上 \(\mu(x/d)=\mu(x)\mu(d)\)，故**点态**
\[
 V=E+\tfrac12 P_* .                                                   \tag{1}
\]
非平方自由处三项皆零。E 只取平方自由、偶数枚真素因子的合数；两端相差 2 时偶 n 有一端是 4 的倍数，故以下逐对自动只计奇 n。E 不是正权：\(U(pq)=\log p\) 当 \(p<q\)，四素平衡积的 U 可为负。

取 \(Y=\exp(L^\theta)\)，以下两种记录 \(\pi(x)\) 均适用：

* **全表**：\(0<\theta<1/(3+4/\pi_{\rm circ})=0.23401449\ldots\)，\(\pi(x)\) 是全部 \(3\le p\le Y,\ p\mid x\) 的真素身份集；\(\pi_{\rm circ}=3.14159\ldots\)。无需先排除任何小奇素。支持上素数重数亦已确定。
* **前表**：\(0<\theta<1/2\)，只保最小的 \(k\ge1\) 枚，不足全记，\(k=o(\ell)\) 可随 X 增长。可按任一预先给定的全序选取（“最小”依此顺序）。空档在两种记录下都等于没有 \(\le Y\) 的素因子。

设 \(\mathcal M(F,G)_{A,B}=(\mathfrak SX)^{-1}\sum_{n\in\mathcal I}F(n)G(m)1_{\pi(n)=A,\ \pi(m)=B}\)，\(\mathbf0\) 表示双空档上的**单位点质量**。以下误差按全矩阵 \(\ell^1\)（绝对值之和，不除 2）计：
\[
\begin{array}{ll}
\mathcal M(V,V)=\mathbf0+o(1),&
\mathcal M(V,P_*)=\mathcal M(P_*,V)+o(1)=\mathbf0+o(1),\\[2pt]
\mathcal M(E,P_*)=(1-B_X/2)\mathbf0+o(1),&
\boxed{\mathcal M(E,E)=\tfrac14 B_X\,\mathbf0+o(1).}                    \tag{2}
\end{array}
\]
反向混合式同样成立。因而允许在完整记录上事后选任意模长不超过 1 的联合测试；不允许再用剩余大素身份选项。最后一行由首行和 (1) 展开，\(\mathcal M(P_*,P_*)=B_X\mathbf0+o(1)\) 用通常二线性上筛 \(B_X=O(1)\) 与端点替换。特别只在**两端合数、两端无小素**上证明 \(\limsup\mathcal M(E,E)_{\varnothing,\varnothing}>0\) 与 \(\limsup B_X>0\) 同价；本稿不知如何证明前者。非空格消掉的是逐格求和以后的**有号量**，不是逐项绝对值。不能将此式当作 [R87r-B](../../round87/repository/rough-wall.md) 的附加收益。

## 2. 共用截断与两个模型

先只在奇 n 做。设 \(J=\lceil10^5\ell\rceil,\ C=L^{1000}\)。将 V 中平方自由指示换成
\(\sum_{j\le C,\ j^2\mid n}\mu(j)\)，只需奇平方自由 j；全表只计 \(|A|\le J\)。前表原已满足。两步总误差 \(o(X)\)（下文未归一）且跨全表：坏集大小至多 \(O(X/C+XL\,2^{-J})\)，分别由倒平方和及 \(2^{\omega(n)}\le\tau(n)\)；每项截前截后绝对值均可用 \(O(L^2\tau(n)^2\tau(m)^2)\)，Cauchy 后用 \(\sum_{n\le 3X}\tau(n)^8\ll XL^{255}\)。任一表的单记录写成
\[
 r=\prod_{p\in A}p\mid n,\qquad (n,\prod_{p\in S}p)=1,                 \tag{3}
\]
其中 S 是截至该记录末位的全部未选奇素，不足 k 或全表则截至 Y。因而真实支持分割不重叠。记录数 \(\le\exp(O(J\log Y))\)。

先描述**主项**，分布误差在 §§3–4。混合式以同一真素测度 \(d\vartheta(y+h)=\sum_{p}(\log p)\delta_{p-h}(dy)\) 乘素进程密度：对奇 \(q\mid n\)，比较值 \(1/\phi(q)\)，因为 h 与 q 互素。双 V 式用 \(dy\) 乘奇 n、两端整除及避根的 CRT 密度。下述各自在 \(X\le y\le2X\) 一致。**仅在模型内**将 (3) 的 \(r\mid n\) 展开为
\(\prod_{p\mid r}(1-1_{p\nmid n})\)，至多 \(2^J\) 个只要求避素的项。于是给任意禁止集 S,T（各为 \([3,Y]\) 中的奇素子集），及小平方 \(j^2\mid n,\ i^2\mid m\)；矛盾的约束直接为零。两种模型的 Dirichlet 级数将每个 \(\mu(d),\mu(e)\) 乘 \(d^{-s},e^{-t}\) 并置入上述密度，暂不含 \(f_d(y),f_e(y+h)\)。

* 混合式：2 处为 1。奇素 \(p\nmid j\) 处，若 \(p\in S\) 得 \(1-1/(p-1)\)，否则 \(1-p^{-s}/(p-1)\)。\(p\mid j\) 时得 \((1-p^{-s})/\phi(p^2)\)。
* 双 V：2 处为 \(1/2\)。奇素 \(p\nmid ij\) 处为 \(1-B_p(s)/p-C_p(t)/p\)，其中 \(B_p(s)=1\) 若 \(p\in S\)，否则 \(p^{-s}\)；\(C_p(t)\) 同理换成 T。这里靠 \(p\nmid h\) 的两根不同。\(p\mid j\) 处为 \((1-p^{-s})/p^2\)，\(p\mid i\) 对称；\((i,j)>1\) 直接为零。

分别提取 \(\zeta(1+s)^{-1}\) 或其与 \(\zeta(1+t)^{-1}\) 的乘积。余因子 \(F\) 的 Dirichlet 系数绝对值按 \((ab)^{1/\log Y}\) 加权总和 \(\ll L^{O(1)}\)：\(p>Y\) 在消去线性项后为 \(1+O(p^{-2+2/\log Y})\)，小素至多 \(1+O(1/p)\)。这也适用于非单位常数项。每个模型重插 f 后为
\[
 \mathfrak S\,1_{j=1}\quad\text{或}\quad
 \mathfrak S\,1_{ij=1}\quad +\ O(e^{-c\sqrt L})                     \tag{4}
\]
（两者均有误差）。确实，余系数有一轴 \(>X^{.2}\) 的尾至多 \(L^{O(1)}e^{-.2L/\log Y}\)；其余每轴用
\(\sum_{d\le z}\mu(d)\log(z/d)/d=1+O(e^{-c\sqrt L})\)，\(z\asymp\sqrt X/a\ge X^{.29}\)，由经典零点自由区的 Möbius PNT 与分部求和。故只看 F 在原点：放小平方则为零；否则 2 处为 2，其余皆 \(1-1/(p-1)^2\)。特别与 S,T **完全无关**。利用 \(J\log Y=o(\sqrt L)\)，所有模型误差可在表、平方与容斥上直接求和。非空 A 或 B 的常数精确抵消，空档保留一份 \(\mathfrak S\)。最后普通 PNT 或积分给 \(\mathfrak SX+o(X)\)。

## 3. 双 V：按格付，非零频有固定幂余

取 \(\theta<\eta<1/2\)。此节先固定 j,i 及一对只要求避素的 S,T，即对真和也先扩张 (3) 的强制项。只有 \((d,\prod_{p\in S}p)=(e,\prod_{p\in T}p)=1\) 才有贡献。各禁止集作普通容斥，截至 \(\lfloor L^\eta\rfloor\) 阶（含 1）。每边额外模 \(a,b\le Y^{L^\eta}=X^{o(1)}\)。真和上的遗漏按总异常素数 \(>\lfloor L^\eta\rfloor\)，如 §2 以 \(2^{\omega(n)}\) 及 \(\tau^8\) 付 \(O(X e^{-cL^\eta})\)。模型内先固定
\(D=[d,j^2], F=[e,i^2]\)；只取 \((D,F)=1\)，每个额外禁止整除的条件概率至多 \(1/p\)，同一素两根不可能同时发生。故绝对容斥尾由 \(O(e^{-cL^\eta})\) 控制（以 \(2^{\text{额外阶}}\) 加权后积 \(\le\prod_{p\le Y}(1+4/p)\)），
\(\sum_{d,e\le\sqrt{3X}}(DF)^{-1}\ll L^2\)。这两种误差均胜过 \(\exp(O(J\log Y))\)。

截后模 \(d'=Da,\ e'=Fb\) 为奇，且各自的额外因子互素于 D、F；仍只取 \((d',e')=1\)。此时零频恰为奇 n 的 \(1/(2d'e')\)，对应上面的精确截断 CRT。对所有截后项可将 n 的两端用相对宽 \(\epsilon_X=e^{-2L^\eta}\) 磨光，\(x_+\) 用支持于 \([-\epsilon_X,\epsilon_X]\) 的单位平滑核卷积；两者在真和及零频的总损 \(O(X e^{-cL^\eta})\)。真和用边区 Cauchy 与容斥系数绝对和 \(\le\tau(n)\tau(m)\)，零频绝对权总和用前述含 \(2^{\text{额外阶}}\) 的乘积；磨光只需 \(d,e\le\sqrt{3X}\)，任意固定阶导数成本 \(X^{o(1)}\)。

固定 \(a,b\) 及 \((d,j),(e,i)\) 后，\(d',e'\) 各是原 d,e 的固定倍数，权是两列独立有界系数及光滑振幅。沿 [R86r §2](../../round86/repository/double-wall.md)，奇余商 \(n/d'\equiv e'-h\overline{d'}\pmod{2e'}\)，逆元按模 \(e'\) 取。Poisson 相位
\((-1)^k e(-k(h/2)\overline{d'}/e')\)。分正负及 \(d'\asymp M,e'\asymp N,|k|\asymp A\)，全部对数混合导数（各变量至多一次）由分部积分至任意固定 B 得
\(X^{o(1)}Z(1+AZ)^{-B}, Z=X/(2MN)\)。
\(AZ>X^{.001}\) 直接快速衰减；否则 \(MN\le X^{1+o(1)}, M+N\le X^{.5+o(1)}, A\le X^{.001+o(1)}, MN\ge X^{.999+o(1)}\)。按三维 Abel 及 [Bettin–Chandee Thm 1 (1.2)](https://arxiv.org/pdf/1502.00769v1#page=2)，\(\vartheta=\pm1\)，含范数后任意前缀的总价
\[
 \ll X^{o(1)+O(\varepsilon)} Z
 \big((AMN)^{.85}(M+N)^{.25}
      +(AMN)^{.875}(AM+AN)^{.125}\big)
 \ll X^{.98}
\]
取固定 \(\varepsilon\) 充分小。前面固定的所有额外选择（包括 \(a,b\)）总共 \(X^{o(1)}\)，不影响幂余。故能逐格求绝对和，首式已证。

## 4. 混合式：只在合模之后付全记录 TV

保留 (3) 的 \(r\mid n\)，不可按每一格另付一次 BFI。若 \((j,\prod_{p\in S}p)>1\) 则整格为零；可先限制 \(d\) 也避 S。对 S 的容斥只截至 J 阶，记所选素积 a。真截尾跨全表至多
\[
 \ll L^2\sum_{\omega(n)>J}\tau(n)^4=o(X)
\]
（d、j、强制 r、容斥 a 各至多 \(\tau\)，Cauchy 如 §2）。模型以 \(1/\phi([d,r,j^2])\) 为基础，每个额外 p 的条件概率是 \(1/(p-1)\)，尾至多 \(2^{-J}\prod_{2<p\le Y}(1+2/(p-1))\)。总基重按平方自由 d,r,j 去掉上限内的关联至多
\(\prod_{2<p\le 2X}(1+3/(p-1)+4/(p(p-1)))\ll L^3\)。
因此将截后模型补成 §2 的全模型合法。

**共同的素分布误差。** 令 \(t\asymp X\) 遍历共同端点，定义
\[
 \Delta_q(t)=\pi(t+h;q,h)-\pi(t+h)/\phi(q),\quad
 T_0=8J\log Y,\quad Q=\sqrt X e^{T_0},\quad Q_0=\sqrt X L^{-C_0}.
\]
这里 \(\pi(\cdot)\) 在 \(\Delta\) 内表示素数计数函数。截后模 \(q=[d,r,j^2]a\le Q\)，a 与中括号互素，d,r,j 均平方自由，q 奇且 \(\prod_{p^2\mid q}p=j\) **唯一**。在固定 q 与 A 时，a 是 q 中全部 S 素之积，d 在 \(rj\) 外已确定，在其内至多 \(2^{\omega(rj)}\) 种。即使不分表型，每模至多 \(4^{\omega(q)}\) 个表示：每素可自由决定是否在 r、是否在 d。

下文只需对每个共同 t 的
\[
 \sum_{q\le Q_0}|\Delta_q(t)|\ll X L^{-100},\quad
 \sum_{Q_0<q\le Q}|\Delta_q(t)|\ll X T_0^3/L^3,\quad
 |\Delta_q(t)|\ll X/(L\phi(q)),                                        \tag{5}
\]
所有和均只取奇模。分别是 BV（\(C_0\) 充分大）、[BFI III，Fiorilli Thm 1.2](https://arxiv.org/pdf/1108.0439v1#page=2)（\(Q<(t+h)^{3/4}\)，\(\sum_{Q_0<q\le Q}1/\phi(q)\ll T_0\)；见 [LD1 §2](../../round86/long-divisors/ledger.md)）、Brun–Titchmarsh。低 q 按 Cauchy 及 \(\sum_{q\le Q}16^{\omega(q)}/\phi(q)\ll L^{16}\) 即足，因 \(\log(t+h)f_d(t)\) 按共用端点 Abel 只付 \(O(L^2)\)：边界值同界，几乎处处导数 \(O(L^2/X)\)，拐点连续。

**前表，\(\theta<1/2\)。** 高 q 层 \(\omega(q)>J\) 用 (5) 第三式与 \(4^{\omega(q)}\le 2^{-J}8^{\omega(q)}\) 付清。其余每模表示数至多
\[
 2^{\omega(j)}\sum_{i\le k}2^i{J\choose i}=L^{o(1)}
\]
因 \(j\le L^{1000}\) 故 \(\omega(j)=O(\ell/\log\ell)\)，且 \(k=o(\ell)\)。又 \(d\ge q/(rj^2 a)\)，所以 Abel 只付 \(O(L T_0)\)。总误差 \(\ll X L^{4\theta-2+o(1)}=o(X)\)。

**全表。** 记 \(q_0=\prod_{p>Y}p^{v_p(q)}\)。对存在表示的高 q，有 \(\log(q/q_0)\le 2J\log Y+2\log C\le T_0/2\)，因为所有 \(\le Y\) 的 q 素都归于 r 或 a，且 \(j\mid r\)（j 的素数都不超过 Y）。对固定 q、r，d 恰遍历 \(q_0 b,\ b\mid r\)，独立于 b 的外因子忽略符号后模至多 1。d 大于 \(\sqrt{2X}\) 时原权自然为零。因此可完整合并
\[
 \sum_{b\mid r}\mu(b) f_{q_0 b}(y)
 =\frac1{2\pi}\int_{-L^{40}}^{L^{40}}
   \frac{(\sqrt y/q_0)^s}{s^2}\prod_{p\mid r}(1-p^{-s})\,dt
     +O(2^{\omega(r)}L^{-40}),\qquad s=T_0^{-1}+it.                   \tag{6}
\]
这是 Mellin 反演 \(x\mapsto(\log x)_+\)，拐点也成立；\((\sqrt y/q_0)^{1/T_0}\ll1\)。**先**在原真素和与其模型中各换权，截尾由 BT 与 \(\sum_{q\le Q} 3^{\omega(q)}/\phi(q)\ll L^3\) 直接付，不去微分截尾。对积分内在共同端 y 作 Abel，函数 \(\log(y+h)(\sqrt y/q_0)^s\) 的值及 X 倍导数至多 \(O(L(1+|s|))\)。在每个这样的端点，跨 r 求模长的总乘数不超过
\[
 D_q(s)=\prod_{2<p\le Y,\ p\mid q}(1+|1-p^{-s}|).
\]
因此不用各自取最坏 t 或为每个 r 重付 (5)。

**平方均价。** 写 \(V_0=\log Y,\ \kappa=2+8/\pi\)。有一致界
\[
 \sum_{Q_0<q\le Q}\frac{D_q(s)^2}{\phi(q)}
 \ll T_0\,\ell^{O(1)}
 (1+\min(1,|t|)V_0)^\kappa .                                          \tag{7}
\]
证：用 \(q/\phi(q)\ll\ell\)，把 \(D_q^2\) 展为除数和，系数为非负乘积，素值
\(F_p=2|1-p^{-s}|+|1-p^{-s}|^2\)。各除数对应内和 \(\sum_{Q_0/a<l\le Q/a}1/l\ll T_0\)，余 Euler 乘积 \(\le\exp(\sum F_p/p)\)。把 \(s\) 先换成 \(it\)，总代价 \(O(T_0^{-1}\sum_{p\le Y}\log p/p)=O(1)\)（在指数中）。忽略 \(p\le\exp(\ell^3)\) 损 \(O(\log\ell)\)。余和以经典 PNT 及分部求和换成
\[
 \int_{\ell^3}^{V_0}F(tu)\,\frac{du}u+O(1),\qquad
 F(v)=4|\sin(v/2)|+4\sin^2(v/2).
\]
F 为 Lipschitz，\(|t|\le L^{40}\)，故误差中 \(L^{O(1)}\exp(-c\ell^{3/2})=o(1)\)。在 \(|t|u\le1\) 上积分有界，在其余区间减去 F 的周期均值 \(\kappa\) 后由有界原函数仍为 \(O(1)\)，得到 (7)。

由 (5)、(7) 加权 Cauchy，再积 (6)，所以高模对**全表绝对误差之和**至多
\[
 \ll \frac{X T_0^2}{L}\ell^{O(1)}
 \int_{|t|\le L^{40}}
 \frac{(1+|s|)(1+\min(1,|t|)V_0)^{\kappa/2}}{|s|^2}\,dt
 \ll X L^{(3+4/\pi)\theta-1+o(1)}.                                    \tag{8}
\]
末积分分 \([0,1/V_0]\)、\([1/V_0,1]\)、\([1,L^{40}]\)，因 \(\kappa/2>1\) 总计 \(O(T_0+V_0^{\kappa/2}\ell)\)。这解释了为什么不提前对 b 取绝对值。反向混合只需将 \(\mathcal I\) 移 h 并换号，所有估计同样适用。至此 (2) 成立。
