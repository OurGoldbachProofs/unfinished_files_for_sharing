# R96r-F · 线性擦除界及该路线停损点

**适用边界。** 这里只管预先说明了总段数、位置数和公共顺序变差的删集；它们可以看过命中表后再选。本稿将 [E](variation.md) 的自然序位置预算放宽，代价是 \(R=o(H)\)。不能据此为未分段的真实有号和直接扣款，也不能把命中符号改为独立硬币。§4 说明到此为止不再优化本预算的原因。

## 1. 结果

用 [D §1](clusters.md) 和 E 的记号。两向 \(h=\pm2\) 分别：\(m,q\) 都是真素，\(X^\beta<m<q,\ X<mq\le2X\)，命中指 \(mq+h\) 真素。\(L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)。每二进 m 带的公共 q 顺序总变差至多该带数轴长度的 A 倍，\(1\le A\le X\)，具体按 E §1。各行按限制后的相对名次任取若干非空不交段，R 为总段数，S 为总位置数，D 为总真命中损失。记
\[
 t=SL/X,\qquad I_\beta=\log((1-\beta)/\beta),\quad
 b_A=\log(2+\log A),\quad V(z)=\prod_{p\le z}(1-1/p).
\]
假设 \(R=o(H)\)。

* 固定 A 和固定整数 \(z\ge 20\) 时，取 \(\Delta=\exp((15+\log A)/z)-1\)，有
\[
 \boxed{D/H\le \frac{8}{\beta\mathfrak S V(z)}
        \{t+\sqrt{I_\beta t\,\Delta}\}+o(1).}                         \tag{1}
\]
  可任取固定 z 后取极限，不需假设 t 有极限。比如 A=1，先取 \(z=\lceil 1/t_0\rceil\)，若 \(t\le t_0\) 且 \(t_0\downarrow0\)（先令 X 趋无穷），上极限为 \(O_\beta(t_0\log(1/t_0))\)。**不是**所有 \(t\to0\) 同一个有限线性常数。
* \(A\to\infty,\ t=O(1/b_A)\) 时，有真的线性式
\[
 \boxed{D/H\le \frac{8e^\gamma}{\beta\mathfrak S} b_A t+o(1).}        \tag{2}
\]
  特别 A=X 容许原始任意重排，系数 \(8e^\gamma<14.25\) 代替 [A §1](critical.md) 的 37.29。两处隐常数均与选择方案无关。

**自然序代入。** A=1（包括升、降序），\(\beta=.305,z=10^8\)，\(V(z)^{-1}<32.9,\ I_\beta<.824,\ \Delta<1.501\cdot10^{-7}\)。若 \(S\le10^{-6}X/L\)，则
\[
 \limsup D/H\le\frac{8\cdot32.9}{.305\cdot1.32}
 (10^{-6}+\sqrt{.824\cdot10^{-6}\cdot1.501\cdot10^{-7}})<.000884.
\]
用 [R95r-C §5](../../round95/repository/permutation.md) 的同一方向输入，删后真 \(N_{.305,h}\)（素或粗半素且平移后为素）仍有 \(\liminf(N_{.305,h}-D)/H>.0000525\)。与 E 的区别是 R 不能再取 H 的固定比例；只可择一，不重复相加。

## 2. 同一权的二次均值

按 A §3 在每 m 带内取固定小相对宽度 \(\eta>0\)，写一盒为 \(M<m\le(1+\eta)M,\ Q=X/M\)，只在 \((1+\eta)M\le Q\) 的盒留共同核心 \(Q<q\le 2Q/(1+\eta)\)。端盒可以向外补齐，非实际行取空选择。A 的双根筛说明所有舍弃部分共 \(O_\beta(\eta H)+o_\eta(H)\) 命中。以下 \(\mathbb E_m\) 对盒内素 m 均匀，\(\mathbb E_*\) 对各素处的 m 单位类独立均匀。用 (1) 时 z 固定；用 (2) 时取
\[
 z=\max(20,\lceil(2+\log A)(1+b_A)^3\rceil),
 \qquad \Delta=\exp((15+\log A)/z)-1=O(b_A^{-3}).
\]

**较大素的平方。** 固定小 \(0<\epsilon<1/32\)，令 \(B=M^{1/8-\epsilon},w=M^\xi\)，其中 \(0<\xi<1/8-\epsilon\) 稍后取得足够小。只在 \(w<p\le B\) 使用 Selberg 平方。置 \(I_p(q)=1_{p\mid mq+h},\ g_p=1/(p-1)\)，
\[
 U(q)=\Big(H_B^{-1}\sum_{a\le B}^{\flat}
       \prod_{p\mid a}\frac{g_p-I_p(q)}{1-g_p}\Big)^2,\qquad
 H_B=\sum_{a\le B}^{\flat}\prod_{p\mid a}\frac1{p-2}.
\]
上标限平方自由及素因子在此范围内。正交给 \(\mu_U=\mathbb E_*U=1/H_B\)。精确上界来自
\[
 H_B\ge\sum_{\substack{n\le B\\P^-(n)>w}}1/n
       \ge V(w)\sum_{n\le B}1/n.
\]
前式把同根基 n 归到 a，因 \(\prod_{p\mid a}1/(p-1)\le\prod_{p\mid a}1/(p-2)\)；后式按每个 n 的 w-光滑部切分，再将该部放全。这里 \(P^-(1)=+\infty\)。又 \(1\le H_B\le\prod_{w<p\le B}(1-g_p)^{-1}=O_\xi(1)\)。

高段 \(\mathbb E_* U^2=O_\xi(1)\)。确实，展开四次和，在各 p 的四个归属中至多 15 种非空型，局部绝对矩都是 \(O(1/p)\)，故不管截点仍由 \(\exp(O(\sum_{w<p\le B}1/p))\ll_\xi1\) 控制。当 \(q\ne q'\)，
\[
 \mathbb E_* U(q)U(q')=\mu_U^2(1+O_\xi(L^{-20})).
\]
将两份的局部联合律逐 p 换成独立律，非同涉项不变，同涉差 \(O(g_p^2+g_p1_{p\mid q-q'})\)（\(I_p^r=I_p\) 对 \(r>0\)），其余乘数仍由前一绝对积控制。所列差之和 \(\ll(1+L)/w\)，固定 \(\xi>0\) 足够。

**较小素的分带。** 对 \(z<p\le w\) 从大到小贪心切带，每带使 \(\sum g_p\le1/8\) 而再添下一素就超出。除末带外，每带和 \(\ge1/16\)。记第 i 带（从 i=0 起）上端为 \(w_i\)，则 \(\log w_i\ll e^{-i/16}\log w\)，由 \(\sum_{p\le u,\ p>2}1/(p-1)=\log\log u+O(1)\) 即得，常数绝对。令 \(N_i=\sum_{p\ {\rm in}\ i} I_p,\ k_i=2(r+i)\)，置
\[
 V_i(q)=\sum_{a=0}^{k_i}(-1)^a\binom{N_i(q)}a,\quad
 V_*(q)=\prod_i V_i(q),\quad \mu_i=\mathbb E_*V_i,\quad\mu_*=\prod_i\mu_i .
\]
先取固定整数 r 足够大。每带 \(\mu_i\ge\prod(1-g_p)\ge7/8\)，误差至多 \((1/8)^{k_i+1}/(k_i+1)!\)。和 A §2 一样，由偶截断非负、下一项及平方尾 \(\sum_{a>k_i}(4/8)^a/a!\)，有
\[
 \mu_*\le(1+\epsilon)\prod_{z<p\le w}(1-g_p),\qquad
 \mathbb E_* V_*^2\ll\mu_*.
\]
全部低段单份的模数至多 \(\prod_i w_i^{k_i}\le w^{C_r}\)，其中 \(C_r\) 固定。

不同 q 的两份截断权按 A §2 局部比较。第 i 带相对于 \(\mu_i^2\) 的偏差至多
\[
 \frac{\exp(3/8)}{(7/8)^2}\sum_{p\ {\rm in}\ i}
   (g_p^2+g_p1_{p\mid q-q'})\le2\sum_{p\ {\rm in}\ i}(g_p^2+g_p1_{p\mid q-q'}).
\]
因此取 \(a=|q-q'|\) 及
\[
 Z(a)=\exp\left(\frac{2}{z-1}+2\sum_{p>z,\ p\mid a}\frac1{p-1}\right),
\]
有 \(\mathbb E_*V_*(q)V_*(q')\le\mu_*^2 Z(a)\)，因 \(\sum_{p>z}g_p^2\le1/(z-1)\)。

**回到真实 m。** 置 \(Y(q)=U(q)V_*(q)\ge1_{\mathbb P}(mq+h)\)（若命中则各因子为 1），\(\mu=\mu_U\mu_*\)。因 \(1-g_p\le1-1/p\)，
\[
 \mu\le(1+\epsilon)/(V(z)\log B)\le
 \mu_0:=\frac{(1+2\epsilon)}{\beta(1/8-\epsilon)V(z)L}.
\]
取 \(\xi\) 使 \(2\xi C_r<\epsilon\)，两份展开的模数 \(\le B^4w^{2C_r}\le M^{1/2-3\epsilon}\)。每模精确局部条件取展开后至多固定除数幂个单位类、系数至多固定除数幂（常数幂按素计，由平方内的至多四个位置选择及 \(g_p/(1-g_p)\) 有界）。由 A §2 的加权 BV，单份和双份期望由 \(\mathbb E_*\) 换回 \(\mathbb E_m\) 的误差各为 \(O_{\epsilon,\xi,\eta}(L^{-20})\)，逐 q 对一致。于是
\[
 \mathbb E_m(Y(q)-\mu)^2\ll_{\xi}\mu+O_{\epsilon,\xi,\eta}(L^{-20}),\qquad
 \mathbb E_m(Y(q)-\mu)(Y(q')-\mu)
 \le \mu^2(Z(a)-1)+O_{\epsilon,\xi,\eta}(L^{-10}).                    \tag{3}
\]
最后一步用 \(\sum_{p\le2X}1/(p-1)=\log L+O(1)\) 控 \(Z(a)\ll L^2\)。只需协方差的上侧。

## 3. 变差与平均分桶

**差的矩。** 记 \(P=Q/\log Q\)，对 \((Q,2Q]\) 内全部素对 \(q<q'\) 和任意 \(T>0\)，有
\[
 \sum_{a=q'-q\le T} Z(a)^z\le 8 e^{10} P T/\log Q.                    \tag{4}
\]
用 E (7)，只数偶差；展开素乘数时先按指示 \(1_{p\mid a}\) 取非负余，合并 \(\mathfrak S\)。与 E §3 相同，常数上包正是
\[
 (8+o(1))e^{2z/(z-1)}
 \prod_{p>z}\left(1+\frac{e^{2z/(p-1)}-1}{p-1}\right).
\]
由 \(e^{2u}-1\le(e^2-1)u,\ 0\le u\le1\) 和 \(\sum_{p>z}1/(p-1)^2\le1/(z-1)\)，常数的指数至多 \((1+e^2)z/(z-1)<9\)。E (7) 的误差在乘非负差权**之前**已对每个 a 一致，故此处 z 可动。

在核心名次距离不超过 k 的素对上，用 \(w'=1+a/(2A(z-2)k\log Q)\)。E (3) 给 \(\sum w'\le (1+1/(z-2)+o(1))Pk\)。补到 \((1+o(1))Pk\) 项（PNT 的上包，不对 k 设限制），缺项填 \(Z=w'=1\)。由 (4) 对权 \(w'^{1-z}\) 积分得
\(\sum Z^z w'^{1-z}\le(16e^{10}A+1+o(1))Pk\)。
Hölder 给
\[
 \sum_{\mathcal P(k)}(Z(a)-1)\le(1+o(1))\Delta Pk .                    \tag{5}
\]
的确，若 \(N\ge Pk\) 是补齐长度，则上述和除以 N 后不超过
\((1+1/(z-2))^{1-1/z}(16e^{10}A+2)^{1/z}-1\le\Delta\)，由 \((1+1/(z-2))^{z-1}(16e^{10}A+2)<e^{15}A\)。因此即使 \(\Delta\to0\)，也只需 PNT 相对余项。

**分桶与选择。** 取 \(K=\lceil f L/b_A\rceil,\ f\to\infty,\ f\le L,\ fR=o(H)\)。按共同核心次序每 K 位分桶，起点对 K 取均匀随机余类。两端残桶直接删去，损失总数至多 \(2K\sqrt{2X}=o(H)\)。对每行把碰到所选段的完整桶全取；限制序列不会增加段数，故总取位量 \(S'\le S+2KR\)。在各桶 J 记 \(G_J=\sum_{q\in J}(Y(q)-\mu)\)。

平均起点后，相距 i 位的两个位置同属一完整桶的概率至多 \((1-i/K)_+\)。由 (3)、(5)，对每盒有
\[
 \mathbb E_{\rm start}\sum_{J}\mathbb E_m |G_J|^2/K
 \le(1+o(1))P\big(O_\xi(\mu_0/K)+\mu_0^2\Delta+O_{\epsilon,\xi,\eta}(L^{-10})\big).
\]
这里无序对的和要乘 2 再除 K，而
\(\sum_{i<K}(1-i/K)\sum_{\operatorname{gap}=i}(Z-1)
 =K^{-1}\sum_{k<K}\sum_{\mathcal P(k)}(Z-1)\le(1+o(1))\Delta PK/2\)。
协方差先取 (3) 右侧非负上包再平均，不以选择依赖起点为独立性。每盒固定一个不高于均值的起点。

记 \(P_*=\sum_{\rm box}\#\{m\text{ 在盒内}\}P\le (I_\beta+O_\beta(\eta)+o(1))X/L\)，由素数倒数和分部。对所选的 (m,J) 用 Cauchy，再把平方放全，得到
\[
 D\le O_\beta(\eta H)+o_\eta(H)+\mu_0 S'
 +\sqrt{(1+o(1)) S'P_*
         \{O_\xi(\mu_0/K)+\mu_0^2\Delta+O_{\epsilon,\xi,\eta}(L^{-10})\}}.
\]
因 \(V(z)^{-1}=O(b_A)\)，\(S'=S+o(X/(L b_A))\)，第一平方误归一后为 \(O_\xi(1/\sqrt f)\)。A 固定时 \(t=O_\beta(1)\) 自动，由此先令 X 趋无穷，再令 \(\eta,\epsilon\downarrow0\) 得 (1)。A 增长时 \(\log z\sim b_A,\ V(z)^{-1}\sim e^\gamma b_A\)，交叉项归一后为 \(O(\sqrt{b_A\Delta})=o(1)\)，得 (2)。

## 4. 对固定差问题的停损检验

自然序剩余的 .0000525 仍可由未删位置上的真半素全部承担。E §4 的反向构造虽需假设真半素总量 \(\gg H\)，但若同一窗真双素量 \(<.0004H\)，该假设由已有 .305 并集下界自动满足。没有真实地约束未删部分的另一项估计时，再次优化上述常数只会改善允许的擦除量，不会把有号门推到正侧。因此不从此处给 W 或 \(\Sigma\) 记新扣款。

复核：py -3 -B linear96.py。\(V(10^8)^{-1}\) 用分段素数筛与逐项定点上舍，不以浮点数推门。
