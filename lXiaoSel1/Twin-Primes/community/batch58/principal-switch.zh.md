# B58｜同一素分母带：主角色把变类还原为固定类

**唯一验收项。** 仍用 [B53 的原盒](../batch53/moving-pair.zh.md#原样本与变余类)（固定 \(+2\)）、[B56](../batch56/half-spectrum.zh.md#2-先付款的左大导子以及右碰短标签的真局部核) 的真实 \(w_\lambda,S_\lambda,D_{0,\lambda},D_1\)，及 [B57](../batch57/zero-density.zh.md) **同一批**素分母 \(\Theta<\ell\le2\Theta,\ \Theta=X^{.0262}\)。设 \(B=pu,\ K=r'B,\ \Delta=r-r',\ C=-2\Delta/r\bmod\ell,\ \tau_\lambda=t\bmod K,\ H=\mathfrak S_2X/(\log X)^2\)。B57 只付左底模低、右底模全本原、\(\xi,\chi\ne1,\xi\chi\ne1\) 的原式 (8)。在其它很短的角色退化分支已拆出后，第一笔未付可以取左辅助主、右辅助非主、右底模全本原：
\[
\mathcal E_{1,*}=
 \sum_{\lambda,\ell}
 \frac{w_\lambda D_{0,\lambda}(1)}{r'S_\lambda\phi(r)\phi(K)}
 \frac{\ell}{(\ell-1)^2}
 \sum_{\eta\bmod K}^{*}\sum_{\chi\bmod\ell,\,\chi\ne1}
 \bar\eta(\tau_\lambda)D_1(\eta\chi)J_\ell(1,\chi;C).               \tag{1}
\]
这里 \(D_{0,\lambda}(1)\) 仍是真 \(v\) 素数的原带权和；\(D_1\) 保真 \(p'q'\)。未付时的直接首矩指数为 \(1.5+.473903+.0262=2.000103\)，连 \(o(H^2)\) 也不给。**本稿证明 (1) 为 \(O_A(X^2 L^{-A})\)，\(A\) 任意固定。** 不扩大频率范围，不放宽任何素性要求，也不把行 \(s\) 改抽两次。

## 1. 精确折回同一行

\(\ell>r'\) 保证 \(C\ne0\)。在单位上角色正交给 \(J_\ell(1,\chi;C)=-\bar\chi(C)\)。先将 \(\eta^{*}\) 补成全角色，最后减掉非满底模。此差已由 B56 §3 的**证明计算**支付：\(\chi\ne1\) 时右实导子的底部 \(\le X^{.458002}\)，辅助活跃积为 \(\ell\)。同一计算在这批 \(\ell\) 的三项指数为 \(1.997302,1.9332,1.9869\)；左首矩 (2) 的截导子条件仍有余。这里不用 B56 的全范围结论越过其半级门。

全 \(\eta\) 和先给 \(\phi(K)1_{t\equiv\tau_\lambda(K)}\)，\(\chi\ne1\) 再给 \((\ell-1)1_{t\equiv C(\ell)}-1\)。原右 \(F_X(t)\) 支撑始终为 \(t=p'q'\in(1.3X-2,1.4X-2]\)，\(t\equiv5(6)\)；每个因子均与 \(K\ell\) 互素（素带分离）。在这个实际支撑上
\[
rt+2\Delta=r'(rs-2),\qquad s=(t+2)/r'.
\]
因此条件 \(t\equiv\tau_\lambda\bmod r'\) 正是 \(s\) 整数；\(t\equiv5(6)\) 等价于它在这里满足 \(s\equiv(r')^{-1}\bmod6\)。其余分量给 \(rs\equiv2\bmod B\)，另选 \(t\equiv C(\ell)\) 则再给 \(rs\equiv2(\ell)\)。定义
\[
   \mathcal T_M(r)=
     \sum_{\substack{s\in I_{r'},\, r's\equiv1(6)\\ rs\equiv2(M)}}sF_X(r's-2),
   \qquad I_{r'}=(1.3X/r',1.4X/r'].
\]
**充全角色后的** (1) 精确是
\[
 -\sum_{\lambda,\ell}
 w_\lambda\frac{\ell}{\ell-1}
 \frac{D_{0,\lambda}(1)}{\phi(r)S_\lambda}
 \left(\mathcal T_{B\ell}(r)-\frac{\mathcal T_B(r)}{\ell-1}\right).       \tag{2}
\]
在这一步才对 \(t\) 换变量，权 \((t+2)/r'\) 恰为原 \(s\)。与 B57 (2) 不同，**没有**剩下移位乘法扭 \(\bar\xi(t-C)\)。

## 2. 左零角色只做固定模素数定理，不改真右腿

原 \(v\) 在固定模6的一类求 \(D_{0,\lambda}(1)\)，在 \(v\asymp X/B\) 用 SW（固定模6）、原权 \(s(v)=(Bv+2)/r\) 分部。由 \(dv=(r/B)\,ds\)，及原整格
\[
 S_\lambda=\frac{1}{6B}\int_{I_{r'}}s\,ds+O(X/r'),
\quad
 \frac{D_{0,\lambda}(1)}{\phi(r)S_\lambda}
 =\frac{3r}{r-1}
   \frac{\int_{I_{r'}}s\big/\log((rs-2)/B)\,ds}{\int_{I_{r'}}s\,ds}
   +O_A(L^{-A}).                                                     \tag{3}
\]
左积分只代替这一已合回的真素边际。格首项的相对误差 \(O(K/X)\) 已吸收。**合角色后才使用** (3) 的点态对数误差：每个 \(r'\asymp R_0\) 档，原两项绝对和至多
\[
 \ll R_0^2\frac{X}{R_0}
 \sum_{p,u,\ell}\!
    \left(\frac{X}{R_0 B\ell}+1+\frac{X/(R_0B)+1}{\ell-1}\right)
 \ll X^2 L^C.
\]
这里 \(\#\{p,u,\ell\}\ll X^{.484202+o(1)}\)，边界 \(XR_0X^{.484202+o(1)}\) 省幂；正幂标签的谐和和最多对数。绝不把 \(O_A(L^{-A})\) 乘右超半级大筛的 \(X^{2.000103}\)。

为保 Fouvry 的权可分，置 \(Y_B=L-\log B\gg L\)。在此原矩形上
\[
 \log((rs-2)/B)=Y_B+\log(r/r')+\log(r's/X)+O(X^{-1}).
\]
对 \(Y_B^{-1}\) 展到固定阶 \(J\) 后，(3) 主式由常数个
\[
   \frac{3r}{r-1}\,(\log(r/r'))^i\,\frac{(-1)^j\binom ji\Gamma_{j-i}}{Y_B^{j+1}},
 \qquad
 \Gamma_k=\frac{\int_{1.3}^{1.4} z(\log z)^k\,dz}{\int_{1.3}^{1.4}z\,dz},
 \quad 0\le i\le j\le J
\]
组成，余 \(O_J(L^{-J-2})\)。\(\nu_r\) 与前两个 \(r\)-因子同进短轴，\(\alpha_p/Y_B^{j+1}\) 可同进 \(B=pu\) 一个槽（分带使这一拆法唯一），\(\nu_{r'}\) 留外；不是先抹掉左素权。扩展到两个 \(r\bmod3\) 单位类时，使用这个同一公式扩展系数。对 \(s\equiv(r')^{-1}(6)\)、\(3\nmid M\)，原 \(r\equiv r'\bmod3\) 恰由
\[
 1_{r\equiv r'(3)}\mathcal T_M(r)=\mathcal T_M(r)-\mathcal T_{3M}(r)     \tag{4}
\]
实现。于是短 \(r\) 保**全**真素的 SW，不送一个预限模三的短序列进定理。

## 3. 原文 (C.4) 及不重复的主项

用 [Fouvry 1987, p.619, (1.3), (1.4), (C.4)](https://www.numdam.org/item/10.24033/asens.1547.pdf#page=4)（同 [B51 §1](../batch51/bilinear-residual.md#1-the-published-signed-theorem-fits-the-full-range) 的刊本接口）。记短数据尺度 \(N\)，长数据尺度 \(T_0\)，\(x_{\rm F}=4NT_0\)，两独立模槽尺度 \(R_m,S_m\)。该式给在固定非零小类 \(a=2\) 上**按双线权先有号求和**的误差 \(O_A(x_{\rm F}L^{-A})\)；中心是原 \((rs,M)=1\) 总量除以 \(\phi(M)\)。所需三界为 \(R_m^2 S_m,\ N^{5/2}R_m S_m^{5/2},\ N^{5/4}R_m^{3/2}S_m^2\le x_{\rm F}^{1-\epsilon}\)。本处 \(N\asymp R_0,\ T_0\asymp X/R_0\)；取 \(\epsilon=.001\)，分槽 \(R_m\) 为 \(pu\)，\(S_m\) 为 \(\ell\) 或 \(3\ell\)，基线槽为 \(1\) 或 \(3\)。最大指数分别为 \(.942204,.5632545,.75927925\)（二分常数由余量吸收）。

短权 \(1_{\mathbb P}(r)\nu_r\,3r/(r-1)(\log(r/r'))^i\) 只剪当初的 \((.90r',.91r']\)，在每档总变差有界；(1.3) 的对数小模按素 SW 分部，大模用 \(N/k+1+N/\phi(k)\)；附加互素 \(d\) 至多再删 \(\omega(d)\) 个真素，纳入除数权。长权为 \(1_{s\in I_{r'},\,r's\equiv1(6)}(r's/X)F_X(r's-2)\)，有界，**两枚右真素、原 \(p'\) 权和同一个 \(s\) 都留在其中**。实际 \(r,s\) 两区间均直接装入实 dyad，\(x_{\rm F}\asymp X\)，不用把变端点套作逐模一致。乘回 \(X/r'\) 后再求 \(r'\)，模槽及数据分档只损对数。基线的 \(\sum_\ell\ell/(\ell-1)^2=O(1)\)，也不失价。星号由 B53 原相对窗自动满足，短 r 未经再抽样。

对 \(\mathcal T_M\) 的左单位主项逐 \(r\) 写出，\(r\) 总不除 \(3B\ell\)，长列都在 \(3\) 的单位上，故 (4) 两主项相差一半；保持这一个 \(1/2\)。令 \(\mathcal L_M(r)\) 代表 \(\mathcal T_M\) 的左单位主项，则
\[
 (\mathcal L_{B\ell}-\mathcal L_{3B\ell})
   -\frac{\mathcal L_B-\mathcal L_{3B}}{\ell-1}
 =-\frac{1}{2\phi(B)(\ell-1)}
     \sum_{\substack{s\in I_{r'},\ r's\equiv1(6)\\(s,B)=1,\ \ell\mid s}}
                         sF_X(r's-2).                               \tag{5}
\]
这是一笔真实 \(s\) 支撑的互素尾，而不是第二份局部密度。逐档仅用 \(F_X=O(1)\) 与整数倍数价 \(O(X/(R_0\ell)+1)\)，总付 \(L^C(X^2/\Theta+XR_0)\)，两项均 \(O_A(X^2L^{-A})\)。这证明 (1)，没以普通 \(t\) 替换原采样。

## 4. 验收合账：只拼原来这批分母的一次增量

- 左底高项沿 B56 §2 的平方证明（原左导子 \(R_0\ell\)，\(\ell\ne r,r'\)）仍给 \(X^{2+o(1)}(1/R_0+R_0 X^{2(.0262)}/\sqrt V+X^{.0262}/V^{1/6})\)，\(V\gg X^{.541998}\)，与对侧 Bessel 即省幂。右底非满且右 \(\ell\) 活跃按 §1 付。
- 右辅助主 \(\chi=1\) 时，左非主核 \(\ll1/\ell\)，左首矩按 B56 (2) 求整批；左也主则核 \(-1/(\ell-1)^2\)，先绝对求 \(\ell\) 也同得 \(1/\Theta\)。右只用 (3) 在 \(k\mid K\)，遗漏标签谐和收、\(k=1\) 直选 \(D_1(1)\ll X^2\)，故 \(O(X^2L^C/\Theta)\)。
- 左右非主而 \(\chi=\bar\xi\) 时 \(J=-1\)。先固定 \((\ell,\xi)\) 才在原 \(K\) 用 B56 (3) 的带外扭，把 \(\bar\xi\) 分别乘两枚真右素；绝对求左逐角色最大首矩，B56 (2) 在 \(\Theta\) 仍给 \(\sum_\ell\mathcal A_V(\ell)\ll VL^C\)。归一后多 \(1/\Theta\)，不付 \(\ell\) 枚独立扭的粗价。此步与 B57 的 \(\xi\chi\ne1\) 互斥。
- 原 (8) 的 \(O(X^{1.999203+o(1)})\) 只从 B57 引用一次；新写的是其补项 (1)。以上连同 (1) 穷尽该带角色。按 B54 §1 的有限格 Gram，在已付并组以外添**同一带所有既约分子**的正交增量 \(\Pi_{\rm same}\)；\(N_\lambda\gg X^{.5260}\)、最大分母 \(O(X^{.0262})\)，误差 \(O(X^{2(.0262)-.5260+o(1)})\) 的算子价足够。因此 \(\mathcal I(\Pi_{\rm same}P,\Pi_{\rm same}B)=o(H^2)\)。B57 本来没有单独减一个投影，故这次只减一次，不从 \(M_*\) 再扣主项。

**未解决范围与停点。** 只封 B57 原素分母带留下的口。精确未付仍是 [B53 的原盒](../batch53/moving-pair.zh.md#验收目标不能令中心积趋零) 在 \(\Pi_{\rm old}+\Pi_{\rm same}\) 的正交补上、两真腿同 \(s\) 的有号量，其中 \(\Pi_{\rm old}\) 由 B54–56 已付公共族组成；没有再取新频带。对非主 \(\xi\) 直接启动本法，角色合回留下 \(\bar\xi(t-C)\)，在左换元后是非可分的 \(\bar\xi(rs-2)\)（乘单位常数）；不能把增长导子扭过的短 \(r\) 填进 (1.3)。这只划明本次固定类桥的边界，不断言所有余项不能用其它工具，亦不推到 B36 总门或孪生正下界。
