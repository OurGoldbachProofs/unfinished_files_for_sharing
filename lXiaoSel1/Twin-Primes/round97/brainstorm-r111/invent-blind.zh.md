# R111 独立盲封原稿：用局部消均值的四角回声识别奇偶集中

## 一、发明的操作

我想把问题从「一个素数旁边的整数，究竟有几个素因子」改成：

> 如果所有质量都集中在偶数个素因子上，那么把整数拆成乘法表以后，相隔很远的两列，是否必然对同一批行表现出相同或相反的偏好？

这里的关键是完全乘法性：\(\lambda(ab)=\lambda(a)\lambda(b)\)。假设只有偶 \(\Omega\) 的格子能够出现，那么列 \(b\) 只能使用与自己符号相同的行。这个限制不仅影响单列的数量，还会制造跨列重复的选择模式。

因此，我建议不直接估计带 \(\lambda\) 的一维和，而是：1. 将真素数轴写成乘法表 \(\vartheta(ab+2)\)；2. 每一列分别扣除自己的局部同余均值，连同未知的列密度一起扣掉；3. 使用一种只依赖素因子大小的正权重，使原来的 Möbius 系数和素数系数都能安全地从估计中脱离；4. 测量两个不同行、两个不同列形成的四角回声。最终需要的新估计是不带 Möbius 符号的四角量。它不要求预先知道哪些行、哪些列是素数。

## 二、先把原目标无损地拆成短项与乘法表

记 \(L=\log X\)，\(\mathfrak S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\)，\(H=\mathfrak S X/L^2\)。使用真素数函数 \(\vartheta(m)=\mathbf1_{\mathbb P}(m)\log m\)。设 \(T_X=\sum_{X<n\le2X}\Lambda(n)\vartheta(n+2)\)。右侧始终是真素数。

取 \(U=X^{1/10},\,V=X^{1/5}\)。固定 \(f\in C_c^\infty(\mathbb R)\)，\(0\le f\le1,\ f=1\) 于 \([0,1/10]\)，\(f=0\) 于 \(t\ge1/5\)。定义 \(\mu_f(d)=\mu(d)f(\log d/L)\)，\(c(a)=\sum_{d\mid a}\mu_f(d)\)，则 \(c(a)=0\) 若 \(1<a\le U\)。\(\Lambda_s=\Lambda 1_{b\le V},\,\Lambda_\ell=\Lambda-\Lambda_s\)。由 \(\log=\mathbf1*\Lambda\) 得
\[
\Lambda=\mu_f*\log+\Lambda_s-c*\Lambda_s+(\delta_1-c)*\Lambda_\ell,\qquad T_X=I_X-S_X,
\]
\[
I_X=\sum_{d\le V}\mu_f(d)\sum_{X<dk\le2X}\log k\,\vartheta(dk+2)
-\sum_{d,m\le V}\mu_f(d)\Lambda(m)\sum_{X<dmk\le2X}\vartheta(dmk+2),
\]
\[
S_X=\sum_{a>U,\ b>V,\ X<ab\le2X}c(a)\Lambda(b)\vartheta(ab+2).
\]
偶数 \(a,b,d,m\) 在相应素数项自动消失，可限奇数。不是近似分解，没有遗失长除数或换成平均移位。

## 三、第一检查：短项的主系数

短项最大模数 \(V^2=X^{2/5}\)。第一主项 \(X\sum_{2\nmid d}\mu_f(d)(L+2\log2-1-\log d)/\varphi(d)\)，第二主项 \(X\sum_{2\nmid dm}\mu_f(d)\Lambda_s(m)/\varphi(dm)\)；第二项合并模数后的系数绝对值不超过 \(\log(dm)\)。

设 \(J\) 为全体奇素或删一个素数，\(g_J(d)=\prod_{q\mid d,q\in J}q/(q-1)\)。则
\[
F_J(z)=\sum_{2\nmid d}\frac{\mu(d)g_J(d)}{d^{1+z}}
=\frac1{\zeta(1+z)(1-2^{-1-z})}\prod_{q\in J}\left(1-\frac1{(q-1)(q^{1+z}-1)}\right).
\]
\(F_J(0)=0\)，全体奇素时 \(F_J'(0)=\mathfrak S\)。通常的 Möbius 素数定理及其光滑截断给 \(\sum_{2\nmid d}\mu_f(d)/\varphi(d)=O_N(L^{-N})\)，\(\sum_{2\nmid d}\mu_f(d)\log d/\varphi(d)=-\mathfrak S+o(1)\)。第二项在 \(m=q^k\) 时 \(dm/\varphi(dm)=qg_{J\setminus\{q\}}(d)/(q-1)\)，删去一个 Euler 因子的截断估计一致，第二项 \(o(X)\)。故 \(I_X=\mathfrak S X+o(X)\)。

\(Q_X=\sum_{X<p^\nu\le2X,\nu\ge2}\log p\,\vartheta(p^\nu+2)\ll\sqrt X L^2\)；\(N_{PP}(X,2X]/H=(1+O(1/L))(T_X-Q_X)/(\mathfrak SX)\)。目标是在原尺度证明 \(S_X\le(1-\delta)\mathfrak SX\)；\(S_X=o(X)\) 会给 Hardy–Littlewood 渐近。

## 四、第二检查：正形状包络

\[
 h_j(t)=\prod_{q\mid t}\min(2,2^j\log q/L),\qquad w(t)=\sum_{j\ge0}2^{-16j}h_j(t).
\]
乘积遍历不同素因子，权不显式用 Möbius/Liouville 符号。傅里叶反演给
\[
c(a)=\frac1{2\pi}\int_{\mathbb R}\widehat f(\xi)\prod_{q\mid a}(1-e^{i\xi\log q/L})\,d\xi .
\]
用 \(|1-e^{it}|\le\min(2,|t|)\) 和快速衰减在二进频段分组，\(|c(a)|\ll_f w(a)\)；若 \(b=q^k\)，\(w(b)\ge\log q/L\)，故 \(\Lambda(b)\le Lw(b)\)。对固定 \(\eta>0,X^\eta\le A\le2X\)，主张 \(\sum_{A<t\le2A}w(t),\sum w(t)^2\ll_\eta A/L\)。对 \(\nu=1,2\)，用 \(\log t=\sum_{q^k\parallel t}\log(q^k)\) 与正乘法函数初等平均，
\[
\sum_{A<t\le2A}h_j(t)^\nu\ll {A\over\log A}
\exp\!\sum_{q\le2A}{\min(2,2^j\log q/L)^\nu\over q-1}.
\]
\(q\le \exp(L/2^j)\) 部分 \(O(1)\)，其余至多 \(2^\nu j\log2+O(1)\)。合上 \(2^{-16j}\)，二矩用 Cauchy。

## 五、逐列消去经验同余均值

二进分块 \(A<a\le2A,\ B<b\le2B\)，保 \(a>U,b>V,X<ab\le2X\)，非空块集 \(\mathcal D_X\)，\(AB\asymp X,|\mathcal D_X|\ll L\)。取缓慢增长的平方自由 \(W\le2L^{1/4}\)（例如最大的素数连乘积），列窗口 \(J_b=(A,2A]\cap(U,\infty)\cap(X/b,2X/b]\)。设
\[
m_{b,r}={\sum_{a\in J_b,a\equiv r(W)}w(a)\vartheta(ab+2)\over\sum_{a\in J_b,a\equiv r(W)}w(a)},\quad
M_{ab}=1_{a\in J_b}\bigl(\vartheta(ab+2)-m_{b,a\bmod W}\bigr),
\]
空类为零。不需要知道单列理论密度。

## 六、恢复旧量

需用 \(\sup_{J\subset(A,2A],r\bmod W}|\sum_{a\in J,a\equiv r(W)}c(a)|\ll_N A L^{-N}\)，\(J\) 为子区间且 \(A\gg X^{1/10}\)。将 \(c(a)\) 在 \(D=X^{1/20}\) 拆除数；小 \(d\) 数 \(k\) 给 \(|J|/W\sum_{d\le D,(d,W)\mid r}\mu(d)(d,W)/d+O(D)\)。令 \(g=(d,W)\)，对余部用带互素条件的短 Möbius 素数定理。大 \(d\) 固定 \(k\)，用小模数 Möbius 算术进展估计及光滑分部，\(k\) 求和只加一个对数。精确被扣
\[
R_{AB}^{\rm loc}=\sum_b\Lambda(b)\sum_{r\bmod W}m_{b,r}\sum_{a\in J_b,a\equiv r(W)}c(a).
\]
\(m_{b,r}\ll L\)，故 \(\sum R_{AB}^{\rm loc}=o(X)\)，\(S_X=\sum_{\mathcal D_X}\sum_{a,b}c(a)\Lambda(b)M_{ab}+o(X)\)。这是经典小模数 Möbius 分布，不假设固定 +2 的有号相关。

## 七、四角回声

\[
G_{AB}={L^4\over A^2B^2}\sum_{a,a',b,b'}w(a)w(a')w(b)w(b')M_{ab}M_{a'b}M_{ab'}M_{a'b'}\ge0.
\]
即 \((L^4/A^2B^2)\sum_{b,b'}w(b)w(b')(\sum_a w(a)M_{ab}M_{ab'})^2\)。四个位置都是 \(ab+2,a'b+2,ab'+2,a'b'+2\) 真素数位置。

## 八、它如何控制原余量

\(u_A=(L/A)\sum_a c(a)^2/w(a)\ll_f1\)，\(v_B=(1/(LB))\sum_b\Lambda(b)^2/w(b)\ll1\)。设 \(D_{ab}=\sqrt{w(a)w(b)}M_{ab}\)，则 \(\|D\|_{\rm op}\le(\operatorname{tr}((DD^*)^2))^{1/4}=\sqrt{AB}G_{AB}^{1/4}/L\)。因此
\[
|\sum_{a,b}c(a)\Lambda(b)M_{ab}|\le(AB/L)\sqrt{u_Av_B}\,G_{AB}^{1/4},\qquad
|S_X|\le o(X)+ L^{-1}\sum_{\mathcal D_X}AB\sqrt{u_Av_B}\,G_{AB}^{1/4}.
\]
未假定原系数随机或与乘法表独立。

## 九、可推翻预测

强 C4：\(L^{-1}\sum_{\mathcal D_X}G_{AB}\to0\)，经 Hölder 将推出 \(S_X=o(X)\) 与 \(N_{PP}\sim H\)。弱门 \(\liminf \mathcal E_X<1\)，其中 \(\mathcal E_X=(\mathfrak SX L)^{-1}\sum AB\sqrt{u_Av_B}\,G_{AB}^{1/4}\)；若无限多个 \(X\) 有 \(\mathcal E_X\le .95\)，则该列真素对至少 \((.05-o(1))H\)。强预测失败不等于猜想失败，四角范数可能统一控制了太多方向。

## 十、对抽象全偶模型的识别

设非负 \(Y_{ab}\) 支持于 \(\lambda(a)\lambda(b)=+1\)，同法逐列消均值成 \(M^Y\)。取 \(AB=X\) 的完整子矩形 \(J_A=(A,4A/3],J_B=(B,4B/3]\)，乘积在 \((X,2X)\)。可逆类 \(r\) 的两种奇偶带权质量 \(W_r^\pm=\sum_{a\in J_A,a\equiv r(W),\lambda(a)=\pm1}w(a)\asymp A/(L\varphi(W))\)：下界分别取真素与 \(a=qs,\ A^{.3}<q<A^{.4},s\) 真素；上界拟从正权重平均加小模数素数进展得到。令 \(\bar\lambda_r=(W_r^+-W_r^-)/(W_r^++W_r^-)\)，故 \(|\bar\lambda_r|\le1-c_0\)。以 \(f_a=1_{a\in J_A,(a,W)=1}(\lambda(a)-\bar\lambda_{a\bmod W})\)，\(g_b=1_{b\in J_B}\lambda(b)\) 测试；每列的背景与 \(f_a\) 严格正交，支撑上
\[
\sum w(a)w(b)f_ag_b M^Y_{ab}
=\sum_{a\in J_A,(a,W)=1,b\in J_B} w(a)w(b)(1-\bar\lambda_r\lambda(a))Y_{ab}
\ge c_0\sum w(a)w(b)Y_{ab}.
\]
故 \((G^Y_{AB})^{1/4}\gg L^2/(AB)\) 乘这个内部质量。若表在内部矩形保留正比例质量，四角回声不能趋零。没有声称无孪生等价全偶；这个反模型只验探测器。

## 十一、最小检验

A. 比较行列零均值、平方和相同的两个 4×4 符号矩阵。第一个行 \(++--,++--,--++,--++\)，第二个行 \(++--,-++-,--++,+--+\)。归一四矩分别为 1、1/2，显示检测到单轴矩之外的信息。

B. 取 \(X=2^{20},2^{22},2^{24}\)，对平衡与不平衡块试真表 \(\vartheta(ab+2)\)、保真素但截偶的 \(2\vartheta(ab+2)1_{\lambda(ab)=1}\)、只作探测仪对照的 \((W/\varphi(W))1_{(ab+2,W)=1}(1+\lambda(ab))\)。报原质量、中心后回声、重复行列、四个真不同位置、\(u_A,v_B\) 与实际中心退款。类太细只有一个格时中心必为零，不能算成功。

C. 逐项核 \(T_X=I_X-\sum R_{AB}^{\rm loc}-\sum_{A,B,a,b}c(a)\Lambda(b)M_{ab}\)，比较四角上界对实际有号和之倍数。若大几十倍，先改范数，不扩大网。上述试算未在盲稿中执行。

## 十二、真正的余量

重复行列正规化贡献不超过 \(X^{o(1)}L^8(1/A+1/B)=X^{-1/10+o(1)}\)。交叉乘积即使不同人同值，借除数界代价 \(X^{-1+o(1)}\)。关键是四个位置均不同却满足乘法矩形 \((ab)(a'b')=(ab')(a'b)\)，亦即 \((p_{11}-2)(p_{22}-2)=(p_{12}-2)(p_{21}-2)\)。不能将四个素数当独立。下一步应估此乘法矩形的消均值四素数相关。

## 十三、诚实边界

光滑 Möbius 反演 → 正形状包络 → 按真列数据局部消均值 → 四角回声。保留了原量恢复、原真素轴与主项系数，系数不假设独立，能检测具正内部质量的全偶模型，给出明确强弱预测。未证的是实际整数素数矩阵的逐块聚合四角衰减；可能强于孪生素数猜想，不能因形式中不再显式出现 Liouville 符号就宣称跨过奇偶障碍。
