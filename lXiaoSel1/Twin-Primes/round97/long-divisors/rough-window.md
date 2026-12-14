# LD66 · 固定幂粗的原长模，及根号右侧一段的真有号价

## 1. 两个顺序及结论

用 [R97y](../lead/deconvolve.md) 的 \(P=1_{\mathbb P}, h=\pm2\) 逐向，\(L=\log X,\ v_r=\log_X r,\ H=\mathfrak S X/L^2\)，
\(\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\)，
\([F]=H^{-1}\sum_{X<n\le2X}P(n+h)F(n)\)。固定 [R97r §2](../lead/smooth.md) 的 f，\(g=-f'\)，
\[
 R(r)=\sum_{d\mid r}\mu(d) f(v_d),\
 U_X=[(-1)^\Omega R^2],\
 C^*(q)=\mu(q)\Big(\sum_{r\mid q}R(r)^2-2\Big),\
 \mathcal K_f(u)=\int_0^u g(v)g(u-v)\,dv .
\]
所有分数指数用 X 作底，包括在真子除数处。
改用 \(Y=X^c,\ D_\lambda=\sqrt X\,Y^\lambda,\ c>0,\ \lambda\ge0,\ c(1+\lambda)\le a_0\)，
其中 \(a_0\) 是足够小的绝对数。定义
\[
 M_{X,c,\lambda}=\frac1H
 \sum_{\substack{X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1\\
                  q>D_\lambda,\ q\ {\rm composite}}}
 C^*(q)P(qm+h).
\]
保持 \(m=1\) 和原符号。对每个 c、\(\lambda\) **先固定再取 X 极限**，有
\[
 \boxed{\displaystyle
 \limsup_X|M_{X,c,\lambda}-U_X-\mathcal K_f(.5+(\lambda-1)c)|
         \ll_f c^2(1+\lambda)^4.}                                    \tag{1}
\]
特别 \(\lambda=1\) 时 \(M_{X,c,1}\) 与 R97y 原 \(M_X\) 的差在 limsup 绝对值下为 \(O_f(c^2)\)。
其余参数随 c 选须在 X 极限之前选定。不能将此处的 c 直接换成随 X 移动的 \(L^{\kappa-1}\)。

同一粗门内有真过半价
\[
 \boxed{\displaystyle
 \limsup_X\left|
 \frac1H\sum_{\substack{X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1\\
          \sqrt X<q\le\sqrt X\,Y,\ q\ {\rm composite}}}
 C^*(q)P(qm+h)-c\,J_f\right|\ll_f c^2,\quad
 5.02640<J_f=-\mathcal K_f'(.5)<5.02642 .}                           \tag{2}
\]
这是两次同样本截止相减。符号正，故不是可另行从 (1) 的未改门领取的负项；(2) 内 \(m>1\)，
而 (1) 的两个 \(m=1\) 层精确对消。无 \(M_{X,c,1}\) 已低于所需门的结论。
使用 [R97m](../lead/moment.md)、R97r、[R97y.2](../lead/price.md) 的真平方控制，
及 [LD61](dispersion.md)（含 [R97t](../lead/beyond.md)、[R97u](../lead/nested-transfer.md)、[LD57](nested.md)）
原输入和其逐类证明，不重证外部分布。

## 2. 过半误差：常数 5 只给对数余项，不给 \((1+\lambda)\) 指数

置 \(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))\)。对 \(P^-(q)>Y\) 令
\[
 a_q=\frac LX\sum_{\substack{n\sim X,\ q\mid n\\P^-(n)>Y}}P(n+h).
\]
要用的是
\[
 \limsup_X\frac L{\mathfrak S}\sum_{q\le D_\lambda,\ P^-(q)>Y}
 |C^*(q)|\,|a_q-V(Y)/\phi(q)|\ll_f c^2(1+\lambda)^4.                \tag{3}
\]
若只需每个固定 \(\lambda\) 的 \(O_{f,\lambda}(c^2)\)，沿 \(|C^*(q)|\le 2+5^{\Omega(q)}\)
直接用 LD61 (1) 空记录即可。下面给 (3) 所需的改权细节。

取 f 到实线的光滑紧支延拓（在零左先作仿射），\(d\nu(\xi)=|\widehat f(\xi)|d\xi\)，
傅氏用 \(e^{2\pi i\xi x}\)。写
\(m_\xi(p)=\min(4,4\pi^2\xi^2v_p^2)\)，
\(w_\xi(q)=\prod_{p\mid q}(1+m_\xi(p))\)。
由 Fourier 反演和 Cauchy，方自由 r 上
\(|R(r)|^2\le\|\nu\|\int\prod_{p\mid r}m_\xi(p)d\nu(\xi)\)，故
\[
 |C^*(q)|\ll_f 1+\int w_\xi(q)d\nu(\xi).
\]
可取右侧当非负行权 \(W(q)\)，有固定 c 时 \(W(q)\ll_f5^{1/c}\)。
\(w_\xi\) 次乘，且对 \(1\le b\le1/c\)
\[
 \sum_{P^-(A)>Y,\ P^+(A)\le X^{bc}}
       \frac{w_\xi(A) A^{1/(bcL)}}{\phi(A)}
       \ll b(2+|\xi|)^C .                                         \tag{4}
\]
这是 Euler 积：一次素的 1 部给 b；倾斜增量用
\(\sum_{p\le X^{bc}}(p^{1/(bcL)}-1)/p\ll1\)，
\(\sum_{p\le X} m_\xi(p)/p \ll 1+\log(2+|\xi|)\)
沿 R97y §2，含重用 \(\sum_{p>Y}p^{-2}\)。常数 C 绝对，任意固定多项式可对 \(\nu\) 积分。

具体在 LD61 中去掉 \(e^{d_+/c}\)（保留也可），取 s=1，
\(d=.5-v_q+\tfrac12\max(\{0\}\cup\{v_p:p\mid q,\ v_p\le.002\})\)，
\(l=\lfloor d_+/c\rfloor\)。R97t (3) 的调和和改成
\[
 \sum_{q\le D_\lambda,\ P^-(q)>Y,\ d_+<(l+1)c}\frac{W(q)}{\phi(q)}
       \ll_f c(l+1+\lambda)^2.                                    \tag{5}
\]
若 \(E=c(l+1+\lambda)\le.001\)，写 \(q=AB\) 分隔于 \(X^{.002}\)，则 \(P^+(A)\le X^{2E}\)。
\(B>1\) 时固定其余素后末枚真素在长度 \(\le E\) 的指数带，调和价 \(O(E)\)（X 充分大）；
B 最多 500 枚，权至多 \(5^{500}\)，允许重数。
\(B=1\) 时 \(A>X^{.49}\)，用 (4) 的倾斜另得 \(\exp(-.49/(2E))\ll E\)。
(4) 中 \(b=2E/c\) 积分即够。较大 E 用 \(b=1/c\) 的全价 \(O_f(1/c)\)。

为明确迁移，不把一个有固定 R 的结论形式上换成非乘性权：
* 在 R97u §2 的正部以及 \(l\ge32\) 的负部，按原证明各后选行乘 \(W(q)\)。
  对数任意省项可损 \(O_f(5^{1/c})\)，其余乘 (5) 而不作此损。
  \(m_0=\min(N,\lfloor l/16\rfloor),\, N=\lfloor a/(16c)\rfloor\)
  仍是该稿的起阶（小 l 取 1）。宽 \(\Delta_m\ll c(\lambda+1+m)\)。
  (3) 式右边的预算（指 R97u (3)）在 \(l\ge32\) 各项有
  \(B_{m_0}\) 或 \(\sum_{m\ge m_0}(1+m)^2B_m\) 的阶乘因子；
  \(\ll (C/m)^{2m}\) 吸收 \((l+1)^2\)，封顶后 \(B_N c^{-O(1)}\) 仍任意小幂。
  因 \(LV(Y)\ll1/c\)，乘 (5) 得 (3) 的量级。
* \(l<32\) 的下侧沿 LD61 §3 (4)，若 q 的 \(X^\rho\) 以下部分 \(D\) 重，则用原 Maynard
  基底及差分，同预算；若 \(D<X^{(64+2\lambda)c}\)，仍须另付真实 \(G_{\Delta_1}\)。
  沿 LD61 (5)–(7)，放掉余因子上的权之前先用
  \(W(q)\le 5^{1/\rho}W(D)\)；因余因子为 \(X^\rho\) 粗且 q 小于 X。
  这样在随后的两次上筛中余因子是自由的，无权模上的分散仍适用。
  末尾 D 价由 (4) 的 \(b=64+2\lambda\) 给 \(O_f(1+\lambda)\)，
  余因子 \(O_\rho(c(1+\lambda))\)，墙 \(O(c^2(1+\lambda)^2)\)，再乘 \(LV(Y)\) 即够。
  \(\rho,a\) 沿 LD61 固定，\(a_0\) 预取充分小。所有分布余合并于固定 c、\(\lambda\) 后取极限。
这给出 (3)，未令参数依 X 改变。

## 3. 真平方去小端和普通带内误差

令普通切片
\[
 F_c(u)=\sum_{j\ge1}(-1)^j
       \int_{\min y_i>c}|T_y g|^2\,d\mu_j^u,
\quad
 T_yg=\sum_S(-1)^{|S|}\int_{y_S}^u g(v)dv,
\quad d\mu_j^u=\frac{dy_1\cdots dy_{j-1}}{j!\prod_i y_i},
\]
坐标皆正，和为 u，\(y_S=\sum_{i\in S}y_i\)，首项测度为 \(1/u\)。
由 [R97m (4)](../lead/moment.md) 所有 \(u>0\) 有
\[
 |F_c(u)|\le I_*=\int_0^\infty g^2,\qquad F_0(u)=-\mathcal K_f(u).
\]
在 \(u\in[.25,1]\)，去掉 \(\min y_i\le c\) 的普通**绝对**平方价 \(O_f(c^2)\)。
事实上上节 Fourier 积的同一 Cauchy 上包在每一形状仍成立。
先标一枚 \(y\le c\)，价 \(\int_0^c m_\xi(y)dy/y\ll \xi^2 c^2\)，此处 \(m_\xi(y)=\min(4,4\pi^2\xi^2 y^2)\)。
剩余和 \(s=u-y>.2\)。令 \(B_\xi=\int_0^1 m_\xi(x)dx/x\ll1+\log(2+|\xi|)\)，则
\[
 \sum_{j\ge1}\int\prod_i m_\xi(y_i)d\mu_j^s
 \le \frac4s\sum_{j\ge1}\frac{B_\xi^{j-1}}{(j-1)!}.
\]
即用 \(\sum y_i/s=1\) 消一分母，而先标 y 的排列数只抵一次阶乘。故对 \(\nu\) 积分得所需界。
在 u=1 对真样本先按固定阶固定微端逐箱上筛，再放掉微端和阶上限；
两、三素的最小轴在本项必小，其余沿 R97y.2、[LD65 (3)–(4)](refund-square.md)，
R97r 的高阶及重素真绝对余保证这样取极限合法。由此
\[
 \limsup_X[1_{P^-(n)\le Y}R(n)^2]\ll_f c^2 .
\]
\(p>Y\) 的重素整数数目 \(O(X/Y)\)，固定 c 下粗数至多 \(2/c\) 枚因子，故在粗样本连展开后的任意固定除数幂都可舍。

## 4. 先固定粗度再积分：有一个向左移 c 的中心

平方自由 \(n>1\) 上 \(\sum_{q\mid n} C^*(q)=\mu(n)R(n)^2\)，且 \(R(1)=R(q)=1\)
对所有素 \(q>D_\lambda\) 成立，故长素项恒零。由 (3) 和 §3，全 U 减去短侧后为长合数和，误差取 limsup 绝对值 \(\ll_f c^2(1+\lambda)^4\)，其中短侧要计算的普通模型为
\[
 \frac{L V(Y)}{\mathfrak S}\sum_{q\le X^a,\ P^-(q)>Y}\frac{C^*(q)}{\phi(q)},
 \qquad a=.5+\lambda c.
\]
令 \(\rho_D(t)\) 是 Dickman 函数，\(t<0\) 为零，\([0,1]\) 为 1，
\(t\rho_D'(t)=-\rho_D(t-1)\) 于 \(t>1\)。模型极限恰为
\[
 \frac{e^{-\gamma}}c\left\{-\rho_D(a/c)+
        \int_0^a F_c(u)\rho_D((a-u)/c)\,du\right\}.                \tag{6}
\]
逐 q 拆成 \(q=rd\)（r 是 \(R(r)^2\) 的下标）。去互素、把 \(\phi\) 换成整数自身、去重复素，
固定 c 后误差均 \(o(1)\)，因为每项因子数有界且共享素共付 \(\sum_{p>Y}1/p^2\)。
r=1 的 1 与原 −2 合为 −1。其余 r 贡献就是 \(F_c\)；
d 的有号粗调和和在 \(v_d\le a-u\) 处趋向
\[
 \sum_{j\ge0}\frac{(-1)^j}{j!}
     \int_{t_i>1,\ \sum t_i\le (a-u)/c}\prod_i dt_i/t_i
   =\rho_D((a-u)/c).
\]
固定 c 后只有有限项，Mertens 逐轴换测度（可在联合单形上做，空 d 保原子）。
等式由首段及逐开区间求导后以 \(\sum t_i\) 消一分母，或 [L41 §4](../literature/rim-record.md)。
最后 \(LV(Y)/\mathfrak S\to e^{-\gamma}/c\)。这里绝非把固定粗的截尾 \(\rho_D\) 当成有号系数仍会完全消去。

令随机变量 Z 的密度为 \(e^{-\gamma}\rho_D(t)\) 于 \(t>0\)。
确为概率，均值 1，二阶矩 \(3/2\)：积分方程
\(t\rho_D(t)=\int_0^1\rho_D(t-v)\,dv\) 给非负性、阶乘尾（整数 k 上 \(\rho_D(k)\le1/k!\)），
Laplace 变换 \(D(s)=\int_0^\infty e^{-st}\rho_D(t)dt\) 满足
\[
 D(s)=D(0)\exp\!\int_0^s(e^{-v}-1)dv/v .
\]
由 \(sD(s)\to1\) 与 \(\int_0^s(1-e^{-v})dv/v-\log s\to\gamma\) 得 \(D(0)=e^\gamma\)
（后一极限分部积分即 \(-\Gamma'(1)\)）。在零点微分给两矩。

因此 (6) 的首项与 \(u<.25\) 段皆超幂小。在其余段以 §3 换成 \(-\mathcal K_f(u)\)
只付 \(O_f(c^2)\)；在 \([.25,.6]\) 上二阶导有界，围绕 \(a-c\) 展开，
\(u=a-cZ\) 的一次项消失，越界尾同样付清，故 (6) 等于
\(-\mathcal K_f(a-c)+O_f(c^2)\)。这证明 (1)。

## 5. 斜率的符号与定价

两份 (1) 相减，主价是
\(\mathcal K_f(.5-c)-\mathcal K_f(.5)=-c\mathcal K_f'(.5)+O_f(c^2)\)。
这里 g 从右读于零，不能把 .48 端跳删去。
R97r 的未平滑 \(g_0\) 斜率在 LD52 的 992 个格点及 .48 端向下跳 \(b_i\)，
格点 \(t_i=i/10^4\)，所以 \(g_0(v)=\sum_i b_i1_{0\le v<t_i}\)。
平滑后每次截止变成 \(t_i-T\)，\(0\le T\le10^{-12}\)，所有高度再除以
\(Z_0=1-g_0(0)10^{-12}/2\)。卷积取独立的两份 T。两区间卷积在 .5 的导数为
\(-1\) 当且仅当两长度和超过 .5，否则为零（相等的零测情形除外）。
因间距 \(10^{-4}\)，恰好原长度和 .5 的也不计。故
\[
 J_f=Z_0^{-2}\sum_{i+j>5000} b_i b_j .
\]
补和 \(\sum_{j>5000-i} b_j=g_0((5000-i)/10^4+)\)，首跳按 LD52 公式
\(2w_iY(t_i)/(K Y(.48))\)，末跳用最末斜率除以 \(Y(.48)\)。见同目录 **py -3 -B rough-window66.py** 的有理外舍。
此正价只针对粗门及整个短带，不是逐 q 残差省幂，也非整个长端有号上界。
