# LD60 · 商侧短标签再转置：粗长侧的全部固定阶权

本文只取 [R97u](../lead/nested-transfer.md) 的空记录 \(s=1\)。该稿短侧允许任意固定 \(R\ge1\)，长侧只取 \(R=1\)。下面把 \(R\) 与任意系数同时带到长侧，误差仍为二次。桥梁不同于 [LD59](rough-moduli.md) 的调和平方：在长侧约束真粗商，不以素模与自由商的估计替代。除 R97s,t,u 的短侧、正部与 [LD57](nested.md) 分布外，不另引新的分布假设。

## 1. 结论与规格

沿 [R97s](../lead/hyperbola.md) 的记号。固定 \(h=\pm2\)，\(L=\log X,\ H=\mathfrak S X/L^2,\ P=1_{\mathbb P}\)，\(Y=X^c,\ \chi=.002\)。以下正整数 t 除非另述均 \(P^-(t)>Y\)，包含 1。写
\[
  a_t=\frac L X\sum_{\substack{X<n\le2X,\ t\mid n\\ P^-(n)>Y}}P(n+h),
 \quad V=\prod_{2<p\le Y}(1-1/(p-1)),\quad E(t)=a_t-\frac V{\phi(t)}.
\]
\(y_t=\log_X t,\ v_t=\max(\{0\}\cup\{\log_Xp:p\mid t,\ p\le X^\chi\}),\
 \theta_t=.5-y_t+v_t/2\)，\(\Omega\) 含重数。给定任意固定 \(R\ge1\) 和充分小绝对 \(a>0\)，取 \(c>0,\lambda\ge0,\ c(1+\lambda)\le a/32\)。先 X 趋于无穷（此时两参数均固定）。则
\[
 \boxed{\displaystyle
 \limsup_X\frac L{\mathfrak S}
    \sum_{t\le\sqrt X\,Y^\lambda} R^{\Omega(t)}e^{(\theta_t)_+/c}
        |E(t)|\ll_R c^2(1+\lambda)^{R+3}.}                          \tag{1}
\]
这里 \(a\) 可取 R97u §1 定值再缩小使 \(a\le10^{-5}\)，不跟 c 变。每个 t 的绝对值先取，不要求相位只由 \(\Omega\) 决定。直接据 [R97t §3](../lead/beyond.md)，该稿 (5) 在任意固定复圆盘上、任意上述 \(\lambda\) 都可取 \(\nu=2\)：
\[
 \limsup_X\sum_{j\ge0}R^j\left|
   H^{-1}\!\sum_{\substack{X<n\le2X\\P^-(n)>Y}}P(n+h)
           \sum_{\substack{t\mid n,\ t\le\sqrt X Y^\lambda\\\Omega(t)=j}}1
      -\frac{e^{-\gamma}}c [z^j]J_z(1/(2c)+\lambda)
                            \right|\ll_R c^2(1+\lambda)^{R+3}.        \tag{2}
\]
可以取 \(\lambda=c^{-2/(R+3)+\epsilon}\)，\(0<\epsilon<2/(R+3)\)，使右侧趋零。阶数只数**已见的 t**；没有给整 n 的奇偶分布，未证孪生下界。

## 2. 微部足够重时的两侧估计

在 t 中记 \(A(t)\) 为所有 \(\le X^\chi\) 素因子的含重积，\(w_t=\log_X A(t)\)。置
\[
 D(t)=.5-y_t+w_t/2 \ \ge\theta_t.
\]
先给下式：在 (1) 的域内，只要 \(D(t)\ge32c\)，则 (1) 左侧的相应绝对和
\[
                         \ll_R c^2(1+\lambda)^{R+2}.                \tag{3}
\]
关键是**微部总量**，不是最大单素。

先设 \(w_t\le\chi\)，按 \(j=\lfloor D(t)/c\rfloor\ge32\) 分。取
\[
 N=\lfloor a/(16c)\rfloor,\quad m_0=\min(N,\lfloor j/16\rfloor).
\]
R97u §2 计算基底 \(U_{m_0},V'_{m_0}\) 时，把其中的单素槽换成整枚 \(A(t)\)。若筛模为 e，则用 [Maynard I v2 p.3 Theorem 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) 在
\[
      q_1=A(t),\qquad q_2=(t/A(t))e .
\]
允许 \(q_1=1\)。\(\log_X e\le (4m_0+6)c\le\min(D(t)/2,a/2)\)。故两槽指数 x,z 满足
\[
 x+2z\le 1-D(t)\le1-32c,\quad
 12x+7z\le3.5+5\chi+7(\lambda c+a/2)<3.88,\quad
 20x+19z\le9.5+\chi+19(\lambda c+a/2)<9.97 .
\]
按两槽倍长，固定裕量允许低端取 1；合模后 t 是 \(>Y\) 全部，e 是 \(\le Y\) 全部，分解重数及候选权如 R97t，任意 log 精度足。这里 \(V'_{m_0}\) 与 \(U_{m_0}\) 须**都**有基底真价。作为补充，若 \(w_t>\chi\)，选微部中首次达到 \(\chi/2\) 的前缀因子（任定一序），指数 \(x\in[\chi/2,3\chi/2]\)。仍有 \(.5-y_t+x/2>a\)；上述三式改用 \(3\chi/2\) 后两上界仍过。这整支可取 \(m_0=N\)。

对 \(w_t\le\chi\)，每个 j 档有
\[
             \sum_t\frac{R^{\Omega(t)}}{\phi(t)}
           \ll_R c(1+j+\lambda)^R \qquad(jc< a+1/10).                \tag{4}
\]
此时 \(w_t\le2(1+j+\lambda)c\)。由 Mertens，
\[
 \sum_{A\le X^{2(1+j+\lambda)c},\ P^-(A)>Y}\frac{R^{\Omega(A)}}{\phi(A)}
       \le\prod_{Y<p\le X^{2(1+j+\lambda)c}}
           (1+\sum_{\nu\ge1}R^\nu/\phi(p^\nu))
       \ll_R(1+j+\lambda)^R .
\]
固定微部后，余 \(b=t/A\) 的指数在长度 c 的带内，且 \(y_t>.39,\ \log_X b>.38,\ P^-(b)>X^\chi\)；其调和价 \(O_R(c)\)（略去 \(o_X(1)\)）。确实 b 阶有绝对上界，留一枚素标在该长度内用 Mertens，其他各素总价 \(O_\chi(1)\)。这也证明 (4) 不依赖 t 的相位。

接 R97u (2)–(3) 的两次非负转移，分别取
\(U_{m_0}-I,\ I-U_{m_0}+V'_{m_0}\)，\(I=1_{P^-(n/t)>Y}\)；其窄档完全按该稿，\(\Delta_m=(\lceil\lambda\rceil+4m+7)c\)。两方向在 j 档的模型费率均至多
\[
       O\left(B_N+c^2\sum_{m=m_0}^{N}(1+\lambda+m)^2 B_m\right)
\]
乘 \(V/\phi(t)\)，其中 \(B_m\le(C/m)^{2m}\)，另有合并后任意 log 余。\(m_0=N\) 时可直接用 \(U_N,V'_N\) 夹，费率 \(O(B_N)\)，包含微部超界档。此时可用粗总调和价 \(O_R(c^{-R})\) 及 \(e^{1/c}\)，因 \(B_N\) 吸收任意固定指数。其余 \(jc<a+1/10,\ j<16(m_0+1)\)；按 (4) 并乘 \(LV/\mathfrak S\ll1/c,\ e^{j+1}\)，阶乘余可和，得 (3)。整个过程只在正包的真质量上花费，且未逐个 t 分摊无号的 log 余。

## 3. 每一长档的短标签

长侧 \(\sqrt X<t\le\sqrt X Y^\lambda\) 按 \(i=0,1,\ldots,\lceil\lambda\rceil-1\) 切为
\[
   I_i=(.5+ic,.5+i'c],\qquad i'=\min(i+1,\lambda),\qquad y_t\in I_i.
\]
令 \(g_R=\mu*R^\Omega\) 为 Dirichlet 卷积，\(g_R(1)=1\)，\(g_R(p^\nu)=R^\nu-R^{\nu-1}\ge0\)。定义
\[
  B_i=X^{(2i-64)_+ c},\qquad
           S_i(t)=\sum_{\substack{r\mid t\\r\le B_i}}g_R(r)
                  \le R^{\Omega(t)}.
\]
若 \(D(t)<32c\)，则 \(w_t<(2i+66)c\)。因每个因子指数均 \(>c\)，从 \(A(t)\) 任取至多 130 枚素因子剥离（不足则全取），可使余积 \(A'\le B_i\)；当 \(2i<64\) 全剥即可。故
\[
              R^{\Omega(t)}\le R^{630} S_i(t).                       \tag{5}
\]
这里 \(\Omega(t/A(t))\le500\)，且各 \(r\mid A'\) 全在短和内，含重数照常。常数只依赖 R，不随 \(\lambda\) 指数增长。因 \((\theta_t)_+<32c\)，余下只需证
\[
           \limsup_X\frac L{\mathfrak S}
           \sum_i\sum_{y_t\in I_i} S_i(t)|E(t)|
                       \ll_R c^2(1+\lambda)^{R+3}.                  \tag{6}
\]
正部已由 R97u §2 给予（正部允许任意 R）。故按 \(|e|=2e_+-e\)，只需 S 权的**有号总和**；此时不能另取逐 t 相位。

## 4. 有号总和的真实转置

在 \(a_t\) 中用 \(k=n/t\)，对 \(r\mid t\) 于是 \(kr\mid n\)，反之亦然。先将 \(k\) 的指数限制换为
\[
            y_k\in J_i=[.5-i'c,.5-ic).
\]
与真实限制只差两端的倍长以内误差。对每个固定 \(c,\lambda\)，这种 Y 粗 t 或 k 的调和质量 \(o_X(1)\)，因可留一枚真素在宽 \(O(1/L)\) 的指数带内。按 R97s (2) 其 H 尺度实价也 \(o_X(1)\)，附加权至多 \(R^{1/c}\)。因此
\[
 \sum_{i,\ y_t\in I_i} S_i(t)a_t
   =\sum_{i,\ y_k\in J_i}\ \sum_{\substack{r\le B_i\\P^-(r)>Y}}
                         g_R(r)\,a_{kr}+o_{X;c,\lambda,R}(1/L).     \tag{7}
\]
无互素限制。**注意** \(e^{(\theta_t)_+/c}\) 已在 (5) 之后除去，不把它带过此等式。

若 \(i\le32\)，\(r=1\)，所有这些 k 的误差用 R97u (1) 在 \(\lambda=0\) 的短侧付。若 \(i>32\)，\(y_r\le(2i-64)c<\chi\)，故
\[
 y_{kr}\le .5+(i-64)c,\qquad
 D(kr)\ge.5-y_k-y_r/2\ge32c.
\]
而对同一个 \(\ell=kr\)，
\[
            \sum_{i,\ y_k\in J_i,\ kr=\ell,\ r\le B_i}g_R(r)
                  \le\sum_{r\mid\ell}g_R(r)=R^{\Omega(\ell)}
\]
因为 \(k=\ell/r\) 只能落一个反射带。这是可将全部档一起用 (3) 的原因，不是对每个 r 花一份总价。因此 (7) 右端可换成 \(a_{kr}\mapsto V/\phi(kr)\)，总误差乘 \(L/\mathfrak S\) 后至多 \(O_R(c^2(1+\lambda)^{R+2})+o_X(1)\)。

## 5. 主量不靠逐对等式相等

按定义，左端的模型为
\[
 V\sum_i\sum_{\substack{r\le B_i\\P^-(r)>Y}}g_R(r)
             \sum_{\substack{y_b\in I_i-y_r\\P^-(b)>Y}}\frac1{\phi(rb)}.
\]
比较 (7) 转回的模型，内和只须把 \(I_i-y_r\) 换为 \(J_i\)。两带同长但中心不同。固定 c 下 \(b,k,r\) 都是 Y 粗，\(\phi(rb)^{-1}=(1+o_X(1))/(\phi(r)\phi(b))\) 一致，包括重复素；所有调和和在固定参数下有界。两带都在 \([.49,.51]\)。按 [R97t](../lead/beyond.md) 的 \(J_1\) 公式（或 [LD58 §3](gap-power.md) 的有序积分），任这样的指数子段 \((d,e)\) 有
\[
   \sum_{P^-(b)>Y,\ d<y_b<e}\phi(b)^{-1}
       =\int_{d/c}^{e/c}\omega(u)\,du+o_X(1)
\]
一致，端点无关；可先在参数紧集上夹逼，或对任意收敛端点子列成立。因为带长 \(\le c\)，\(\omega(u)=e^{-\gamma}+O_M(c^M)\) 在这里给两积分差 \(O_M(c^M)\) 对所有固定 M；也可直接用 R97t (6) 在 \(z=1\) 的线性渐近。总 \(g_R(r)/\phi(r)\) 至多 \(O_R((1+\lambda)^{R-1})\)，同 (4) 的 Euler 积法，一阶项为 \(R-1\)。乘档数、\(L V/\mathfrak S\ll1/c\) 后仍超任意固定幂次地小。这样 (7) 两边的模型已同价到所需精度，证明 (6)，与 (3)、(5) 及 R97u 短侧合得 (1)。

[turn60.py](turn60.py) 检查微部档、整标签包乘性、前缀与三式的有理余量、真素移位上含重商交换及删端身份。脚本不验证分布定理。
