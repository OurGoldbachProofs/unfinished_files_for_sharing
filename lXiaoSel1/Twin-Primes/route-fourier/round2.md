# 固定 +2，第二轮：整组有理分子的消角与双大原始导数余项

接 round1.md。只用真素的指数和；不做半素数扣除。下面是纸面引理，不宣称首创，不是对孪生素数的证明。作者席 twin_red，模型/effort 以调度侧为准，未运行 Lean，无人类审定。

## 1. 结论和剩余目标

沿用 \(X,L,B=L^{256},S,\mathfrak M,\mathfrak m,\mathfrak S\)，取 \(\eta=1/200\)。
对 \(B<q\le X^{.48}\) 及每个既约分子 \(a\) 取弧
\[
 \alpha=a/q+\beta,\quad |\beta|\le q^\eta/X.
\]
这些弧与主弧一起两两不交：最小中心距至少 \(X^{-.96}\)，最大半宽量级至多 \(X^{-1+.0024}\)（充分大 \(X\)）。
按 \(q\le X^{.32}\) 与 \(q>X^{.32}\) 分别记弧并为 \(\mathcal A,\mathcal B\)，令 \(\mathcal C=\mathfrak m\setminus(\mathcal A\cup\mathcal B)\)。
在 \(\mathcal B\) 上把 \(S\) 按乘法特征展开（§2），只留下**原始导数**
\[
 d>H(q)=\min(X^{.16},X^{.98}/q^2)
\]
的项，所得和记 \(S_{>H}\)。这里导数指 Dirichlet character conductor，不是微分。
   
**纸面引理。** 固定移位 2，有
\[
 \int_{\mathcal A}|S|^2e(-2\alpha)d\alpha=o(X),\qquad
 \int_{\mathcal B}(|S|^2-|S_{>H}|^2)e(-2\alpha)d\alpha=o(X). \tag{5}
\]
两个估计在每个 \(q\) 的 \(\beta\) 区间内都允许插入模长至多 1、与 \(a\) **无关**的可测因子 \(v_q(\beta)\)。本证明不推出 \(\int_{\mathcal B}|S|^2=o(X)\)。
因此沿某无穷列若
\[
 \frac1X\left(\int_{\mathcal C}|S|^2\cos(4\pi\alpha)d\alpha+
 \int_{\mathcal B}|S_{>H}|^2\cos(4\pi\alpha)d\alpha\right)
 \ge -\mathfrak S+\epsilon,\quad\epsilon>0\text{ 固定},\tag{6}
\]
即可得无穷多对真孪生素数。这是**未付**的单侧条件。弧并体积 \(O(X^{-.0376})\)，非大部分频率；但体积小本身并不能处理有理尖峰。(5) 不允许用绝对值替代次弧矩，亦不要求全次弧 \(o(X)\)。

## 2. 固定相位的消角

令 \(\Psi(\chi;\beta)=\sum_{X<p\le2X}(\log p)\chi(p)e(p\beta)\)，
\(T_d=\sum_{\chi\bmod d}^{*}|\Psi(\chi;\beta)|\)，星号此处为原始特征，含 \(d=1\)。
因 \(p>q\)，诱导前后数值相同。定义
\(\tau_q(\xi;b)=\sum_{a\bmod q}^{*}\xi(a)e(ba/q)\)，星号此处为既约分子。于是
\[
 S(a/q+\beta)=\frac1{\phi(q)}
 \sum_{\chi\bmod q}\tau_q(\bar\chi;1)\chi(a)\Psi(\chi;\beta).
\]
对导数 \(d\mid q\)，以 \(\xi^*\) 记原始特征，则
\[
 \tau_q(\xi;b)=\sum_{c\mid q/d,\ (c,d)=1}
 \mu(c)\xi^*(c)\sum_{y\bmod q/c}\xi^*(y)e(by/(q/c)).
\]
内和仅当 \(r=q/(cd)\) 整除 \(b\) 时非零，绝对值至多 \(r\sqrt d\)：先拆成模 \(d\) 的提升，再用原始 Gauss 和（\(d=1\) 同样成立）。故
\(|\tau_q(\xi;1)|\le\sqrt d\) 且 \(|\tau_q(\xi;-2)|\le3\sqrt q\)，后者不要求 \(q\) 为奇数或平方自由。

令 \(U,V\) 为任意两组导数，\(S_U,S_V\) 为相应部分和，\(R_U(q)=\sum_{d\mid q,\ d\in U}\sqrt{d/q}\ T_d\)。先求整个既约分子和，再取绝对值。展开后因 \(\chi\bar\chi'\) 仍为模 \(q\) 特征，
\[
 |A_q(U,V)|:=\left|\sum_{a\bmod q}^* e(-2a/q) S_U(a/q+\beta)\overline{S_V(a/q+\beta)}\right|
 \ll L^2q^{-1/2}R_U(q)R_V(q). \tag{7}
\]
此处 \(q/\phi(q)\ll L\) 即足。若先逐个分子取绝对值，无法从此证明得到 \(q^{-1/2}\)。

对 \(Q<q\le2Q\) 任意子集，若 \(U,V\) 可随 \(q\) 变动但各自包含于统一集合 \(U',V'\)，则
\[
 \sum_{q\sim Q}R_U(q)R_V(q)\le
 2\!\!\sum_{d\in U',\ e\in V',\ d,e\le2Q}
 \frac{\sqrt{de}}{[d,e]}T_dT_e . \tag{8}
\]
理由：\([d,e]\) 表示最小公倍数，计至 \(2Q\) 的倍数不超过 \(2Q/[d,e]\)，每项分母 \(q>Q\)。
权值同时不超过 1 与 \(\sqrt{d/e}\)；后者将消去大分母里的低导数交叉项。

## 3. 两种不同的乘法特征一阶矩

记 \(W_\beta=1+X|\beta|\)。在 \(1\le Z\le 2X^{.48}\) 有
\[
 \sum_{d\le Z} T_d\ll W_\beta XL^4
 (1+Z^2X^{-1/2}+Z^{3/2}X^{-1/3}+ZX^{-1/6}). \tag{9}
\]
输入为 [Akbary–Hambrook, arXiv:1309.2730v2, Theorem 1.2 (1.1), PDF p.2](https://arxiv.org/pdf/1309.2730v2#page=2)，亦见 [Sedunova, arXiv:1610.05344v2, Prop.1, PDF p.3](https://arxiv.org/pdf/1610.05344v2#page=3)。取 \(x=2X\)，去掉 \(\ge1\) 的 \(d/\phi(d)\) 因子，端点截取及 Abel 分部损 \(O(W_\beta)\)，素数幂删除至多 \(O(Z^2\sqrt X L^2)\)。不需要其显式常数。

另需**逐模数**的强上界，在 \(q\le X^{.32}\) 证明
\[
 R_{\rm all}(q)\le\sum_{\chi\bmod q}|\Psi(\chi;\beta)|
 \ll W_\beta XL^7 .\tag{10}
\]
首个不等式因每个原始特征诱导到模 \(q\) 恰一项。不能直接把单列的 Parseval 当作 (10)，它会多付 \(\sqrt q\)。

**证明 (10)。** 先令 \(\beta=0\)，将上端 \(2X\) 任意改为 \(t\in[X,2X]\)，用 \(\Lambda\) 代真素；还原总损失至多 \(O(q\sqrt X L^2)\)。主特征单算 \(O(XL)\)。设 \(z=X^{1/3}\)，下标按自变量截断。用狄利克雷卷积恒等式
\[
 \Lambda=\Lambda_{\le z}+\mu_{\le z}*\log
 -\mu_{\le z}*\Lambda_{\le z}*1+(\mu_{>z}*1)*\Lambda_{>z}.
\]
从 \(\log=1*\Lambda,\ \mu*1=\delta_1\) 即得。首项不在区间。第二项及第三项中 \(m\le z\) 的部分（\(m\) 是 \(\mu_{\le z}\) 或 \(\mu_{\le z}*\Lambda_{\le z}\) 所在轴）用 \(|a_m|\le 1+\log m\)，另一轴为 1 或 \(\log n\)。每个非主特征在任一区间求和至多 \(O(q)\)，带 \(\log\) 经分部为 \(O(qL)\)，合价 \(O(zq^2L^2)\ll XL^2\)。

余下两项均是 \(mn\in(X,t]\)、\(m,n>z\) 的双线性和：第三项余部 \(m\le z^2\)，第四项第一轴非零要求 \(m>z\)。在 \(m\sim M,n\sim N\) 的非空二进盒，\(MN\asymp X\)，\(M,N\gg z\)，系数分别由 \(\log(2m)\) 或 \(\tau(m)\)、\(\log(2n)\) 控制。二次和至多 \(O(ML^3),O(NL^3)\)，因 \(\tau^2\le\tau_4\)。双曲边界可按可分相位展开，系数绝对和 \(O(L)\)：对上、下端 \(t'=t,X\) 分别令 \(v_m=\lfloor t'/m\rfloor\)，将 \(n-v_m\in[-2X,0]\) 的指示放到模 \(8X\) 作离散 Fourier 展开（两轴先截于 \(2X\)），归一化系数按频率 \(j\ne0\) 至多 \(O(1/\min(j,8X-j))\)。每个频率上
\[
 \sum_{\chi\bmod q}\left|\sum_{m\sim M}a_m\chi(m)e(-jv_m/(8X))\right|^2
 \le (M+2q)\sum_{m\sim M}|a_m|^2\ll M^2L^3
\]
由正交性及每余类至多 \(M/q+2\) 项。另一轴同理，取相位 \(e(jn/(8X))\)。对特征用 Cauchy，合频率与 \(O(L^2)\) 盒总价 \(\ll XL^6\)。上述为每个共同端点 \(t\) 的绝对值之和，无须将最大值挪到特征求和内；用 Abel 后对共同积分作三角不等式即得 (10)。

## 4. 付清整组分母至 .32

在 \(Q<q\le2Q\) 的子集上，(9) 按二进区间给
\[
 \sum_{Y<d\le2Q}d^{-1/2}T_d
 \ll W_\beta XL^5 P(Q,Y),\quad
 P(Q,Y)=Y^{-1/2}+Q^{3/2}X^{-1/2}+QX^{-1/3}+Q^{1/2}X^{-1/6},\quad 1\le Y\le Q.\tag{11}
\]
包含 \(d=1\) 时亦可用 \(P(Q,1)\)。把每个 \(q\) 的展开分成低部 \(d\le\sqrt Q\) 与高部。低低由 (7)–(9) 及 \(\sqrt Q\le X^{.16}\)，固定 \(\beta\) 下 \(\sum_{q\sim Q}|A_q({\rm low},{\rm low})|\ll Q^{-1/2}W_\beta^2X^2L^{10}\)。凡有一高，用
\[
 \sum_{q\sim Q}R_{\rm high}(q)
 \le 2\sqrt Q\sum_{\sqrt Q<d\le2Q}d^{-1/2}T_d
\]
和另一侧的 (10)。将高×全、低×高分别估计，得
\[
 \sum_{q\sim Q}|A_q({\rm all},{\rm all})|
 \ll W_\beta^2X^2L^{14}\left(Q^{-1/2}+P(Q,\sqrt Q)\right). \tag{12}
\]
把属于本组的弧全嵌入 \(|\beta|\le(2Q)^\eta/X\)，用 \(v_q\) 吸收截断与 \(e(-2\beta)\)，故本组积分上界为
\[
 \ll XL^{14} Q^{3\eta}\left(Q^{-1/2}+P(Q,\sqrt Q)\right).
\]
从 \(Q=B\) 开始倍增，末组截短。对 \(Q\le X^{.25}\)，括号 \(\ll Q^{-1/6}\)，故连同 \(Q^{3\eta}\) 至多 \(O(Q^{-3/20})\)，合计 \(\ll XL^{14} B^{-3/20}=o(X)\)。在 \(X^{.25}<Q\le X^{.32}\)，括号 \(\ll Q^{-1/48}\)，且 \(1/48-3\eta=7/1200>0\)。这证明 (5) 第一式。

## 5. 大分母至 .48：清掉至少一低导数的项

此时不能套用 (10)。从 \(Q=X^{.32}\) 起倍增，令 \(H_Q=\min(X^{.16},X^{.98}/Q^2)\)。低导数 \(d\le H(q)\le H_Q\)。由 (7) 与 (8) 的第二个权上界，低×全或高×低每组至多
\[
 \ll L^2 Q^{-1/2}
 \left(\sum_{d\le H_Q}\sqrt d\,T_d\right)
 \left(\sum_{e\le 2Q}e^{-1/2}T_e\right)
 \ll W_\beta^2 X^2 L^{11}\sqrt{H_Q/Q}\ P(Q,1).
\]
后一行分别用 (9) 及 (11)。积分同前，在 \(XL^{11}\) 单位下，剩
\[
 Q^{.015}\sqrt{H_Q/Q}\big(1+Q^{3/2}X^{-.5}+QX^{-1/3}+Q^{.5}X^{-1/6}\big).
\]
按顺序四项分别至多
\[
 X^{.08-.485\cdot.32},\
 X^{-.01+.015\cdot.48},\
 X^{.08+.515\cdot.48-1/3},\
 X^{.08+.015\cdot.48-1/6}.
\]
仅第二项用了 \(\sqrt{H_Q}\le X^{.49}/Q\)。四者幂次均不超过 \(-.0028\)，故全组 \(o(X)\)。注意减去双高部分后，交叉项须对两种方向分别支付，不能因正半定而删。

## 6. 另一个更宽分母版本；为何仍未处理核心

可**整套更换**参数（两个版本并非相加）：
\[
 B<q\le Q_1=X^{1/3}/L^{160},\quad
 Q_1<q\le Q_2=\sqrt X/L^{160},\quad
 |\beta|\le L^{12}/X,\qquad H(q)=\min(X^{1/6},X/(q^2 L^{150})).
\]
主弧仍如第一轮；最大新分母给的 \(L^{320}/X\) 间距足够。证明 (10) 只要求 \(q\le X^{1/3}\)，故 (12) 照用。第一段代价每组相对 \(X\) 为
\(O(L^{50}(B^{-1/4}+L^{-80}))\)：三项依次不超 \(L^{-240},L^{-160},L^{-80}\)，且 \(B^{-1/4}=L^{-64}\)。第二段每组为
\[
 O\!\left(L^{47}\big(X^{-1/12}L^{80}+L^{-75}+L^{-80}+X^{-1/12}\big)\right),
\]
仍用 §5 四项估计。两段各 \(O(L)\) 组，均留余量。这一版的 (5) 也成立，然而总弧体积仅 \(O(L^{-308})\)（不含主弧），依旧不能覆盖完整圆周。没有假设各分子处的 \(\Psi\) 独立。

**边界。** (7) 的相位先消是关键，(9) 是原始导数的平均而非固定模数估计。若想把第一段直接推至 \(Q=X^{1/3}\)，即使把 (10) 保留且半宽减回 \(1/X\)，(12) 内三项 \(Q^{3/2}X^{-1/2},QX^{-1/3},Q^{1/2}X^{-1/6}\) 已同时到 1。在 \(Q\) 近 \(\sqrt X\) 的体积主区，(10) 的平凡正交也已不够。若改用依分子变化的 Farey 邻域，(7) 完整求和未必保存。需要新的真素相位信息来处理 (6)；这里并未证明 (6)。
