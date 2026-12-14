# R86r · 全偏置的平方和与可见角色的条件选择

**纸证待独审。** 目标是删去真 \(LP,Lf'\) 的一类有号子和，不是给余项的数值上界。本稿先把 [R86 §2](../literature/slanted-order.md) 的单偏置换成**全偏置、无平均的平方和**，再允许在同一模 q、同一 \(\beta\) 内，按部分已知的两侧角色选不同的斜率与偏置。不是从一个偏置的界乘偏置个数；未删的密集项仍可保留范数 1。

## 1. 精确入口与区别

读本地 git 对象 QSSXHH/new-paper-drafts@dd2038c428226add4750f14f8ba83c4c72c4d658 的「新论文成稿/13_自动序列的Goldbach问题IV：两侧条件的陈氏定理/研究记录」。不运行仓库代码。仅借以下两个投影思路，后文结论非其原述。

* [prime_local_projections_in_short_chen_dispersion.tex](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/新论文成稿/13_自动序列的Goldbach问题IV：两侧条件的陈氏定理/研究记录/prime_local_projections_in_short_chen_dispersion.tex#L93-L159) blob 8efdd4392767cc9a4b48e65fefa2ccf5a739c82c。L45–76、93–123 的共享素因子为 \(p^{-1}J_\epsilon \operatorname{diag}(e_p(-ja))J_{\epsilon'}\)，\(J_0,J_1\) 分别为单位向量表中的主角色、非主角色投影。这里的 \(p^{-1}\) 来自长变量在全域求 Fourier 均值；**不能**当成本题单位群计数范数下的节省。L125–159 的单独活素 Gram 是 \(pJ_1\)，L163–189 还要用另一模 \(v=d'/g\) 作完整逆置换，不能在固定 q 白取该平均。可移植的是左右正交分块。
* [physical_prime_row_energy_in_chen_dispersion.tex](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/新论文成稿/13_自动序列的Goldbach问题IV：两侧条件的陈氏定理/研究记录/physical_prime_row_energy_in_chen_dispersion.tex#L137-L217) blob cc4d7b22d18cbe619b8b3a44af143427c4c15690。L26–59、137–158 以 22 个素因子的实际 CRT 行，得到物理近对角相对代价 \(\ll X^{o(1)}(K/U+jD/U)\)；L200–217 明留远差有号项。这里不沿用该上界，改在偏置平方和内分开对角与非对角。

实际用到的保范投影是 [R83 §2–3](../../round83/lead/conductors.md) 的局部特征基（主与非主同上述 \(J_0,J_1\)）；乘子用 [R84b 原核验](../../round84/repository/quotients-review.md) 中的 [Bourgain–Konyagin Theorem 2.1 (4)](https://www.numdam.org/item/10.1016/S1631-073X%2803%2900281-4.pdf#page=4)。没有把源稿估计视为 Lean 证明。

## 2. 局部无平均平方和

沿用 [独审中的归一化](slanted-review.md)。令 \(U=\mathbb F_p^\times,\ G=U^d,\ d\mid p-1,\ g=(p-1)/d\)，固定 \(0<\delta<1\)。设
\[
 d\le p^{1-\delta},\qquad
 \max\big((a,g),(b,g),(a-b,g)\big)\le p^{\delta/4}.
 \tag{1}
\]
只限三个 gcd，不取模逆元。对任意两向量 \(A,C\)（U 上计数范数），非零 \(j\bmod p\)，令
\[
 S_\psi=\mathbb E_{z\in G}\bar\psi(z)\sum_{v\in U}
 e_p(jv z^{-b}) A(v z^{a-b})\overline{C(v)},\qquad \psi\in\widehat G.
\]
在酉角色基下，\(S_\psi\) 正是保留 \((\chi^a\bar\xi^b)|_G=\psi\) 的完整加性分子配对（不重复数不同的 U 上延拓）。有
\[
 \sum_{\psi\in\widehat G}|S_\psi|^2
 \le\left\{ \frac{(a-b,g)}{g}
       +\left(\frac{(b,g)}g+p^{-\gamma}\right)^{1/2}\right\}
      \|A\|_2^2\|C\|_2^2,\qquad \gamma=\gamma(\delta/2)>0,
 \tag{2}
\]
对充分大的 p 一致。在 \(a=1,b=-1\) 时，含 \(\xi=\bar\chi\) 的直线与全部反向偏置同时受控。

**证明。** 在 G 上 Parseval 把左边变为不含 \(\psi\) 的上式内和模方对 z 的平均。展开后 \(v=v'\) 部分为
\(\sum_v |C(v)|^2\mathbb E_z |A(vz^{a-b})|^2\)，每个 \(v\) 上的均值至多 \((a-b,g)\|A\|^2/g\)。对 \(v\ne v'\)，令
\[
 (\mathcal T_yF)(v,v')=F(yv,yv'),\quad
 (\mathcal M_tF)(v,v')=e_p(j(v-v')t)F(v,v'),\quad
 \mathcal K=\mathbb E_z \mathcal M_{z^{-b}}\mathcal T_{z^{a-b}} .
\]
此域封闭，两算子酉。把 \(A\otimes\bar A,C\otimes\bar C\) 限于此域，范数分别至多 \(\|A\|^2,\|C\|^2\)，而
\[
 \mathcal K^*\mathcal K
 =\mathbb E_{w\in G}\left(\mathbb E_{z\in G}
   \mathcal M_{z^{-a}(w^{-b}-1)}\right)\mathcal T_{w^{a-b}}.
\]
坏 w 比例恰 \((b,g)/g\)。其余每一对坐标的频率 \(j(v-v')(w^{-b}-1)\ne0\)，像子群阶 \(\ge p^{\delta/2}\)，故内平均范数至多 \(p^{-\gamma}\)。取平方根得 (2)。若漏掉第三个 gcd，例如 \(a=b=1\)，取 \(A=C=\mathbf1_{\{v_0\}}\)，左边恒 1，故不能照搬单偏置条件。

等价地，若以任意复权 \(w_\psi\) 加总、\(\sum|w_\psi|^2\le1\)，则该局部矩阵的算子范数 \(\le p^{-c}\)（取某个 \(c=c(\delta)>0\)）。再加旧 R84 相对阶或 R86 固定个固定指数斜阶筛，只受 \(\tau(p-1)^{O(1)}=p^{o(1)}\) 损：对给定权，先作已估矩阵，再把附加的阶整除掩码写成左右酉平移的平均。若另要求两局部角色相等或都为主，则直接取对角或单点；因 \(|w_\psi|\le1\)，范数 \(\le1/(p-1)\)。

## 3. 可见角色条件化：不向所有可能的偏置付并集价

在 [R86](../literature/slanted-order.md) 的真分子行 \(q,\beta\) 上，按任意固定顺序排列 q 的 CRT 素幂。把 A 的角色名为 \(\chi\)（输入），C 的角色名为 \(\xi\)（输出）。指定一个位置 \(i\)，要求它是 \(p\parallel q,\ p>\exp(\ell^2)\)，其中 \(L=\log X,\ell=\log L\)。令
\[
 \theta=(\xi_{<i},\chi_{>i}).
\]
对每个 \(\theta\)，先保留两侧高导、R83 两个联合筛以及旧固定指数阶筛，取满足这个 \(\theta\) 的**所有**角色对，按第 i 处斜阶标签 \((\chi_i^a\bar\xi_i^b)|_G=\psi\) 分箱。记该箱的完整有号分子和为 \(B_{\theta,\psi}(a,b,d)\)，含角色系数与 Gauss 乘子。则
\[
 \sum_{\theta}\ \max_{(a,b,d)\ {\rm satisfying}\ (1)}
 \bigg(\sum_{\psi\in\widehat G}|B_{\theta,\psi}(a,b,d)|^2\bigg)^{1/2}
 \ \ll\ell^{O(1)}p^{-c}\|A\|_2\|C\|_2. \tag{3}
\]
若计算多个带不同导子切分的 G、U 腿，逐项用其能量后相加。可另作整体奇偶投影；混合奇商不得按单向消失。

先由有限维对偶，对每个 \(\theta\) 选最优三元组与 \(\ell^2\) 单位权，含补相位。用 R83 §2–3 在 \(s\mid m_0,t\mid k_0\) 上展开联合筛。固定 s,t 后，其余坐标均为单坐标矩阵。在首 i−1 个坐标从输入到输出逐个作用，余者未动；此时直和空间按 \(\theta\) 正交分块，在第 i 个坐标各用其所选的局部矩阵；最后作用其余坐标。每个输入输出对只有一条中间指标路径，故该乘积的矩阵元**恰等于**原乘积附所选权。中间的块对角范数只取最大，不乘 \(\#\theta\)，且没有按 \((\chi_i,\xi_i)\) 对逐个补相位。若 p 不受 s,t 约束，在此取 (2) 的省幂；若受约束，则取对角价。其余位置的范数积按照 R86 §3 计费：受约束取 \(1/(r-1)\)，未约束的合格 r 旧好掩码范数 \(\le1+r^{-c}\)，其他 \(\le1\)。以 \(2+2+4=8\) 付每个非空 s,t 选择，得 (3)。旧掩码固定后才取最优选择。

更一般地，**每个**合格位置可独立查当时的 \(\theta_i\)，设定满足 (1) 的局部权，取原乘积减去各处乘 \(1-w_{i,\psi_i}\) 后的乘积。含每处选一偏置、权为 1 时的真正并集。按有序矩阵乘积作一次望远镜差，受约束的局部因子此时至多 \(2/(p-1)\)，未约束旧减新至多 \(1+O(p^{-c})\)。相同估计总损至多 \(\ell^{O(1)} L e^{-c\ell^2}\)。这允许依赖之前的输出与之后的输入，但不允许各处同时查看整对角色，更不允许按单独的加性分子 u 改规则。由 R83 能量得到 \(o(X/L^A)\)（任固定 A）的加权总价，除 \(L^2\) 后为 \(o(H)\)。此处允许可测地依赖 \(q,\beta\) 与已经给定的真表。估计不是对任意多个偏置无缩放并集的界，更非全矩阵的省幂。

## 4. 重放

**py -3 -B offset_energy.py**（[代码](offset_energy.py) B4E09481，只调用本目录真表复核脚本）。\(X=2^{21},p=257,\beta=0\)，只取非主角色且相对阶 \(>64\)，无 \(\log X\) 权，与 [独立重放](slanted-review.md) 同。取 \(a=1,b=-1,d=1\)，把全部 256 个偏置的平方相加，除以两非主向量的平方范数之积，两个方向分别均为
\[
 436364952224897/135236618484645888 \simeq 0.00322667748657.
\]
独立角色格的第 k 箱与第 −k 箱共轭；全部乘积和对同时的指标单位倍乘不变，故未归一整数可用带素性证书的大素模无歧义恢复。另以 \(q=3\cdot5\cdot7=105\) 在 \(\mathbb F_{421}\) 中逐项核对 2304 份矩阵元：按 \(\xi_{\rm past}\) 与 \(\chi_{\rm future}\) 条件定扭，原减补集与逐对直接判断同为 1584 个入选位置，条目全同。这只是代数和有限数据测试，不是 X 处满足渐近阈值，更不在 W 或真实余项上另扣分。
