# R92 LD20 · 同一整数两端阶数独立移动，Euler 曲面与绝对偏移的转折

**范围。** 沿 [LD17](dual.md)、[LD18](corner.md)、[LD19](complement.md)。不用两个随机整数代替真实的 \(n,n+h\)；也不假设两边抽签独立。此处作移动版的**逐整数对数归一**，不是对原 \(\Lambda_k,\Lambda_j\) 的累加直接换出对数。以下两阶可取 1 或任意实数 \(\ge2\)。阶数都固定时的剩余仍可非零，\(k=j=1\) 特别只有 \(O(1)\)，不能推出孪生素数。

## 1. 结论

令 \(h=\pm2\) 分别固定，\(I=(X,2X], L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\)，
\[
 C_k(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^k,\quad
 Q_X(k,j)=H^{-1}\sum_{n\in I} C_k(n)C_j(n+h).
\]
当 k 为正整数时 \(C_k=\Lambda_k/\log^k n\)，\(C_1=\Lambda/\log n\)。取固定
\(9/40<\rho<1,\ 1/2<\sigma<1,\ E=\rho^{\min(k,j)}\sigma^{|k-j|}\)；
记 \(U=\min(k,L)\min(j,L)\)。写
\[
 \begin{split}
 F(s,t)&=(1-2^{-1-s}-2^{-1-t}+2^{-1-s-t})
       \prod_{p>2}(1-p^{-1-s}-p^{-1-t})\quad(s,t>0),\\
 G(s,t)&=F(s,t)\zeta(1+s)\zeta(1+t)
   =\prod_p\left(1+\frac{\epsilon_p}{(p^{1+s}-1)(p^{1+t}-1)}\right),\\
 &\hspace{15mm}\epsilon_2=1,\quad\epsilon_{p>2}=-1.
 \end{split}
\]
所有 \(k,j\in\{1\}\cup[2,\infty)\) 同时有
\[
 \boxed{\displaystyle Q_X(k,j)=
      \frac{L^2}{\mathfrak S}F(k/L,j/L)
       +O_{\rho,\sigma}\big(U/L+E\big).}                            \tag{1}
\]
§3 给任意阶逆对数展开，把 \(U/L\) 换成 \(U/L^{m+1}\) 并保留相应修正；§4 给如下推论。

* 若 \(k+j\to\infty\)，则 (1) **总有相对渐近**，即相对 Euler 主项之比趋 1。不要求两阶同大，允许一边始终为 1。
* 假设 \(k+j\to\infty\)，则
\[
     Q_X(k,j)-kj=o(1)\ \Longleftrightarrow\ kj(k+j)=o(L),\qquad
     Q_X(k,j)/(kj)\to1\ \Longleftrightarrow\ k+j=o(L).                 \tag{2}
\]
若 \(kj(k+j)/L\to c<\infty\)，则 \(Q_X(k,j)-kj\to\mathfrak b c\)，
\[
     \mathfrak b=-\gamma-\log2+
      \sum_{p>2}\frac{\log p}{(p-1)(p-2)}\ \in(-.412,-.409).
\]
同阶 \(k=j\sim tL^{1/3}\) 时绝对偏差趋 \(2\mathfrak b t^3\)。若一端 \(j=1,\ k\sim t\sqrt L\)，则趋 \(\mathfrak b t^2\)，与 [LD16](../../round91/long-divisors/coupon.md) 的单端结果吻合。以上 \(t>0\) 固定。

## 2. 移动双阶先回真正的零频

令 \(s_x=\log x,\ t_x=\log(x+h)\)，不是主式中的 s,t。记
\[
 Z_{k,j}(x)=\sum_{(d,e)\mid 2}\frac{\mu(d)\mu(e)}{[d,e]}
       (1-\log d/s_x)_+^k(1-\log e/t_x)_+^j .
\]
则任意 \(B>0\) 有
\[
        Q_X(k,j)= H^{-1}\int_X^{2X} Z_{k,j}(x)dx+
                O_{\rho,\sigma,B}(E+L^{-B}).                         \tag{3}
\]
证明。对每一轴，\(k=1\) 取 \(a=1\) 的单位原子；否则用
\(w_k(a)=k(k-1)(1-a)^{k-2}\) 在 \([0,1]\) 积分，因
\(\int w_k(a)(a-u)_+\,da=(1-u)_+^k\) 对 \(u\ge0\) 成立。因而 (3) 的差是 [LD18 §3](corner.md) 的 \(\Delta_X(a,b)\) 对这两测度的积分。以下只需 \(k,j\le L^2\)。若任一阶越过 \(L^2\)，先截于 \(L^2\)：所有 \(d\ge2\) 上相应权都 \(\ll e^{-c L}\)，原和用 \(\sum_{n\le3X}\tau^2(n)\ll XL^3\)，零频用 \(\sum1/[d,e]\ll L^2\)（限 \((d,e)\mid2\) 与 \(d,e\le3X\)），故误差任意对数省；新 E 也小于任意固定逆对数。

**积分上界。** 两整段有
\[
       \int_0^1\int_0^1|\Delta_X(a,b)|\,da\,db\ll1,\qquad
       \int_0^1\big(|\Delta_X(1,b)|+|\Delta_X(b,1)|\big)\,db\ll1.     \tag{4}
\]
零频由 LD18 §3 (6)。第二式原和由 LD16 §2 (5) 的真素上包，两端超一次素幂计 \(\ll X^{1/2+o(1)}\)，反向平移固定端点也不影响；\(\Delta_X(1,1)\ll1\) 由初等双素上筛。第一式原和用 [LD17 §2 (5)](dual.md) 的 \(N(t)\) 估计，现须包括偶数。具体地，偶 t 只把**奇**小素列入 r，故仍 \(G_*(r)=\prod p/(p-2)\)，\(d_0\) 额外允许一枚 2，候选数至多 \(2^{2u+1}\)；\(F_r\) 平移估计、(6) 的 r 和及跨层 f 估计不变。两指定小素积 \(rf,r'f'\) 均奇且互素，所用 [R90r §3 (6)](../../round90/repository/power-records.md) 上筛只查奇素的两根，改为全体整数作上界也成立（或 n 换 \(2n'\) 后 h 换 \(h/2\)，奇素处仍互异）。故 \(\sum N(n)N(n+h)\ll H\) 对全样本成立，由 Cauchy 得 (4)。并不声称移动 k 下偶数贡献为零。

**已付区。** 记 \(P=\max(a,b),S=\min(a,b)\)。取充分小固定 \(\delta>0\)，在
\[
 \{S\le .5-\delta\}\ \cup\
 \{10P+5S\le8-\delta,\ 243P+146S\le207-\delta\}
\]
有 \(\Delta_X\ll_{\delta,B}L^{-B-5}\)。第一块由 LD19 (1)。第二块若 \(P+S\ge1\) 用 LD18 (5)；否则只须补 \(S>.5-\delta,\ P<.5+\delta\)，这时在 LD18 证明中将两轴都以上限 .51 代入非零频估计即可：该估计只用了有界的轴权、单调扩大内部 dyad 上限，两严格余量俱在，未要求真实 dyad 的乘积大于 X。令 \(\delta<.005\) 即可。两测度总质量 kj 至多 \(L^4\)，故可积。

**未付区。** 照 LD19 §4，\(\delta\downarrow0\) 时该区闭极限内 \((1-a)(1-b)\le.225,\ \max(1-a,1-b)\le.5\)。由紧性，先在 .225 与 \(\rho\) 之间、.5 与 \(\sigma\) 之间各取一个内部常数 r,s，再取 \(\delta\) 使整个余域分别由 r,s 上界。若 \(2\le k\le j\)，则
\[
             w_k(a)w_j(b)\ll k^2j^2 r^{k-2}s^{j-k}
                            \ll_{\rho,\sigma} E .
\]
反序相同。若 \(k=1,j\ge2\)，则在余域 \(w_j(b)\ll j^2s^{j-2}\ll_{\rho,\sigma}E\)。两者都为 1 价为常数。因此由 (4) 得 (3)。

## 3. 任意阶保留有限长度偏移

令 \(P_0(r)=1\)，递推多项式
\[
 mP_m(r)=\sum_{q=1}^m\left(1-\frac{q r}{q+1}\right)P_{m-q}(r),
 \qquad P_m(r)=\sum_{i=0}^m p_{mi}r^i .
\]
注意与截点 P 无关。对光滑函数定义算子（幂在微分之外）
\[
 \mathcal D_m^{s}=\sum_{i=0}^m p_{mi}s^i(-\partial_s)^{m+i},
 \quad \mathcal D_1^s=-\partial_s-\tfrac12s\partial_s^2,\qquad
 W(s,t)=F(s,t)/(st).
\]
对每个固定整数 \(m\ge0\)，有
\[
 \boxed{\displaystyle
 Q_X(k,j)=\frac1H\int_X^{2X}
   \left.st\sum_{a+b\le m}\frac{\mathcal D_a^s\mathcal D_b^t W(s,t)}
        {s_x^a t_x^b}\right|_{s=k/s_x,\ t=j/t_x} dx+
   O_{\rho,\sigma,m}(U/L^{m+1}+E).}                                  \tag{5}
\]
不截 \(k,j\)，微分在代入前做。对超大 k，\((1-u)_+^k\) 的点估不能用一个随 k 无界的 Taylor 常数。

证明。写 \(V(v)=\sum_{d\le e^v}\mu(d)/d\)（\(v\ge0\)），则 \(V(v)\ll_A(1+v)^{-A}\) 对每个 A，[LD19 (3)](complement.md) 及分部即给。对 \(l\asymp L,z\ge0,s=k/l\)，从 \(0^-\) 部分求和有
\[
 \sum_{d\ge1}\frac{\mu(d)}d\left(1-\frac{z+\log d}{l}\right)_+^k
   =s\int_0^\infty V(v)\left(1-\frac{z+v}{l}\right)_+^{k-1}dv .
\]
\(k=1\) 时右边的零次幂读作严格正部支撑指标。对 \(x\ge0,r=kx,\ k\ge1\)，
\[
 \left|(1-x)_+^{k-1}-
      e^{-r}\sum_{a=0}^m x^aP_a(r)\right|
       \ll_m x^{m+1}e^{-r/2}.                                      \tag{6}
\]
在 \(x\le1/2\) 把 r 当独立参数，展开
\(e^{-r}(1-x)^{-1}\exp(-r\sum_{q\ge1}x^q/(q+1))\)，各导数至 \(m+1\) 阶由 \(O_m((1+r)^{m+1}e^{-r})\) 控制；取对数后微分正给递推。其余区 \(k\ge2\) 用 \((1-x)_+^{k-1}\le e^{-r/2}\)，\(1\le k<2\) 只在 \(r<2\) 才可能非零；多项式部分由指数直接付。

代回后第 a 项（不含 \(l^{-a}\)）为
\[
 s\mathcal D_a^s\frac{e^{-s z}}{s\zeta(1+s)}
  =s\int_0^\infty V(v)e^{-s(z+v)}(z+v)^a P_a(s(z+v))\,dv .
\]
其绝对值 \(\ll_a\min(s,1)(1+z)^a\)，(6) 总误差
\(\ll_m l^{-m-1}\min(s,1)(1+z)^{m+1}\)；在 \(s\le1\) 用 V 的各矩，在 \(s>1\) 用有界性和指数。再按 G 反卷积，令
\(G(s,t)=\sum g_{uv}u^{-s}v^{-t}\)，则
\(\sum|g_{uv}|(uv)^{1/4}<\infty\)（奇素首偏差 \(O(p^{-3/2})\)）。取两端 \(z=\log u,\log v\)，所有固定阶矩都绝对可和；两轴相乘再弃总阶 \(>m\) 者，误差按 \(Z_{k,j}(x)\) 计为
\(\ll_m L^{-m-1}\min(s,1)\min(t,1)\)。这一反卷积确实产生 \(\mu(d)\mu(e)1_{(d,e)\mid2}/[d,e]\)，尤其 \(2\mid d,e\) 的系数为 \(1/2\)，不是 \(1/4\)。代入 (3) 得 (5)。

\(m=0\) 时，\(|F|+|sF_s|+|tF_t|\ll\min(s,1)\min(t,1)\) 由上述积分式加一阶微分即得。两个分母换回 L，误差 \(O(U/L)\)，故得 (1)。

## 4. 尺度、严格偏移和验证入口

记 \(D=\sum_{p>2}\log p/((p-1)(p-2))\)。则
\(G(0,0)=\mathfrak S,\partial_s\log G(0,0)=D-\log2\)，t 同；故 W 在原点解析，
\[
        W(s,t)=\mathfrak S\{1+\mathfrak b(s+t)+O((s+t)^2)\}.
\]
由 (5) 取 \(m=1\)，当 \(k+j=o(L)\) 时
\[
 Q_X(k,j)=kj\left\{1+
 \frac{\mathfrak b(k+j-2)-2(2\log2-1)}L
       +O_{\rho,\sigma}\big((k+j)^2/L^2\big)\right\}
       +O_{\rho,\sigma}(E).                                         \tag{7}
\]
这里 \(\mathcal D_1 W(0,0)=-\mathfrak S\mathfrak b\) 两次，另两项来自 \(X^{-1}\int_X^{2X}\log(x/X)dx=2\log2-1\) 及 h 的有界位移。此式不识别固定 k,j 的 \(1/L\) 次项，因为当时还有 E。

为证必要性，先注意 \(F(s,t)\asymp\min(s,1)\min(t,1)\)：G 上下有正常数，\(\zeta(1+s)\asymp1+1/s\)。而 \(W(s,t)<\mathfrak S\) 对非负、非同时为零的参数严格成立（坐标轴取解析延拓）。确实，令 \(A_p=p^{1+s}-1,B_p=p^{1+t}-1\)。每奇素对 \(\partial_s\log G\) 的贡献为
\[
      \frac{(A_p+1)\log p}{A_p(A_pB_p-1)}
     \le p^{-s-t}\frac{\log p}{(p-1)(p-2)} .
\]
先固定 s 用 \(A_pB_p-1\ge p^t(A_p(p-1)-1)\)，再令 \(t=0\) 使用同理的 \(A_p\ge p^s(p-1)\)、\(A_p(p-1)-1\ge p^s p(p-2)\)。在 p=2，负贡献的绝对值为
\[
  \frac{(A_2+1)\log2}{A_2(A_2B_2+1)}
      \ge\frac{\log2}{A_2B_2}\ge .81\cdot3^{-s-t}\log2
\]
（[LD16 §4](../../round91/long-divisors/coupon.md) 中 \(3^s/(2^{1+s}-1)\ge.9\)）。所以 \(\partial_s\log G\le3^{-s-t}(D-.81\log2)<.31\)，t 同；\(D<.861\) 和 \(\mathfrak b\) 夹逼见 [LD16 脚本](../../round91/long-divisors/coupon_check.py)。若 \(s,t\le1\)，由梯形上和 \(\log(s\zeta(1+s))\ge\log(1+s/2)\ge s/3\) 及 t 同式，严格号成立。若 \(s\ge1\)，直接由 F 的逐素式 \(F(s,t)\le1/\zeta(1+t)\le t\)，且 \(\mathfrak S>1\)，故 \(W\le1/s\)；t 同理。

现在 \(k+j\to\infty\) 时 E 甚至小于 \(e^{-c(k+j)}\)，(1) 的 Euler 主项 \(\asymp U\)，故有相对渐近。若 \((k+j)/L\) 不趋零，取离零子列，按参数取极限及上述严格号，\(Q_X(k,j)/(kj)\) 不能趋 1。其余情形用 (7) 即得 (2) 与 \(\mathfrak b c\)。\(j=1\) 时在 \(C_1\) 中删去合数素幂（即底数为素、幂次大于一的数），总误差 \(X^{-1/2+o(1)}\)，故前述单端比较属真素轴。

复验：[moving_check.py](moving_check.py) 用标准库分别检验局部 Euler 反卷积、递推多项式反代、两轴 CRT 合项、导数比及有理常数。有限验算不代替各上游解析估计。
