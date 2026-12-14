# B54｜同格精确投影后，一整带素分母可付

**局部纸面结论。** 只用 [B53](../batch53/moving-pair.zh.md) 的一盒，含原 \(s\) 权、同一 \(s\)、真 \(P(v)\) 与真 \(t=p'q'\)。把较小有理模的原局部主项放进同一格的**精确正交投影**。再取一个新整带 \(\Theta<\ell\le2\Theta\) 的素分母，\(\Theta=X^{.010}\)：剔除低投影后，这一带的**有号交叉**为 \(o(H^2)\)。不估剩余频带，不声称双真素余项已付。

## 1. 格、低投影与原主项

沿 B53，记 \(\lambda=(p,u,r,r')\)，\(K=r'pu\)，\(\Delta=r-r'\)，\(w_\lambda=\alpha_p\nu_r\nu_{r'}\)。将原格写作 \(v_j=v_0+6rj\)，\(t_j=t_0+6Kj\)，\(s_j=(puv_j+2)/r\)，\(j\) 在一连段 \(\mathcal J_\lambda\)。令
\[
 S_\lambda=\sum_{j\in\mathcal J_\lambda}s_j,\qquad
 (f,g)_\lambda=S_\lambda^{-1}\sum_j s_j f_j\bar g_j,\qquad
 \mathcal I(f,g)=\sum_\lambda w_\lambda S_\lambda(f,g)_\lambda .
\]
\(P_j=P(v_j)\)，\(B_j=F_X(t_j)\)，其中 \(F_X(t)=\sum_{p'\in\mathcal P_{.1598},\,p'\mid t}\alpha_{p'}P(t/p')\) 与 B53 完全相同。记 \(\hat f_\lambda(a/d)=(f,e(aj/d))_\lambda\)。取两个互不交的频组
\[
 \mathcal A=\{a/d:(a,d)=1,\ (d,6)=1,\ d\le L^4\}\cup\{0\},\qquad
 \mathcal B=\{a/\ell:\ \Theta<\ell\le2\Theta,\ \ell\ {\rm prime},\ 1\le a<\ell\},
\]
全体频率按模 1 去重。每个 \(\lambda\) 上 \(\Pi_0\) 投影到 \(\mathcal A\) 的指数张成空间，\(\Pi_1\) 投影到 \(\mathcal A\cup\mathcal B\) 张成空间中与前者正交的部分。两者是**有限真数据格**的正交投影，不把格补成一个巨大最小公倍数的周期。

**Gram 价。** \(\#\mathcal J_\lambda\asymp X/K\gg X^{.5260}\)。对各组和并组，分部求和给异频的 Gram 元上界 \(O((\#\mathcal J_\lambda\|\theta-\theta'\|)^{-1})\)。按圆上最小间距 \(\gg\Theta^{-2}\) 求每行的绝对和，Gram 为 \(I+O_{\rm op}(X^{-.505})\)。故各正交投影的配对等于本组原始 Fourier 系数的内积到 \(O(X^{-.505}\|f\|_\lambda\|g\|_\lambda)\)；对 \(\Pi_1\) 用并组减低组。Bessel 亦给 \(\sum_{\theta\in\mathcal A\cup\mathcal B}|\hat f_\lambda(\theta)|^2\ll\|f\|_\lambda^2\)。乘总权 \(\sum w_\lambda S_\lambda\ll X^2\) 后这些误差均省幂。

**低组回放。** 定义 \(x_d,y_d\) 为 \(v_j,t_j\) 的模 \(d\) 零点，\(d\le L^4,\ (d,6)=1\)。设 \(\bar\rho=(\rho,1)_\lambda,\ \bar a=(a,1)_\lambda\) 用 B53 的两个光滑密度。对每个低频，真两侧的 Fourier 系数分别用
\[
 \bar\rho\,\frac{\mu(d)}{\phi(d)}e(-ax_d/d),\qquad
 \bar a\,\frac{\mu(d)}{\phi(d)}e(-ay_d/d)
\]
代替，\(d=1\) 对应零频。其逐频绝对误差按 \(w_\lambda S_\lambda\) 加总为 \(O_A(X^2 L^{-A})\)，\(A\) 任意：对 \(j\bmod d\) 的每个单位像分别用 B53 两边际的最大估计，模数只是 \(6rd\) 或 \(6Kd<X^{.475}\)；\(d,a\) 与余类个数仅固定对数幂。非单位像没有真素或真两素积，均在原动窗。取类主项时实际 \(dv/dj=6r,\ dt/dj=6K\)，并用原 \(s_j\) 权，端点格误省幂。由于 \(6rK(x_d-y_d)\equiv-2\Delta\bmod d\)，同分母相乘后正得 \(c_d(\Delta)\mu^2(d)/\phi(d)^2\)。\(\bar\rho\bar a\) 换成 \((\rho a,1)_\lambda\) 须付同格协方差，两者的全变差皆 \(O(L^{-2})\)，故仅 \(O(L^{-4})\) 每格，乘截断局部绝对和 \(O(\log L)\) 仍给 \(o(H^2)\)。对 \(f>L^4\)，按 \(r-r'\ne0\) 用 B37 的 \(R\tau(f)/\phi(f)^2\) 尾，总代价 \(\ll X^2 L^{-6+o(1)}\)。B53 的 \(3/2\) 基格归一和 B37 (9) 原样不变。于是
\[
 \mathcal I(\Pi_0P,\Pi_0B)=M_*+o(H^2),\qquad
 \mathcal I(P,B)-M_*=\mathcal I((I-\Pi_0)P,(I-\Pi_0)B)+o(H^2).             \tag{1}
\]
正交消掉两个杂配是**精确**的；\(M_*=G M_0+o(H^2)\) 才是渐近。至此仍未估任何需要双真素控制的剩余。

## 2. 素分母带：主特征与携大导子

令 \(m_0=6r,\ m_1=6K\)。对 \(\ell\in(\Theta,2\Theta]\) 展开实际变余类 \(m_i\ell\) 的 Dirichlet 特征，\(\ell\) 小于所有行标签而与它们互素。每侧拆成：
- \(\ell\) 上主特征（底模特征任意）；
- \(\ell\) 上非主，且底模特征的本原导子含至少一枚大标签；
- \(\ell\) 上非主，且底模导子整除 6。

对 \(\ell\) 上主特征，右列的非零 \(a/\ell\) 系数为 \(-\widehat B(0)e(-ay_\ell/\ell)/(\ell-1)\)，左同理换 \(x_\ell,\widehat P(0)\)。将右主特征与全真左配，先求和 \(a\) 得
\[
 -\frac{\widehat B(0)}{\ell-1}\left(\ell(P\,1_{j=y_\ell\bmod\ell},1)_\lambda-\widehat P(0)\right).
\]
若 \(\ell\mid\Delta\)，该类没有真 \(v\)；否则用最大 BV 在 \(6r\ell\) 付该类，得到 \(\widehat B(0)\bar\rho\,h_\ell(\Delta)\) 加任意对数小误。前系数 \(\ell/(\ell-1)\le2\)，摸一类而非乘 \(\ell\)；\(r,\ell\) 可按大小从模恢复。左主特征与全真右同理，在 \(6K\ell<X^{.484}\) 用 B45。主×主的重复项恰是 \(\widehat P(0)\widehat B(0)h_\ell(\Delta)\)。每格 \(\sum_{\ell\sim\Theta}|h_\ell(\Delta)|\ll\Theta^{-1}\)，因为 \(\Delta\ne0\)，且只有 \(O(1)\) 枚这种素数可整除它。故这三类有号和都可付。

现在两侧 \(\ell\) 均非主。对携大导子的那一侧，在 \(\ell\) 剩余类 c 的加权计数中记此部分为 \(E_c\)（此处先将 \(s_j\) 除以尺度 \(X/R\)，\(r'\asymp r\asymp R\)）。令 \(N_\lambda\asymp X/K\)。不逐特征估 \(\sum_c|E_c|\)：携大导子正是整底类减掉模6密度，再在 \(\ell\) 去主均值。因此它是四个项的差，分别是满 CRT 类、满底类均值、模6类乘 \(\phi(6)/\phi(m_i)\)、及其均值。原素及原真右积都 \(\le1\) 并为模的单位，故 \(\sum_c|E_c|\ll N_\lambda\)。按 \(\ell\) Parseval，
\[
 \sum_{a=1}^{\ell-1}|\widehat f_{\rm high}(a/\ell)|^2
       \ll \frac{\ell}{N_\lambda}\max_c |E_c|.
\]
此处仅在能够**先**估计线性进程差的分支用平方，不是把双真素相关作 Schwarz 丢掉。

右汇总变类时先固 \(r\)，各 \(6K\ell\) 的 \(\ell,r',p,u\) 由分带唯一恢复；大导子 \(\ge X^{.0258}\)，最大 \(X^{.484}\)。用 B45 两大筛（只留这些导子），按最大端点统一：
\[
 \sum_{K,\ell}\max_{c,\ {\rm end}}|E_c|
   \ll L^C(X^{.984}+X^{.9201}+X^{.9742}).
\]
左先固 \(p,u,r'\)，模 \(6r\ell<X^{.026}\)，真 \(v\) 尺度 \(V\asymp X/(pu)\)，同样只留导子 \(\ge X^{.0258}\)。用 [Drappeau–Fiorilli, Lemma 2.1](https://arxiv.org/pdf/2003.02201#page=4) 的截导子最大和 \(L^C(V/X^{.0258}+Q\sqrt V+V^{5/6})\)，其中 \(Q=X^{.026}\)；从 \(\psi\) 去真素幂并分部求和仍为 \(\ll L^C V X^{-.0258}\)（素幂所加的 \(Q\sqrt V L^C\) 已容纳）。乘原权 \(S_\lambda\asymp (X/R)N_\lambda\)、\(\Theta\)，再求一个 \(R\) 轴和相关调和和，右的全加权平方 \(\ll X^{1.994+o(1)}\)，左 \(\ll X^{1.9842+o(1)}\)。以 Bessel 和任一另一真列配对，付 \(O(X^{1.997+o(1)})\)。没有估计过的双低导仍保留。

## 3. 双低导：真 \(p,v\) 合积与 Jacobi 交叉

设 \(T=(1.3X-2,1.4X-2]\)，\(V_\lambda=\{v:s(v)\in I_{r'}\}\)，\(b_0=v_0\bmod6\)，\(\gamma_i=\phi(6)/\phi(m_i)\)。在 \(\mathbb F_\ell^\times\) 上定义两个去均值的类表 \(U_0(g)\)、\(U_1(c)\)；零元处均置 0。它们未经中心前分别是
\[
 \sum_{\substack{v\in V_\lambda,\ v\equiv b_0(6)\\v\equiv g(\ell)}} s(v)P(v),\qquad
 \sum_{\substack{t\in T,\ t\equiv5(6)\\t\equiv c(\ell)}} (t+2)F_X(t).
\]
这是真素计数带原权，绝非光滑密度。共同格上 \(t\equiv A v+B_0\bmod\ell\)，\(A=K/r,\ B_0=-2\Delta/r\)（域中除法）。只留底模导子整除6意味着分别乘 \(\gamma_0,\gamma_1\)；右另除 \(r'\) 得原 \(s\)。因此双低部分按 \(a\ne0\) 配对的精确贡献是
\[
       \frac{w_\lambda\gamma_0\gamma_1}{r'S_\lambda}
            \ell\sum_{g\in\mathbb F_\ell} U_0(g)U_1(Ag+B_0).             \tag{2}
\]
零频可纳入此次正交，因为两个类表总和为零。

令 \(D_0(\xi)=\sum_{v\in V_\lambda,\,v\equiv b_0(6)}s(v)P(v)\xi(v)\)，
\(D_1(\chi)=\sum_{t\in T,\,t\equiv5(6)}(t+2)F_X(t)\chi(t)\)。乘法展开 (2) 内和给
\[
 \frac{1}{(\ell-1)^2}
 \sum_{\xi,\chi\ne1} D_0(\xi)D_1(\chi)\,\xi(A)
 J_\ell(\xi,\chi;B_0),\qquad
 J_\ell=\sum_x\bar\xi(x)\bar\chi(x+B_0).                                \tag{3}
\]
这里两支特征均延拓为零，换 \(x=Ag\) 后的相位确为 \(\xi(A)\)。若 \(B_0\ne0\)，Gauss 和因子分解给 \(|J_\ell|\le\sqrt\ell\)（乘积主特征时绝对值 1）；\(B_0=0\) 用 \(\ell-1\)。关键是 \(J_\ell\) 不依赖 \(p\)，而 \(\xi(A)\) 含 \(\xi(p)\)。

原格步长 \(s_{j+1}-s_j=6pu\)，故 \(S_\lambda=c_I X^2/(6pu r'^2)+O(X/R)\)，\(c_I=(1.4^2-1.3^2)/2\)。以主项代分母只费相对 \(O(K/X)\)；每个 \(\ell\) 两个低列的归一类阵列各 \(\ll1/\ell\)（整数粗计即可），故按 \(\ell\) 共 \(O(\Theta)\) 的粗价也省幂。换后 (2) 的 \(\frac{w_\lambda\gamma_0\gamma_1}{r'S_\lambda}\) 为
\[
 \frac{6\nu_r\nu_{r'}}{c_I X^2}\frac{u}{u-1}
 \frac{r'}{(r-1)(r'-1)}\left(\alpha_p\frac p{p-1}\right).
\]
括号外 \(\ll (R X^2)^{-1}\)。现在先固定 \(u,r,r'\)，并按 \(p\bmod6\) 两支，\(b_0\) 不再随 \(p\) 变。于是 \(\xi(p)D_0(\xi)\) 对真 \(p\) 的加权和确为真 \(pv\) 卷积的特征和：其产品区间 \(j_1<pv\le j_2\) 是 \(V_\lambda\) 乘 \(p\) 得到的固定区间，且 \(s=(u\,pv+2)/r\) 仅依赖产品。按 \(p,v\) 二分矩形，以半整数 Perron 保两端、以全变差 \(O(X/R)\) 保 \(s\)。对固定频率分别用模 \(\ell\) 的 Parseval 及每类 \(O(P_0/\ell+1), O(V/\ell+1)\) 后 Cauchy，得 **逐 \(\ell\)** 界
\[
  \sum_{\xi\ne1}
 \left|\sum_p \alpha_p\frac p{p-1}\xi(p)D_0(\xi)\right|
 \ll L^C\,\frac{X^2}{Ru}.                                               \tag{4}
\]
在右 \(D_1\) 则不依赖 \(p,u,r,r'\)。只按 \(p'\bmod6\) 拆两轴，应用 B45 的真 \(p'q'\) 双大筛估 \(D_1\)，本原导子正是 \(\ell\asymp\Theta\)。还原无 \(1/\phi(\ell)\) 权费 \(\Theta\)，\(t+2\) 费 \(X\)，故
\[
        \sum_{\ell\sim\Theta}\sum_{\chi\ne1}|D_1(\chi)|
          \ll XL^C \Theta\,(\Theta\sqrt X + X/\sqrt{P'_0}+X/\Theta)
          \ll X^2 L^C.                                                  \tag{5}
\]
\(P'_0\) 可逐真 \(p'\) 的二分区间取，仍 \(\gg X^{.1598}\)。未用逐 \(\ell\) 的两素分布定理。

把 (4) 与 (5) 放进 (2)–(3)，非退化处的 \(\ell|J_\ell|/(\ell-1)^2\ll\Theta^{-1/2}\) 付 \(O(X^{1.995+o(1)})\)。退化处无 Jacobi 省，但先定 \(\ell\)，每档 \(r,r'\asymp R\) 满足 \(r\equiv r'\bmod\ell\) 的有序对 \(\ll R^2/\Theta\)，得到 \(O(X^{1.990+o(1)})\)。这里可粗求 \(R^2\) 个标签并用 \(\sum_u1/u\ll L\)，没有假定模 \(\ell\) 上真零点独立。至此整个新素分母带的剩余确已付：
\[
        \mathcal I(\Pi_1P,\Pi_1B)=o(H^2).
\]
由 (1) 两次正交，未付量成为
\(\mathcal I((I-\Pi_0-\Pi_1)P,(I-\Pi_0-\Pi_1)B)+o(H^2)\)。其余分母和其它频率并不由这一个带控制。

### 口径与验收

- B53 调用 B52 的短比较时，若特定 \(r\equiv r'\bmod3\)，给真 \(q'\) 后这恰是 \(3\nmid v\)。把 \(1-1_{3\mid v}\) 乘在只展开 \((e,6)=1\) 的 \(T_E(v)\) 上，左固定类的两支模为 \(pue,3pue\)；第二支取负。不把 \(r\bmod3\) 限制送入 Fouvry 的全 SW 短轴。B50 的小模校准在各支按原右类还原后再相减，各指数不变。
- 具体新付范围只有分母 \(\ell\in(X^{.010},2X^{.010}]\) 的整个带；不是逐模一致误差，不估 B53 的 \(.628\) 长除数块本身。右携大导子的瓶颈 \(2(.010)+.474<.5\) 正省约 .006 指数，配另一真列剩约 .003；小导交叉 .005。任何下一线必须估**双高剩余**而不是把全部 Schwarz 右端当成答案。
- [有限校验](spectral_check.py) 检验导子四项、底模低层、Jacobi 变换与退化及指数；不复证外部 BV、Vaughan 或大筛。
