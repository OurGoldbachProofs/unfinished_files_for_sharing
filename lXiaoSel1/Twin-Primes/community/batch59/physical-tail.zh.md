# B59｜不添频率：原盒首次未付的物理长除数

**同一原样本，纸证。** 用 [B53](../batch53/moving-pair.zh.md#原样本与变余类) 的固定 \(+2\) 原盒、\(H=\mathfrak S_2 X/L^2,\ L=\log X\)、权 \(w_\lambda s\)。记 \(b=pu,\ t=r's-2,\ v=(rs-2)/b,\ I=I_{r'}\)；右列仍是 \(\mathcal B_\lambda=F_X(t)=\sum_{p'\mid t}\alpha_{p'}1_{\mathbb P}(t/p')\)，\(p'\) 也始终是真素。记 \(\Pi\) 为 [B54–58 已经扣过的原整族](../batch58/principal-switch.zh.md#4-验收合账只拼原来这批分母的一次增量) 的一次精确正交投影，\(\Pi^\perp=I-\Pi\)。**不选任何新辅助分母。**

取物理除数截点 \(D=X^{.121}\)，定义
\[
  U_D(v)=\sum_{\substack{d\mid v\\d\le D}}\mu(d)\frac{\log(v/d)}{\log v},
  \qquad W_D(v)=\sum_{\substack{d\mid v\\d>D}}\mu(d)\frac{\log(v/d)}{\log v}.
\]
\(d\) 是 \(v\) 的真除数，和投影的辅助分母 \(h\) 不是一个变量。本次付款：
\[
\begin{split}
 \mathcal I(U_D,\mathcal B)&=M_*+o(H^2),\\
 \mathcal I(\Pi U_D,\Pi\mathcal B)&=M_*+o(H^2),\\
 \mathcal I(\Pi^\perp P,\Pi^\perp\mathcal B)
  &=\mathcal I(\Pi^\perp W_D,\Pi^\perp\mathcal B)+o(H^2)
   =\mathcal I(W_D,\mathcal B)+o(H^2).                          \tag{1}
\end{split}
\]
并非给 \(M_*\) 两次信用：一式是全列，一式是**其已付投影**，差才付真实正交余块中的全部 \(d\le D\)。[B52 §2](../batch52/unmarked-ledger.md#2-the-true-unmarked-slice-and-its-known-part) 已用同一 Fouvry 原理付较短 \(E=X^{.10}\) 的全列比较；这里新核的是固定谱补上的正交配价、同一 \(G\) 的还原和 \(.121\) 截点，不是第二个全局分布定理。

## 1. 全列：一个固定类工具

暫让 \(r\) 跑原相对窗口 \((.90r',.91r']\) 内两单位类的真素；这样的标签集记 \(\lambda^\circ\)。长列保 \(r's\equiv1(6)\)、原 \(s\in I\) 与 \(F_X(r's-2)\)。当 \(d\mid v\) 时原类为 \(rs\equiv2(bd)\)，\(d\) 必奇且 \(3\nmid d\)。反过来 \(rs\equiv2(bd)\) 给 \(v\) 实整数；在这个长列上补回原 \(r\equiv r'(3)\) 恰为模 \(bd\) 减模 \(3bd\) 的两个固定类。这样短 \(r\) **不预扭模3**。\(p,u>D\) 保 \( (b,d)=1\)，且 \(r\nmid b\)；\(r\mid d\) 不会命中真进程，左主项也用原单位条件剔除。

[Fouvry 1987 (1.3),(1.4),(C.4), p.619](https://www.numdam.org/item/10.24033/asens.1547.pdf#page=4) 取短真 \(r\)、长任意有界的**原两素列**、固定 \(a=2\)，模槽 \(ud,p\)（或 \(ud,3p\)）。在原二分尺度 \(R_0\asymp r'\) 下，短 \(N\asymp R_0\)，长 \(T\asymp X/R_0\)，\(x_{\rm F}=4NT\asymp X\)。最大指数 \(N:.015901,\ R_m:.420001,\ S_m:.159001\) 给三条刊本门
\[
    2R_m+S_m=.999003,\quad
    (5/2)N+R_m+(5/2)S_m=.857256,\quad
    (5/4)N+(3/2)R_m+2S_m=.96787975
\]
（此行 \(N,R_m,S_m\) 指其指数）。例如 \(\epsilon=.0004\) 有余。\(ud\) 的原 \(u\) 唯一，因为 \(u>D\)；\(p\) 独槽。真 \(r\) 的 SW（附加互素也要留）与 [B58 §3](../batch58/principal-switch.zh.md#3-原文-c4-及不重复的主项) 一样。

权 \(1-\log d/\log v\) 不可当作一个模槽。写
\[
 \log v=L-\log p-\log u+\log(r/r')+\log(r's/X)+O(X^{-1}).
\]
以 \(L\) 为底作几何展开，比例绝对值 \(<.46\)。取 \(O_A(\log L)\) 阶，逐项多项式分到 \(ud,p,r,s\)（\(\log d/L\) 放 \(ud\)）；系数总量至多 \(4^{O_A(\log L)}\)，亦即固定对数幂。短 \(r\) 的各模无关权有对数阶有界变差，可按 SW 指数收；长权仍含原 \(F_X\)，并可直接乘 \(r's/X\) 后再乘回 \(X/r'\)。两原窗口在每个 \(r'\) 上是矩形，星边自动满足。以 \(\sum_{p,u,d}1/\phi(bd)\ll L^C\) 与 \(+1\) 薄格价 \(X^{1+.015901+.579002+o(1)}\) 付截余及 \(O(X^{-1})\) 误差。Fouvry 是**先在模槽上有号求和**，不使用不存在的逐模绝对估计。于是全列等于下列左单位主项加 \(O_A(X^2L^{-A})\)：
\[
 \frac12\sum_{\lambda^\circ}\frac{w_\lambda}{\phi(b)}
 \sum_{\substack{s\in I,\ r's\equiv1(6)\\(s,b)=1}}sF_X(t)
 \sum_{\substack{d\le D\\(d,6rs)=1}}\frac{\mu(d)}{\phi(d)}
                    \left(1-\frac{\log d}{\log v}\right).            \tag{2}
\]
因 \(rs\) 在模3 必为单位，模 \(3bd\) 主项恰取一半；不是默默把 \(r\) 换成独立的另一素。

## 2. 还原的主项必须就是 \(G M_0\)

记 \(C_m=\prod_{\ell\mid m,\ \ell\ge5}(\ell-1)/(\ell-2)\)。[LD1 (3)](../../round86/long-divisors/ledger.md#2-true-short-side-main-term-and-moving-the-cut) 的 \(\mu/\phi\) 两个和，在排除 \(6m\) 后同法给
\[
 \sum_{\substack{d\le D\\(d,6m)=1}}\frac{\mu(d)}{\phi(d)}=O_A(L^{-A}),
 \qquad
 \sum_{\substack{d\le D\\(d,6m)=1}}\frac{-\mu(d)\log d}{\phi(d)}
       = 2\mathfrak S_2 C_m+O_A(L^{-A})                             \tag{3}
\]
一致于 \(m=O(X^C)\)（任意固定 C）。 具体地，在 \(1/\zeta(1+z)\) 外的 Euler 余因子，去掉 3 使零处价 \(2\mathfrak S_2\)，再乘 \(\prod_{\ell\mid m,\ell\ge5}(1-\ell^{-z}/(\ell-1))^{-1}\)。绝对系数质量在 \(z=0\) 为 \(O(L^{C'})\)，在 \(z=-1/8\) 为 \(e^{O(L^{1/8})}\)，因为 \(m\) 至多 \(O(L)\) 个不同素因子，按最小的 \(O(L)\) 个整数上包 \(\sum\ell^{-7/8}\)。先截这个逆卷积于 \(D^{1/2}\)，Rankin 余省幂；剩下均可对 \(\mu(n)/n\) 及其一次对数用原零自由区 PNT。此处得到任意固定日志省，**不**依赖 \(\tau(m)\ll L^C\) 的逐行假设。

(2) 中 \(C_{rs}=C_s(1+O(1/r))\)；丢掉 \((s,b)=1\) 只数 \(p\) 或 \(u\) 倍数，均用 \(F_X=O(1)\) 付 \(L^C(X^2/X^{.0158}+XR_0)\)。展开 \(C_s=\sum_{k\mid s}c(k)\)，\(c(k)=\mu^2(k)1_{(k,6)=1}\prod_{\ell\mid k}(\ell-2)^{-1}\)。切 \(k\le L^J\)：余按整数倍数和 \(c(k)\ll L^C/k\) 一致上包，给 \(L^C(X^2/L^J+XR_0)\)（\(k\le s\asymp X/R_0\)）。小 \(k\) 时固定真 \(p'\)，\(s\) 条件等价于真 \(q'\) 的一个单位进程模 \(6r'k\)：
\[
                   p' q'\equiv-2\pmod{r'k},\qquad p'q'\equiv5\pmod6.
\]
BV 在真 \(q'\asymp X/p'\) 上对 \(r'\) 取最大端点；乘原 \(s/\log v\) 只付 \(O(X/R_0)\) 变差，再求 \(O(R_0)\) 个 \(r\)。\(r'\perp k\)，原 \(p'\) 权保留，最后对 \(p'\) 只损谐和和。此时 \(dq'=r'\,ds/p'\)，该进程的因子为 \(r'/[2(r'-1)\phi(k)]\)。令 \(F_{\rm sm}(s)=\sum_{p'}\alpha_{p'}/[p'\log((r's-2)/p')]\)。还原 (2) 成
\[
  \frac{\mathfrak S_2}{2}\prod_{\ell\ge5}\left(1+\frac1{(\ell-2)(\ell-1)}\right)
  \sum_{\lambda^\circ}\frac{w_\lambda}{\phi(b)}\frac{r'}{r'-1}
            \int_I\frac{sF_{\rm sm}(s)}{\log v}\,ds+o(H^2).           \tag{4}
\]
Euler 延尾绝对可收，例如 \(\sum_k c(k)k^{1/2}/\phi(k)<\infty\)。乘积与 \(\mathfrak S_2\) 合为 \((3/2)G\)：每个 \(\ell\ge5\) 的乘积因子正是 \(1+(\ell-1)^{-3}\)。另一方面 B53 的原 \(M_0\) 从 \(s\) 格步 \(6b\) 还积分的系数是
\[
  \frac1{6b}\frac{6r}{\phi(6r)}\frac{6K}{\phi(6K)}
  =\frac{3}{2\phi(b)}\,\frac r{r-1}\,\frac{r'}{r'-1}.
\]
这里只在原 \(r\equiv r'(3)\) 求 \(r\)。逐 \(r'\) 按真 \(r\) 的固定模3 SW（真实短窗和有界变差）回到半个 \(\lambda^\circ\)，而 \(r/(r-1)=1+O(1/r)\) 可付。故 (4) 是原 \(G M_0=M_*+o(H^2)\)，没有从两个边际另造一个校准值。

## 3. 已付投影：用物理 d 的正交，先省掉逐剩余类的损失

在原行写 \(v_j=v_0+6rj\)、\(S_\lambda=\sum s_j\)、\(N_\lambda\asymp X/K\gg X^{.5260}\)。对**已经选定**的分母 \(h\) 的每个既约频率 \(a/h\)，兼容的物理 \(d\) 必有 \((d,6r)=1\)，\(d\mid v_j\) 是 \(j\equiv x_d(d)\) 一类。在此等差上：
- 若 \(h\nmid d\)，非平凡的有限几何和绝对值 \(O(h)\)；乘 \(s_j(1-\log d/\log v_j)\) 的变差只付 \(O(X/R_0)\)。
- 若 \(h\mid d\)，相位恰为 \(e(-a x_h/h)\)，按一类步长 \(d\) 的整数误差换到真实 \(j\) 区间积分。若 \(h\) 非方自由或 \((h,6r)>1\)，这一分支为空。

因此总整数误差每频至多 \(O(Dh/N_\lambda)\)。在 \(h\mid d\) 项先令 \(d=h c\)，已经提出 \(\mu(h)/h\)，不逐 \(h\) 个类取误差。对 \(c\le D/h,\ (c,6rh)=1\) 的 \(\mu(c)/c\) 和其对数和，完全按 (3) 的逆卷积证明，Euler 逆现在为 \(\prod_{\ell\mid 6rh}(1-\ell^{-1-z})^{-1}\)，在零处值 \(6rh/\phi(6rh)\)。\(D/h\ge X^{.0947}\) 有统一正幂余；\(\log h/\log v\) 那项乘的是零主项。用实际 \(\bar\rho_\lambda=(\rho_\lambda,1)_\lambda\) 后得到
\[
  \widehat U_{D,\lambda}(a/h)=
  \begin{cases}
   \bar\rho_\lambda\,\dfrac{\mu(h)}{\phi(h)}e(-a x_h/h), &(h,6r)=1,\\
   0,&(h,6r)>1
  \end{cases}
  +O_A\left(L^{-A}/h+Dh/N_\lambda\right).                        \tag{5}
\]
h=1 同式，非方自由由 \(\mu(h)=0\)；端点的离散 \(\bar\rho\) 误已计。

(5) 的主系数恰为**同一真左列**的「底 \(r\) 主、辅助全主」系数，到 \(O_A(L^{-A}/h)\)：当 \((h,r)=1\) 用原 \(D_{0,\lambda}(1)/[\phi(r)S_\lambda]=\bar\rho_\lambda+O_A(L^{-A})\)；\(r\mid h\) 时左升类本就没有这一主组件。右仍是原真 \(F_X\)。对全部已选分子合并误差，平方根价
\[
             O_A(L^{-A+1/2}+D X^{2(.0262)+o(1)}/N_\lambda)
\]
用 \(\sum_{h\le Q}\phi(h)/h^2\ll\log Q\)，末端的幂差至少 .3526。配原 Bessel 及总权 \(O(X^2 L^C)\)，此误差 \(o(H^2)\)。精确投影与原始系数之间的 Gram 误差幂省照 B58 留；\(|U_D|\le\tau(v)=X^{o(1)}\) 也不吃掉它。

这个**指定主组件**的真配价已经分支结算：低 \(h\le L^4\) 及至多对数的新尾用 B54 §1 和其 Ramanujan 尾；其余旧 \(h\le X^{D_0}\) 用 B56 §§3–4 的同角色绝对上价（这里 \(a_{\rm left}=1,\ g=1\)，右提升照旧）；B57 的同素带仅需 B58 已证的左主各项。所有步骤是对既选分母取全分子，没有左非主分支被再加回来。因此配价就是 \(M_*+o(H^2)\)，完成 (1) 的第二式。

## 4. 现在实际留下什么

\(\mu*\log=\Lambda\) 是点态，故左真 \(P=U_D+W_D\) 除了真实的 proper primes powers 校正；只数整数中 \(v\) 的这些幂，不用平方自由假设。其平方权范数至多
\[
         X^{1+.015901+.458002+.271+o(1)}=X^{1.744903+o(1)}
\]
（固定行数、\(s\ll X/R_0\)、每行 \(O(\sqrt V L)\) 候选），与右 Bessel 配后仍省幂。正交和前两式即给 (1) 末式。**整个归约保原两真腿和同一个 \(s\)**；短卷积、长卷积分别不是真素指示，正因保留两者的精确等式才可用。尤其对真素 \(v\)，\(W_D(v)=0\) 点态；不许把真右 \(p'q'\) 改成整数来估 \(W_D\)。

现在单一过线目标是在**这个原盒与原权**上证明
\[
 \sum_\lambda w_\lambda\sum_{s\ \mathrm{on\ the\ original\ row}}
     s\,1_{\{t=p'q'\ {\rm with\ true\ primes}\}}\alpha_{p'}\,W_D(v)
       =o(H^2),\qquad H^2=\mathfrak S_2^2 X^2/L^4,                   \tag{6}
\]
其中右分带使表示唯一。例如 \(O(X^2/L^5)\) 即足；只结算 B53 此盒，不会自动过 B36 全样本。没有估出 (6)。可核的首次停点是：这套 \(ud,p\) 分槽首先要求 \(\log_Xd<.1214985\)（留固定余量），任意两槽的首三式第 1、3 条又必要 \(\log_X(bd)<.6-\tfrac12\log_X N\le .59205+o(1)\)。

取最靠近该**全两槽**障碍的一件真支撑见证：\(v=ab_1\)，\(a\in(X^{.135},X^{.136}]\) 真素，另一枚真素 \(b_1\asymp X/(pua)\)（指数 .405998–.407 加 \(o(1)\)）。两枚均 \(>D\)，故 \(W_D(v)=-1\)；把其中任一枚当真实 d 都有非零原权，而 \(\log_X(pua)\ge.593>.59205\)，交换 \(a,b_1\) 只增模。此形状的**第一腿边际**实际加权 \(\asymp X^2/L^2\)：固 \(p,u,a,r'\)，在模 \(6r\) 一单位类对 \(b_1\) 用最大 BV，真 \(b_1\) 最短 \(X^{.405998}\)，端窗和 \(r\equiv r'(3)\) 原样；每二分 \(r'\) 档按两真短素和末素三笔 \(L^{-1}\)，三谐和素带各有固定正质量，\(\asymp L\) 档合回 \(X^2/L^2\)。**不声称再要求同 \(s\) 真 \(p'q'\) 后仍有下界**，也不把某个负子层的大小当作全部有号量。该支出只卡这个 Fouvry 顺序，未排除新的两真腿联合色散。

无新频带、无公开题号、未外发。
