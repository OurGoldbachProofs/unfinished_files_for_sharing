# LD57 · 只留嵌套的退化对，给二次单向费率及一般模段的双向费率

沿 [LD56](true-prime.md) 的外部定理与换基，另在一个新增分支用 [Maynard I v2 p.18 Lemma 8.4](https://arxiv.org/pdf/2006.06572v2#page=18)（该文注明原自 BFI II Theorem 3）。\(P=1_{\mathbb P}\)，固定 \(h=\pm2\) 之一，\(L=\log X\)。以下是**单向**包定理；普通模段双向在 §4 单独导出。主系数从普通整数数值求得，不涉及孪生预测。

## 1. 同一输出序列的嵌套与绝对分布

取充分小**固定** \(0<\Delta\le10^{-6}\)，\(100\Delta<\delta_0\)，其中 \(\delta_0\) 是 LD56 §2 的 BFI 绝对常数。令 \(r=\Delta+\Delta^2\)，\(\kappa=.165\)。只对无重 \(P^-(m)>X^\kappa\) 的 m 定义下列例外指示 \(E_{j,\Delta}\)，j 为精确素因子数，写各因子指数 \(\log_X p\) 为 \(x\le y\le z\le v\le\cdots\)。即使 \(m=n+h\) 略越过 dyad 也按同式；所有不合条件者取 0。

* j=4,5,6 时皆包含 **A 区**：\(x\ge 1/6-2r,\ z\le1/6+5r\)。
* j=4 时另取下列三者的并：
  * **B 区**：\(1/6-2r\le x\le1/6+5r,\ |y-1/4|\le6r,\ |x+v-1/2|\le r\)；
  * **C 区**：\(x\ge1/4-5r\)；
  * **D 区**：\(1/6-2r\le x\le3/14+r,\ (y-x)+(v-z)\le2r\)。

同一 j 的各区相交只算一次。定义
\[
 F_\Delta=P+6E_{4,\Delta}+36E_{5,\Delta}+150E_{6,\Delta}.
\]
显然 \(P\le F_{\Delta'}\le F_\Delta\) 对 \(0<\Delta'\le\Delta\) 逐整数成立。以下有
\[
\begin{split}
 \mathcal D_\Delta(F_\Delta)
 &:=\sum_{\substack{d\le X^{.5+\Delta}\\(d,h)=1}}
 \left|\sum_{X<m\le 2X}
 F_\Delta(m)\left(1_{m\equiv h\ (d)}-\frac{1_{(m,d)=1}}{\phi(d)}\right)\right|
 \ll_{A,\Delta} X L^{-A}\quad(\forall A>0),\\
 C_\Delta(X)&:=\frac L X\sum_{X<m\le2X}F_\Delta(m)
 =1+(44+96\log(3/2))\Delta^2+O(\Delta^3)+o_{X;\Delta}(1).       \tag{1}
\end{split}
\]
这里 \(O(\Delta^3)\) 的常数绝对，末项按每个固定宽度分别取 X 极限。若先用固定宽度实值 \(C_\Delta(X)\)，不需要把普通 PNT 边误写成任意对数节省。

## 2. 分布证明：四素的第二个大对是关键

由 LD56 (2),(4)，只要在粗四、五、六素的上述区域**之外**把相应的 6、36、150 扣除。粗重素的支撑 \(O(X^{1-\kappa})\) 用 LD56 的固定除数矩付。其余沿 LD56 §3 的短格、跨边、基本大筛与 SW；本稿新截面是有限个线性比较，可以依次割为不交块。处处令 \(\epsilon=\Delta^2/10\) 为 Maynard I 的固定裕量；要求 \(s+t>.5+r\) 时，\(r-\Delta=\Delta^2\) 足以盖 \(Q X^\epsilon<KL'\) 及倍长分段和 \(O(1/L)\) 的扰动。s,t 对应 \(L',K\)，真素或有界阶真素乘积分格后各满足所用互素 SW，余组作第三轴。本稿未要求任何不带余量的边界定理。

1. 若 \(x<1/6-2r\)，用 Fouvry 单短轴 x，余轴合并。\(.625-.75x>.5+1.5r\)，另一端 \(.5+x/2\ge .5825\)，可取 \(\eta=\Delta/3\)。以下均设 \(x\ge1/6-2r\)。若 \(x+y+z\le.5+r\)，则 \(z\le1/6+5r\)，已入 A。若 \(.5+r<x+y+z\le.61\)，取 \(s=x,t=y+z\)，与 LD56 的 Prop.8.3 路线同，\(t\le.445,\ 4s+t\le1.22\)。这已处理 j=5,6，因为前三之和在此两阶至多 \(.6+O(1/L)\)。
2. 余下四素 \(x+y+z>.61\)，故 \(v<.39+O(1/L)\)。若 \(x+v>.5+r\)，取 \(s=x,t=v\)，仍过 Prop.8.3，因 \(x+v\le(1+2v)/3+O(1/L)\)，\(4x+v\le(4-v)/3+O(1/L)\)。若 \(x+v<.5-r\)，则 \(y+z>.5+r\)（m 在 \((X,2X]\)），取 \(s=y,t=z\)，\(y+z\le 2(1-x)/3+O(1/L)<.557\)，\(z\le3(y+z)/4\)，用 Lemma 8.6。
3. 所以 \(|x+v-.5|\le r\)。若 \(y+v>.5+r\)，可用 \(s=y,t=v\) 的 Lemma 8.4。具体地，
\[
 v\le 1/3+3r,\qquad y\le1/4+r/2+O(1/L).
\]
若不在 B，则 \(x>1/6+5r\) 或 \(y<1/4-6r\)。前者使 \(v<1/3-4r\)，后者配合上述 v 上界。两者各给
\[
 3v+2y<1.5-\epsilon,\qquad 3v+4y<2-2\epsilon,\qquad
 2v+5y<2-2\epsilon
\]
并有固定余；即该引理三条上限（其 \(Q<X^{2/3-\epsilon}\) 亦满足）。若 \(y+v\le.5+r\)，则
\[
          0\le(y-x)+(v-z)=2(y+v)-\log_Xm\le 2r .
\]
这正是两对分别接近的条件，不止一个半级等式。
4. 若此时 \(x\le3/14+r\)，已入 D；否则 \(z+v\le1-2x+O(1/L)<4/7-\epsilon\)。若 \(z+v>.5+r\)，则 \(s=z,t=v\) 过 Lemma 8.6，因 \(v-z\le2r\)。最后 \(z+v\le.5+r\) 时 \(v\le1/4+3r/2\)，故 \(x\ge1-3v\ge1/4-5r\)，已入 C。

这完成 (1) 第一式。全部上游仅按印刷定理转用，未复证其内部估计。

## 3. 普通质量、真非负包和允许的补项

有序粗 j 素的普通主系数为 \(dx_1\cdots dx_{j-1}/(x_1\cdots x_j)\) 在 \(\sum x_i=1\) 上（末素 PNT、其余 Mertens），密度有绝对上界。严格排序后不再除阶乘。A 固定前三枚在宽 \(7r\) 内；B 固定 x,y,v 在 \(O(r)\) 宽内；C 使 x,y,z,v 全在 \(O(r)\) 宽内。故除 D 外只付 \(O(r^3)\)。D 写 \(u=y-x,\ w=v-z\)，则
\[
 y=x+u,\quad z=(1-2x-u-w)/2,\quad v=z+w,\qquad
 dx\,dy\,dz=\tfrac12 dx\,du\,dw .
\]
这里 \(u,w\ge0,\ u+w\le2r\)，全域 \(y<z\) 自动成立。故 D 普通价为
\[
 r^2\int_{1/6}^{3/14}\frac{dx}{x^2(1/2-x)^2}+O(r^3)
 =8r^2(11/12+2\log(3/2))+O(r^3).
\]
积分用 \(t=2x\) 后原函数 \(8(-1/t+1/(1-t)+2\log(t/(1-t)))\)。乘 6 且 \(r=\Delta+\Delta^2\) 得 (1)。

对 LD56 的任意包 W（**不需非负**），沿该稿 §4 在这里精确得到
\[
             \langle W,F_\Delta\rangle=C_\Delta(X)M(W)+O_{A,\Delta,b}(L^{-A}).
                                                                    \tag{2}
\]
相反，只有当 \(W\ge0\) 在本 dyad 全部奇输入上时，才有
\[
 \langle W,P\rangle\le C_\Delta(X)M(W)+O_{A,\Delta,b}(L^{-A}),
 \qquad C_\Delta(X)<1+83\Delta^2                             \tag{3}
\]
（\(\Delta\) 足够小，X 再足够大）。这是一侧价，不对任意 W 自动给同阶下价。若 \(V\ge|W|\) 且已知真总额，则 (2) 严格给
\[
 |\langle W,P\rangle-M(W)|\le
    |C_\Delta(X)-1||M(W)|+C_\Delta(X)M(V)-\langle V,P\rangle+O_A(L^{-A}).   \tag{4}
\]
其理由是 \(F_\Delta-P\ge0\)。例如各单元 \(W_j\ge0\)，\(V=\sum W_j\)，逐 d 总系数绝对和有固定除数幂界，选择 \(W=\sum \zeta_j W_j,\ |\zeta_j|\le1\) 时，(4) 给全部后验选择的总变差界。若 \(\langle V,P\rangle=M(V)+o(|M(V)|)\)，且 \(|M(V)|\) 不比给定负对数幂更稀，先取 X 上极限后相对误差为 \(O(\Delta^2)\)。

另一个用法是**先逐层和后换包**：若 \(U_m\ge I\ge0\)，且各 \(U_m\) 本身是按 m 逐步增加允许模量的包，则有限展开
\[
 U_1F_{\Delta_1}
  +\sum_{m=2}^N (U_m-U_{m-1})F_{\Delta_m}
  +\sum_{m=2}^N U_{m-1}(F_{\Delta_m}-F_{\Delta_{m-1}})
  =U_N F_{\Delta_N}.
\]
若 \(\Delta_m\) 非降，各新增输出项非负。由此上界 \(IP\) 时，末和的 \(U_{m-1}\) 可改成误差上包 \(V'_{m-1}\ge U_{m-1}-I\)：右侧扣出的公共项 \(I(F_{\Delta_N}-F_{\Delta_1})\) 不会侵入 \(IP\)。该上包支撑若已在前一档内，就可对两档各用 (2)。此处用主导席的逐阶差分提议，具体双曲线应用由该席另写。

## 4. 任意倍长模段：固定 h 的绝对误差和

令 \(\pi_X=\pi(2X)-\pi(X),\ C_o=\tfrac12\prod_{p>2}(1+1/(p(p-1)))\)。有
\[
 \limsup_{X\to\infty}
 \sup_{1\le Q\le X^{1/2+\Delta}}
 \frac{\displaystyle
 \sum_{\substack{Q<d\le\min(2Q,X^{1/2+\Delta})\\d\ {\rm odd}}}
 \left|\pi(2X;d,h)-\pi(X;d,h)-\pi_X/\phi(d)\right|}
 {X/L}
 \le 2C_o(\log2)(44+96\log(3/2))\Delta^2 +O(\Delta^3) .       \tag{5}
\]
同一结论可用 \(\pi_X\) 作分母。二次项系数小于 75（见脚本）。证明不需要对 d 带任意除数权的 Titchmarsh 问题。

将模段记为 \((Q,Q']\)。先看**所有奇 d 不加权**的总额：
\[
 \frac L X\sum_{Q<d\le Q',\ d\ {\rm odd}}
      \big(\pi(2X;d,h)-\pi(X;d,h)\big)
  =\sum_{Q<d\le Q',\ d\ {\rm odd}}\frac1{\phi(d)}+o(1)             \tag{6}
\]
一致。若 \(Q\le\sqrt X L^B\)（B 先固定充分大），由 LD56 (1) 在任意更小固定 \(\Delta'\) 下直接得误差 \(O(\Delta')+o_{X;\Delta'}(1)\)，因模型总和有界；再令 \(\Delta'\downarrow0\)。同样得到该分支的绝对和为 \(o(X/L)\)：按模选符号，上包取全段。

若 \(Q>\sqrt X L^B\)，将 \(m-h=dt\) 转到奇 \(t\le3\sqrt X/L^B\)。固定 t，真素 m 满足 \(m\equiv h\bmod t\)，所在区间为 \((X,2X]\cap(Qt+h,Q't+h]\)，d 自动奇。标准最大端点 BV 给总价误差 \(o(X/L)\)，只要 B 足够大；主项可用区间长度除 \(\phi(t)L\)，因有贡献的 \(t\asymp X/Q\)，谐和总额有界。按 m 积分回去，用
\[
 \sum_{\substack{A<t\le B'\\t\ {\rm odd}}}1/\phi(t)
    =C_o\log(B'/A)+O(A^{-1/2})
       \quad(1\le A\le B'\le 2A).
\]
此式由 \(t/\phi(t)=\sum_{d\mid t}\mu^2(d)/\phi(d)\) 与奇整数调和和得，截断卷积余用 \(1/\phi(d)\ll d^{-1+o(1)}\) 即可。故 t 上区间为 \([(m-h)/Q',(m-h)/Q)\) 时的模型与 d 区间同价至 \(o(1)\)，端点开闭无影响，得 (6)。

在后一分支以 \(V=\sum_{Q<d\le Q',d\ {\rm odd}}1_{d\mid n}\) 及后验所选符号 W 代 (4)，用 (6) 和 \(\pi_X\sim X/L\) 还原，即得 (5)。本段未证明任一固定 \(\Delta>0\) 下原素有任意对数节省；即使 (3) 亦不足以把 \(W\) 换作原素输入。

复算见同目录 nested57.py。只负责有限几何、常数、代数与除数转置，不复证外部定理。
