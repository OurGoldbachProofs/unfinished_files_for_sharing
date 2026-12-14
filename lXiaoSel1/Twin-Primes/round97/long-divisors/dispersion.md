# LD61 · 真小素幂记录与过半的有号行：只在退化输出上释放一个商

**结论与依赖。** [R97s](../lead/hyperbola.md) 的完整 s、[R97t (1)](../lead/beyond.md) 的长侧与任意固定阶权，现在 (1) 最后一个因子可**两侧同时平方**。此前 [R97u](../lead/nested-transfer.md) 只有正部和离边界的负部，空记录长侧加权由 [LD60](turn.md) 单独给出。此处不需要用空记录来推非空记录；新增输入是 [Drappeau v4, pp.23–24, Thm 5.1 和 Lemma 5.2](https://arxiv.org/pdf/1504.05549v4#page=23) 对一个无权模变量的分散界。仅在 [LD57](nested.md) 明列的非素输出上用分散，不把自由整数替代原另一端真素数。下列为纸面推导，外部定理是输入，不含对它们的重证。

## 1. 尺度、量词及目标

固定 \(h=\pm2\) 之一，\(P=1_{\mathbb P}\)，\(X<n\le2X\) 取奇 n，\(L=\log X,\ Y=X^c\)。令
\[
\begin{split}
&P^+(s)\le Y,\quad s\ {\rm odd},\quad b=\log_X s\le1/24,\qquad
 P^-(t)>Y,\quad y=\log_X t\le(1-b)/2+\lambda c,\\
&d=(1-b)/2-y+\tfrac12\max(\{0\}\cup\{\log_Xp:p\le X^{.002},\ p\mid t,\ p\ {\rm prime}\}),\\
&V_s=\prod_{2<p\le Y}\left(1-\frac{\phi(s)}{\phi(sp)}\right),\quad\pi(s)=V_s/\phi(s),\\
&a_{s,t}=\frac LX\sum_{\substack{n\sim X,\ n\ {\rm odd}\\st\mid n}}
      I(n/(st))P(n+h),\qquad I(k)=1_{P^-(k)>Y}.
\end{split}
\]
s,t 均含 1，可有重数，s 是 **n 中所有小素幂的完整记录**。取绝对常数 a 充分小，\(c>0,\ \lambda\ge0,\ c(1+\lambda)\le a/32\)，两参数先固定，X 先趋无穷。对任意固定 \(R\ge1,\ A,B>0\)，\(0\le g_s\le L^B\tau(s)^B\) 或 \(0\le g_s\le2.1^{\Omega(s)}\)，有
\[
\boxed{\displaystyle
 \sum_s g_s\sum_t R^{\Omega(t)}e^{d_+/c}\left|a_{s,t}-\frac{\pi(s)}{\phi(t)}\right|
 \ll_R c(1+\lambda)^{R+1}\sum_s g_s\pi(s)(b+c(1+\lambda))^2
       +O_{A,B,c,R}(L^{-A}).}                                      \tag{1}
\]
故可先见真实表后任择 s、任择每行符号。第一项代价相对所选的 s 模型总价，**不**相对任意稀 t 事件，也不在模型质量比余项还小时推出逐 s 渐近。只数已见 t 的阶，未数整个 n 的阶，非孪生素数下界。

## 2. 轴交换：短乘子任择，近根号模无权求和

写 \(G=F_\Delta-P\)，其中 \(F_\Delta\) 为 LD57 (1)，\(\Delta\) 取其允许的固定小正数。则 G 是 4、5、6 个**真正**互异大素的有限个多面体上常值权（以各素的实指数为坐标），各素大于 \(X^{.165}\)，系数 6、36、150。记 \(C_G=(L/X)\sum_{m\sim X}G(m)\ll\Delta^2+o_X(1)\)。有绝对常数 \(\kappa>0\)，对任意固定 A,B，
\[
 \boxed{\displaystyle
 \sum_{\substack{r\le X^\kappa\\2\nmid r}}\tau(r)^B
 \sup_{\mathcal I\subset[X^{.48},X^{.5+\kappa}]}
 \left|\sum_{\substack{q\in\mathcal I\\2\nmid q}}
   \sum_{m\sim X}G(m)\left(1_{m\equiv h\pmod{rq}}-\frac1{\phi(rq)}\right)\right|
 \ll_{A,B,\Delta} X L^{-A}.}                                     \tag{2}
\]
\(\mathcal I\) 是单一区间。没有在 q 内取绝对值；没有要求 \((r,q)=1\)。

**分盒。** 每个素轴按比 \(1+L^{-D}\) 划盒，舍跨边盒。跨边包括排序、m 两端及 LD57 的有限线性条件；每条面固定其它轴后，至少一条轴在相对长 \(O(L^{-D})\) 的带内，各轴 \(\gg X^{.165}\)。按整数计、其余轴调和求和，至多 \(O(XL^{-D+6})\) 条。实际项按 m 计乘 \(O(\tau(m-h)^{B+2})\)，模型乘至多对数幂，Cauchy 配标准固定除数矩，先取 D 足大即可。内盒可分成两轴 \(m=u v\)，v 为最小真素，其余有序积为 u，系数 \(\alpha_u,\beta_v\) 除数幂有界，\(\beta\) 为素数区间。取倍长支撑 \((M,2M],(N,2N]\) 使 \(x=MN\asymp X\)，\(X^{.164}\le N\le X^{.251}\)。各内盒求任意对数节省后合并。

**公共素幂。** 唯一写 \(q=d_0 q',\ d_0\mid r^\infty,\ (q',r)=1\)。\(d_0>X^\kappa\) 全舍：按 \(X/(rq)+1\) 及 \(X/\phi(rq)\) 计，利用
\[
 \sum_{d_0\mid r^\infty,\ d_0>X^\kappa}d_0^{-1}
 \le X^{-\kappa/2}\prod_{p\mid r}(1-p^{-1/2})^{-1}
 \le X^{-\kappa/2+o(1)}
\]
（逐大素因子可用 \(p^\epsilon\) 压），及 \(\sum_r\tau(r)^B/r\ll L^{O_B(1)}\)。余下 \(r'=rd_0\le X^{2\kappa}\)，\(q'\) 取奇且 \((q',r')=1\)，区间在 \([X^{.47},X^{.5+\kappa}]\) 内。此时 \(m\perp r'\) 自动。用
\[
 1_{m\equiv h\pmod {r'}}=\frac1{\phi(r')}\sum_{\chi\bmod r'}\overline{\chi(h)}\chi(u)\chi(v).
\]
**高导子。** 在 \(q'\) 端取 \(U=X^{10\kappa}\)，用 Drappeau (5.1) 的
\[
 u_U(w;q')=1_{w\equiv1\pmod{q'}}-\frac1{\phi(q')}
 \sum_{\substack{\psi\bmod q'\\\operatorname{cond}\psi\le U}}\psi(w),
 \qquad w=uv\,\overline{hr'}\,r'\pmod{q'} .
\]
Drappeau (5.5)–(5.6) 取任意合格的小 \(\eta<.01\)，对应 \(\delta_D>0\)；固定 \(\kappa<\min(10^{-5},\delta_D/100)\)。把 \(\chi\) 吸入两轴。在 \(X^{.44}\le Q\le X^{.5+\kappa}\) 时，
\(x^\eta\le N\le Q^{2/3-\eta},\ x^{1/4}\le Q\le x^{1/2+\delta_D}\)，
\(a_1=hr',a_2=r',U\) 的绝对值均 \(\le x^{\delta_D}\)。原定理未要求 \(a_1,a_2\) 互素；其 \((q',a_1a_2)=1\) 正是所需，且 \((v,a_2)=1\)。所以每个整倍长 \((Q,2Q]\) 价 \(O(X L^C/U)\)。为得单一区间，将两端各自从上端连续减半，剩下 \(q'\le 2X^{.44}\) 用该文 Lemma 5.2 的逐模最大绝对和，\(U\le Q\le x^{1/2}/U\)，额外 \(N^{-1/2}+M^{-1/2}\ll1/U\)；贴 U 的最后半格按 \((U,2U]\) 上包，\(q'\le U\) 恒零。这里引的是无条件的 §5 定理，不用后文 GRH 结论；不把证明中 (5.8) 两个不相容的上端照字面作引理。对 \(\chi\) 求和被外面的 \(\phi(r')\) 抵，\(r,d_0\) 共至多 \(X^{2\kappa}\) 乘除数幂，仍获幂省。

**小导子。** 将 \(\psi\) 换为其原始特征，省去 \(m\perp q'\) 条件。误差仅在 \(p\mid(m,q')\)，此时 \(p>X^{.165}\)；每模至多 \(U\tau(q')\) 个 \(\psi\)，
\(\sum_{q'\le2X,\ p\mid q'}\tau(q')/\phi(q')\ll L^{O(1)}/p\)，故含所有 \(r,d_0\) 仍幂省。对 \(\chi\) 作同样替换无损。两个主特征恰减掉 (2) 中的模型。其它的原始乘积 \(\xi\) 非主，导子 \(D'=d_1d_2\le X^{12\kappa}\)，其中 \(d_1\mid r',\ d_2\mid q'\) 互素。固定分解及 \(\xi\) 时两原始分量唯一。忽略端点和其余互素限制后，此 \(\xi\) 的绝对系数总和
\[
 \ll_B \frac{L^{O_B(1)}\tau(D')^{O_B(1)}}{\phi(D')},
 \quad \text{因 }\ \sum_{j\le 2X,\ d\mid j}\tau(j)^C/\phi(j)
       \ll_C L^{O_C(1)}\tau(d)^C/\phi(d).
\]
这里也已计入 \(r'\) 的分解。对 \(D'\le L^{C_1}\) 用 v 轴 Siegel–Walfisz 任意省；对 \(D'\asymp T>L^{C_1}/2\)，把除数及 \(D'/\phi(D')\) 损压到 \(O(T^{1/2})\)，双轴 Cauchy 和乘性大筛给
\[
 \ll_B L^{O_B(1)} T^{-1/2}
    \sqrt{(M+T^2)M(N+T^2)N}\ll X L^{O_B(1)} T^{-1/2}.
\]
先选 \(C_1\) 再选 SW 省量。故 (2) 得证。

## 3. 只需估一道无符号的退化输出

取 \(\rho=\kappa/100,\ a\le\rho/100\)，再压 a 以符合 R97u 与 LD57（各自固定的余量）。仍用 R97s §2 的 \(U_m,V'_m\)：按奇素块 \((Y^{2^{-i-1}},Y^{2^{-i}}]\) 各取 \(2(m+i)\) 次偶 Bonferroni 的上包积，误差上包为把一块换成下一阶二项式、其余取上包后求和。在奇 k 与对应独立模型中
\[
 L_m:=U_m-V'_m\le I\le U_m,\quad U_m,V'_m\ge0,\quad
 {\cal E} V'_m\le B_m V_s,\quad B_m\le(C/m)^{2m}.
\]
这里 \({\cal E}\) 在 \(p\le Y\) 的奇素上用概率 \(\phi(s)/\phi(sp)\)，\({\cal E}I=V_s\)，两多项式的除数支撑 \(\le X^{(4m+6)c}\)，系数绝对值 \(\le1\)。指数权 \(2.1^{\Omega(s)}\) 先按 R97s §2 截到 \(L^{B'}\)，舍尾用该稿 (2) 和 \(2.1^{5/4}<3\)。由 R97u §§1–2，(1) 只剩 **\(b\le a,\ d<32c\) 的模型高于实际一侧**。固定 s，该边带有
\[
 \sum_{t:\,d<32c}R^{\Omega(t)}/\phi(t)\ll_R c(1+\lambda)^{R+1},       \tag{3}
\]
见 R97t (3)；\(e^{d_+/c}\le e^{32}\)。

取 \(i=\lfloor b/c\rfloor,\ N=\lfloor a/(16c)\rfloor\)，
\(\Delta_m=(i+1)c/2+\lceil\lambda\rceil c+(4m+6)c,\ F_m=F_{\Delta_m}\)
（下标 m 是筛阶）。按 i 分组，所有 \(st\) 乘 m 阶筛模均在这一分布范围。以任意后选行和非负允许权求和，有
\[
 I F_1=I F_N-\sum_{m=1}^{N-1} I (F_{m+1}-F_m)
 \ \ge\ L_N F_N-\sum_{m=1}^{N-1}U_m(F_{m+1}-F_m).                 \tag{4}
\]
模型价至少为 \(V_s/\phi(st)\) 减去
\[
 O\left(B_N+\sum_{m=1}^{N-1}\Delta_{m+1}^2 B_m+o_X(1)\right)V_s/\phi(st)
 \ll (b+c(1+\lambda))^2\,\pi(s)/\phi(t).
\]
理由是首项 \(C_{\Delta_1}(X)\mathcal E I\)，余项同 R97u (3) 反向分摊。各宽度有限，\(o_X(1)\) 吸入 \(c^2\)。分布 log 余是全体合计，按总模至多除数幂分解，固定 c 时 \(R^{\Omega(t)}\) 有界；下同。由 (3) 已够 (1)。要把 \(I F_1\) 换回 \(IP\)，只须扣 \(I G_{\Delta_1}\) 一次；不能把 \(F_1\) 直接当 P。

**先剔微部重的 t，不付这笔扣款。** 记 \(D\) 为 t 中所有 \(\le X^\rho\) 的素因子含重积，\(w=\log_XD\)。若 \(w\ge(64+2\lambda)c\)，改用 R97u §2 的 \(Z=U_1-I,\ H_m=U_1-U_m+V'_m,\ L_m^*=U_1-U_m\) 走其 (2)，上控 \(ZP\)，余价仍如 (4)。还要在 P 上算基底 \(U_1\)：若 \(w\le\rho\) 取 \(D_0=D\)，否则逐素累加到首次 \(\log_X D_0\in[\rho/2,3\rho/2]\)。均有 \(w_0=\log_XD_0\ge(64+2\lambda)c\)。取 Maynard I v2 Thm 1.1 的
\(q_1=sD_0,\ q_2=te/D_0\)，其中 e 是基底筛模，\(\log_X e\le10c\)。两槽指数 x,z 满足
\[
 x+2z\le 1+2\lambda c-w_0+20c\le1-44c,\qquad
 12x+7z<3.88,\quad20x+19z<9.97.
\]
不要求两槽互素。故基底本身按 [R97s §2](../lead/hyperbola.md) 同端分格、按总模合并有任意 log 节省，PNT 相对余可在固定 c 吸收。先基底减 Z，已得这批行需要的下侧。

## 4. 轻微部：两次上包，最后再把普通主项合回

现在只须为 \(w<(64+2\lambda)c\) 的行估计 (4) 中的 \(IG_{\Delta_1}\)。写 \(t=D l\)，则 \(P^-(l)>X^\rho\)，\(R^{\Omega(l)}\le R^{1/\rho}\)。为每个 s,D 只保留区间
\[
 \mathcal J:\quad (1-b)/2-32c-w\le\log_X l\le(1-b)/2+\lambda c-w,
\]
其余行选择均可丢掉，因为只扣非负项。\(e^{d_+/c}\) 也先用常数。对 k 用 \(U_1(k)=\sum_{e\mid k}u_e\)，对 l 用同构、终点 \(X^\rho\) 的 \(\widetilde U_1(l)=\sum_{f\mid l}\tilde u_f\)。**两者先作非负上包，后展开**。待估量至多常数倍的
\[
 \frac LX\sum_{s,D} g_s R^{\Omega(D)}
   \sum_{e,f}u_e\tilde u_f
   \sum_{\substack{q\ {\rm odd}\\fq\in\mathcal J}}
   \sum_{\substack{X<n\le2X\\sDefq\mid n}}
       G_{\Delta_1}(n+h),                                         \tag{5}
\]
D 仍只含 \((Y,X^\rho]\) 中的素因子，保留 w 上限；\(q=l/f\) 无权。实端本为奇 n，在 (5) 中 n 偶时 G 自动为零。移端 \(O(1)\) 行按除数幂可舍。
这里 \(r=sDef\) 的指数 \(\le a+2a+10c+10\rho<\kappa\)，\(q\) 在 (2) 的区间内。即使多个分解给不同区间，逐 r 至多 \(\tau(r)^{O(1)}\) 个，故 (2) 可付；每组 i 先固定 \(G_{\Delta_1}\)。无 \(s,D,e,f,q\) 间人为的互素限制。

还原 (5) 的主项，取 \(C_G=C_{\Delta_1}(X)-L\sum_{m\sim X}P(m)/X\)，得
\[
 C_G\sum_{s,D}g_s R^{\Omega(D)}
 \sum_{\substack{l\in\mathcal J\\l\ {\rm odd}}}\frac{\widetilde U_1(l)}{\phi(sDl)}
       \sum_e u_e\frac{\phi(sDl)}{\phi(sDle)}.                     \tag{6}
\]
内 e 和是独立模型，命中概率 \(\phi(sDl)/\phi(sDlp)\)，故为非负且 \(\ll V_s\)：额外已占 p 只使生存价乘 \(1+1/[p(p-2)]\)，总乘积有界。再用 \(\phi(sDl)\ge\phi(s)\phi(D)\phi(l)\)，只需
\[
 \sum_{\substack{l\in\mathcal J\\l\ {\rm odd}}}
     \widetilde U_1(l)/\phi(l)\ll_\rho (1+\lambda)c.                \tag{7}
\]
令 \(T_-,T_+\) 为 l 两端，均 \(>X^{.48}\)。对奇平方自由 f 有
\[
 \sum_{\substack{l\in\mathcal J\ {\rm odd}\\ f\mid l}}\frac1{\phi(l)}
 = C_o\log(T_+/T_-)\prod_{p\mid f}\frac p{p^2-p+1}+O(X^{-.1}),
 \qquad C_o=\frac12\prod_{p>2}\left(1+\frac1{p(p-1)}\right).
\]
用 \(l/\phi(l)=\sum_{j\mid l}\mu^2(j)/\phi(j)\)，在 \([f,j]\) 倍上求奇调和，\(j\le X^{.2}\) 每项括内误差 \(O(1/T_-)\)，其余用 \([f,j]\ge j\) 付 \(O(L\sum_{j>X^{.2}}1/(j\phi(j)))\)。因 \(f\le X^{10\rho}\) 可加。故再合回 \(\widetilde U_1\)，以 \(p/(p^2-p+1)\) 为概率（**不是** \(1/(p-1)\)），相同块阶乘界给期望 \(\ll 1/(\rho L)\)，证明 (7)。

最后 \(C_G\ll\Delta_1^2\ll (b+c(1+\lambda))^2\)。有
\[
 \sum_{D}\frac{R^{\Omega(D)}}{\phi(D)}
 \le\prod_{Y<p\le X^{(64+2\lambda)c}}
      \left(1+\sum_{j\ge1}\frac{R^j}{\phi(p^j)}\right)\ll_R (1+\lambda)^R
\]
由 Mertens 且 Y 趋向无穷。代入 (6) 正足 (1)。这里先对自由 q 求和才付小导和大导，没有取得逐 q 的 Drappeau 分布。任意 t 上的有号性从**仅多收退化非负项**而来，不是对双线性大筛的绝对值作无根据的交换。

有限检查见 [dispersion61.py](dispersion61.py)，不作外部定理的证明。
