# 固定 +2，第一轮：真素的余弦矩，而非次弧能量

工作范围：只用真素；不扣半素数，不另建筛树；不把平均位移换成 2。
证明类别：下述恒等式与归约为纸面推导；解析输入单列；末尾无条件缺口仍在。
作者席 twin_red，调度模型、effort 以主控派工数据为准，本席接口未展示；未运行 Lean，未获人类复核。

## 1. 端点和对角

整数 \(X\to\infty,\ L=\log X,\ e(t)=e^{2\pi i t}\)。令
\(u(n)={\bf1}_{X<n\le2X,\ n\ {\rm prime}}\log n,\ S(\alpha)=\sum_n u(n)e(n\alpha)\)。
圆周用总质量 1 的 Lebesgue 测度。正交性精确给出
\[
 C=\sum_n u(n)u(n+2)
 =\int_{\mathbb T}|S(\alpha)|^2 e(-2\alpha)d\alpha
 =M^{-1}\sum_{k=0}^{M-1}|S(k/M)|^2 e(-2k/M) \tag{1}
\]
对任一整数 \(M>X+2\) 成立，因为非零差 \(n-n'-2\) 的绝对值小于 \(M\)。
两式均可取实部，即测 \(\cos(4\pi\alpha)\)。连续分弧以下只对积分；没有把离散截弧当精确求积。
对角常数
\[
 D=\sum_n u(n)^2=\int_{\mathbb T}|S|^2
 =X(L+2\log 2-1)+O_A(XL^{-A})
\]
由素数定理和分部积分。它在全圆或全格点的 (1) 中完全消失，**不可逐弧抹掉**。
 
## 2. 两个无条件输入及尺度

[P. Zorin-Kranich, *Variation estimates for averages along primes and polynomials*, PDF p.12, Thms 5.3–5.4](https://arxiv.org/pdf/1403.4085#page=12)，其引自 Davenport §§25,22：

* Siegel–Walfisz：固定 \(K\)，\(q\le(\log t)^K,(r,q)=1\) 时
\(\sum_{n\le t,n\equiv r(q)}\Lambda(n)=t/\phi(q)+O_K(t\exp(-c_K\sqrt{\log t}))\)。
* Vinogradov 指数和：\((a,q)=1,\ |\alpha-a/q|\le q^{-2}\) 时，
\(\sum_{n\le t}\Lambda(n)e(n\alpha)\ll(tq^{-1/2}+t^{4/5}+\sqrt{tq})\log^4 t\)。

以下 \(B=L^{256}\)。所有 \(t\in[X,2X]\) 中素数幂 \(p^j,\ j\ge2\) 总重至多 \(O(\sqrt X L^2)\)，两个输入均可转到真素。定义
\[
\mathfrak M=\bigcup_{q\le B}\bigcup_{a\bmod q}^*
  (a/q+[-B/X,B/X]),\quad \mathfrak m=\mathbb T\setminus\mathfrak M .
\]
足够大时各弧不交，体积 \(O(B^3/X)\)。主弧、次弧内对角带相位积分绝对值**各**为 \(O(B^3L)=o(X)\)，后者用全圆抵消。

次弧以 \(Q=\lceil X/B\rceil\) 作 Dirichlet 逼近，取既约 \(q\le Q\)，
\(|\alpha-a/q|\le1/(qQ)\)；必 \(q>B\)。故 \(\sup_{\mathfrak m}|S|\ll XL^{4-128}\)。
主弧上对每个剩余类按第一输入和 Abel 分部，代价 \(O(1+X|\beta|)\)，求和至多 \(B\) 类。任意固定 \(A\) 下
\[
 S(a/q+\beta)=\frac{\mu(q)}{\phi(q)}V(\beta)+O_A(X L^{-A}),\qquad
 V(\beta)=\int_X^{2X}e(t\beta)dt .\tag{2}
\]
取 \(A>1000\) 即足以在主弧总平方积分上给 \(o(X)\)。

## 3. 符号有决定作用

令 \(M_j=\int_{\mathfrak M}|S|^2\cos(2\pi j\alpha)d\alpha\)。
三角核自卷积及 \(|V(\beta)|\le\min(X,1/(\pi|\beta|))\) 给出
\(\int_{-B/X}^{B/X}|V|^2e(-2\beta)d\beta=X-2+O(X/B)\)。
因此
\[
 M_2=(\mathfrak S+o(1))X,\qquad
 \mathfrak S=\sum_{q\ge1}\frac{\mu(q)^2 c_q(2)}{\phi(q)^2}
 =2\prod_{p>2}(1-(p-1)^{-2})=1.32032\ldots .\tag{3}
\]
这里 \(c_q(2)=\sum_a^* e(-2a/q)\)；平方自由时 \(|c_q(2)|=1\)，故级数绝对收敛，尾 \(O_\epsilon(B^{-1+\epsilon})\)。
反之 \(M_0\ll X\log(2B)\)；用 \(q/\phi(q)=\sum_{d\mid q}\mu^2(d)/\phi(d)\) 得 \(\sum_{q\le B}1/\phi(q)\ll\log(2B)\)。
故 \(\int_{\mathfrak m}|S|^2=(1+o(1))XL\)，取绝对值会大一个对数。

**严格的频谱反测试。** 只保留主弧逐点值、总二次能量、非负性、实偶性和次弧上界时，连 \(C=0\) 也排除不了。记 \(w=\cos(4\pi\alpha)\)，\(I_j=\int_{\mathfrak m}w^j\)，则 \(I_0=1+o(1), I_1=O(B^3/X), I_2=1/2+o(1)\)。令
\[
 F_t=|S|^2{\bf1}_{\mathfrak M}
 +(D-M_0){1+t w\over I_0+t I_1}{\bf1}_{\mathfrak m},
 \quad
 t_*=-\frac{M_2 I_0+(D-M_0)I_1}{M_2 I_1+(D-M_0)I_2}
 =-\frac{2\mathfrak S+o(1)}L .
\]
于是 \(\int F_{t_*}=D,\ \int wF_{t_*}=0\)；而 \(t=0\) 时后一矩为 \((\mathfrak S+o(1))X\)。
两者次弧平方根均 \(O(\sqrt{XL})\)，满足上述上界。它们只是抽象能谱，**不是**真素自相关，也不保证有限带宽或逐个移位的非负性。这只排除靠上述弱资料单独推正。

## 4. 还差什么

充分的单侧目标为
\[
 \limsup_{X\to\infty} X^{-1}\int_{\mathfrak m}|S|^2\cos(4\pi\alpha)d\alpha>-\mathfrak S.\tag{4}
\]
这给沿某列 \(C\gg X\)，从而无穷多对真孪生素数；该定量结论比只要无穷多更强。(4) 自身只是精确归约，不能当作已取得的节省。后续直接试对整组有理点的分子作带符号求和，不能对每个分子先取绝对值。
