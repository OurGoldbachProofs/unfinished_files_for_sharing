# B53｜同一个 \(s\) 上，两枚长素的第一次色散断点

**本地研究题，未解。** 沿 [B37 I](../batch37/window.md)、[B52 §§2,4](../batch52/unmarked-ledger.md) 的固定差 \(+2\)、\(L=\log X,\ H=\mathfrak S_2X/L^2\) 和原权。以下只选一盒，先证两侧边际，再算两侧合并时不能丢的局部主项和一次 Schwarz 的实际对角价。不声明已估 B52 的双真素余项。

### 原样本与变余类

记 \(\mathcal P_a=(X^a,X^{a+10^{-6}}]\cap\mathbb P\)。取 \(p,p',u,r'\) 分别在 \(\mathcal P_{.159},\mathcal P_{.1598},\mathcal P_{.299},\mathcal P_{.0159}\)，取真素 \(.90r'<r\le .91r'\)、\(r\equiv r'\pmod3\)，且
\(s\in I_{r'}=(1.3X/r',1.4X/r']\)。两原 \(X\)-窗及星边自动满足。写 \(\lambda=(p,u,r,r')\)，\(K=r'pu,\ \Delta=r-r'\)，\(s(v)=(puv+2)/r,\ t=r's(v)-2\)。两侧保留 \(P(v)\) 和 \(t=p'q'\) 的真两素测试。允许的 \(v\) 在一个模 \(6r\) 的单位类上（\(v\) 奇、\(puv\equiv2\bmod3\)、\(puv\equiv-2\bmod r\)），且 \(s(v)\in I_{r'}\)，记这条格为 \(\mathcal L_\lambda\)。这与
\[
                    t\equiv5\pmod6,\qquad rt\equiv-2\Delta\pmod K             \tag{1}
\]
一一对应，逆变换 \(v=(rt+2\Delta)/K\)。因 \(0<|\Delta|<r'\) 且 \(p,u>r'\)，式 (1) 是模 \(6K\) 的一个单位类。没有独立抽第二个 \(s\)。

设 \(\nu_r=2\log r/\log(2X+2)\)，\(w_\lambda=\alpha_p\nu_r\nu_{r'}\)（\(\alpha\) 沿 B37）。记 \(\langle F\rangle=\sum_\lambda w_\lambda\sum_{v\in\mathcal L_\lambda}s(v)F_\lambda(v)\)，并定义
\[
 B_\lambda(v)=\sum_{p'\in\mathcal P_{.1598},\ p'\mid t}\alpha_{p'}P(t/p'),\quad
 a_\lambda(v)=\frac{6K}{\phi(6K)}\sum_{p'\in\mathcal P_{.1598}}\frac{\alpha_{p'}}{p'\log(t/p')},\quad
 \rho_\lambda(v)=\frac{6r}{\phi(6r)\log v},\quad M_0=\langle\rho a\rangle .
\]
\(P\) 恒为真素指示。两个已证边际为 \(\langle(P-\rho)a\rangle=o(H^2)\) 和 \(\langle\rho(B-a)\rangle=o(H^2)\)。前者在长度 \(X/(pu)\) 用最大 BV 平均 \(6r\)；后者用 [B45 §2](../batch45/product.zh.md#2-可变余类的真卷积大筛) 合真 \(p'q'\)，在 \(t\asymp X\)、最大模 \(6K<X^{.475}\) 用两乘法大筛。给定 \(r\)，\(6K\) 的三个素区间分离，恢复 \(p,u,r'\) 唯一；真 \(p',q'\) 全为模的单位。小导子先固 \(p'\) 后对 \(q'\) 用 SW，大导子取最大端点后价 \(\ll L^C(D_0\sqrt X+X/\sqrt{P_0'}+X/D_0)\)，其中 \(D_0\le X^{.475},\,P_0'\ge X^{.1598}/2\)。固定真 \(p'\) 用 PNT 复原主项，\(dt=(K/r)\,dv\)，得到 \(a\) 而非一个新的素数密度。各二分盒的误差先按变余类和动端点取绝对值，加入 \(s\) 与光滑权只付 \(O(X/R)\) 的全变差、再求一枚 \(r\) 或 \(r'\asymp R\)；所有误差可任意省对数。格到积分的端点 \(O(1)\) 总价 \(O(X^{1.474+o(1)})\)。

### 验收目标：不能令中心积趋零

设 \(M_*\) 是 B52 (3) 仅限本盒的原积分。 [B37 (9)](../batch37/window.md#4-the-log-cutoff-in-the-original-model-cannot-be-neglected) 在本盒 \(3\mid\Delta\) 的因子为 \((3/2)\sum_{(f,6)=1,\,\mu^2(f)=1}h_f(\Delta)\)。固定 \(r',p,u,p',s\) 后，在原 \(r\) 窗用 SW 平均模 \(3f\)，\(f\le L^{12}\)：\(\mathbb E[h_\ell]=(\ell-1)^{-3}\)。更长 \(f\) 按非零差的 \(\sum_r|h_f(r-r')|\ll R\tau(f)/\phi(f)^2\) 付；\(r/\phi(6r)\cdot6K/\phi(6K)=3/2+O(X^{-.0158})\)。故
\[
 M_*=G M_0+o(H^2),\qquad G=\prod_{\ell\ge5\ {\rm prime}}\left(1+\frac1{(\ell-1)^3}\right)>1+\frac1{64},
 \qquad M_0\asymp X^2/L^3 .
\]
B52 的短比较 \(J_E\) 保持同一箱（仅截真 \(p,u,r\) 窗和原长系数的 \(r'\) 相对端点）。因此本盒的未付有号量等于
\[
 \boxed{\quad \langle(P-\rho)(B-a)\rangle-(G-1)M_0 +o(H^2).\quad}               \tag{2}
\]
**过线：** 证明盒内 (2) 为 \(o(H^2)\)，或给所需方向的 \(\liminf (2)/H^2\ge0\)（只付本盒的一侧）。不能删显式的正修正 \((G-1)M_0\gg LH^2\)。此处证明的是局部主项的差，不断言真实两素中心积已经等于它；也不替剩余窗、B36 全式或孪生结论付款。

### 量化停点：先取绝对值、再留第三轴不够

逐 \(q'\) 的原类模指数已经是 \(.4739+O(10^{-5})\)，而 \(q'\) 半级是 \(.4201+O(10^{-5})\)。[Maynard III 定理 1.2](https://arxiv.org/html/2006.08250v1#S1.Thmtheorem2) 的真素变类强误差用 \(1/2+\delta,\ \delta<.001\)，仍不够。把 \(p'\) 合进去确如上文付了右边际，但剩下的长权是 \(P((rt+2\Delta)/K)\)，随短轴和模一起变；不能引作固定的卷积系数。对这个权直接 Schwarz 也有实价：给定 \((\lambda,v)\)，\(B\) 至多一项非零（两真素带不交），其非零值有固定正下界，且 \(\rho,a\asymp1/L\)。因此 \((B-a)^2\gg B\) 在命中点，\((P-\rho)^2\gg P\) 在真素点。上述两条边际估计也可不加光滑测试使用，给 \(\langle P\rangle,\langle B\rangle\asymp X^2/L^2\)：对每二分 \(R\) 两个真 \(r\) 轴各 \(\asymp R/L\)，格长 \(\asymp X/(puR)\)、\(s\asymp X/R\)，再以两条素数调和和及 \(\asymp L\) 个完整 \(R\) 档求和。同理 \(\langle1\rangle\asymp X^2/L\)。故这一步的**实际 Schwarz 右端**至少为 \(cX^2/L^2\asymp L^2H^2\)，与目标相差两个 log，不是说真实有号左端有这个下界。若先让 \(r'\) 也自由再平方，非对角立即带两枚真实右素及 \(r_2'(p_1'q_1'+2)=r_1'(p_2'q_2'+2)\)；这是尚未付款的联合项，不由两侧边际给出。

在同盒把 \(\log_X e=.170+O(10^{-6})\) 的真素 \(e\) 留作长除数，\(v=ej\) 的真 \(j\) 指数约 .372；三个因子 \(u,e,j\) 都超过 \(D=X^{.165}\)，不误命中 B41 的宽标。这些是原窗可实现的首行（固定 \(p,u,e,r'\)，对 \(j\) 在模 \(6r\) 用 BV）；不声称逐行同时有真 \(q'\)。二者均大于 \(E=X^{.10}\)，故 \(T_E(v)=1\) 而 \(P(v)=0\)。左固定类模 \(pue\) 是 .628，右合积模 \(6Ke\) 是 .6439；B45 高导子项 \(Q\sqrt X\) 在右为 \(X^{1.1439+O(10^{-5})}\)，不再能给 \(XL^{-A}\)。在左，[Fouvry (C.4)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4) 第一、三式对任何两槽均迫 \(\theta\le .6-\nu/2\le .59206\)（短 \(r\) 指数 \(\nu=.0159+o(1)+O(10^{-6})\)）；换 \(e\) 为 \(j\) 的左模还升至约 .830。右边择一个 \(|a|\le X^C\) 的固定类也不能覆盖原素带：固定 \(r,r'\) 时每个相应的 \(u\) 都要除非零整数 \(ra+2\Delta\)，只有 \(O_C(1)\) 个，[Pascadi 定理 1.3](https://arxiv.org/html/2505.00653v2) 的固定余类不能照搬。这里的否决范围仅为这些直接变类/两槽与一次 Schwarz。新的同 \(s\) 有号色散若能达到 (2)，才可过线。

[有限参数脚本](moving_pair_check.py) 只复核变类、.628/.6439 及两种整数记录，不充当双素渐近。
