# R92r-A · Chebyshev 补偿：高度二的同一序列，无素且两种扭转均到固定幂

**纸证。** 这是筛信息不足的反测，不是原素数的正下界。先给只用素数定理的整数版；移位假输出另见后稿。令 \(e=\exp(1)\)，用 \(\lambda(n)=(-1)^{\Omega(n)}\)、\(\mu\) 为 Möbius 函数，
\(\Lambda_j=\mu*(\log)^j\) 为固定整数 \(j\ge1\) 的广义 von Mangoldt 权，\(\Lambda=\Lambda_1\)。

## 1. 量词

对每个整数 \(D\ge4\)，令
\[
          l=D^{-2},\qquad b=eD^{-2},\qquad T=Db=e/D .
\]
存在**同一条**无限序列 \(a_n\in\{0,2\}\)，每个素数 p 都有 \(a_p=0\)，满足：对所有固定
\[
       0<\nu<1-e/D,\quad 0<\alpha<D^{-2},\quad B>0,\quad 0\le y\le x,
\]
一致地
\[
 \begin{split}
   \sum_{n\le y,\ d\mid n}a_n&=y/d+O((x/d)\log^{-B}x) &&(d\le x^\nu),\\
   \sum_{n\le y,\ d\mid n}\xi(n)a_n&=O((x/d)\log^{-B}x)
                   &&(d\le x^\alpha,\quad \xi=\mu,\lambda).
 \end{split}                                                       \tag{1}
\]
隐常数可依赖 \(D,\nu,\alpha,B\) 及所选序列。可取任意子区间；取区间上确界、乘任意固定幂 \(\tau(d)^A\) 再按 d 求和，仍有 \(O_{A,B}(x\log^{-B}x)\)，因 \(\sum_{d\le x}\tau(d)^A/d\ll_A\log^{O_A(1)}(2x)\)。只测零剩余类。另有同表结论
\[
   \sum_{n\le x}a_n\Lambda_j(n)
     =(j-e_j+o_j(1))x\log^{j-1}x,\qquad
    e_1=1,\quad e_j>0,\quad
    e_j\sim \frac{w_D D^D}{D!\,T}\,T^j j^{1-D},                  \tag{2}
\]
\(w_D>0\) 见下。先固定 j 再取 x 极限，最后 \(j\to\infty\)；\(j=1\) 实际 \(O(\sqrt x)\)。特别 \(D=6\) 时 \(\nu=.5469,\alpha=.0277\) 同时可用。给定一般 \(\nu<1\)，取 \(D=\max(4,\lfloor e/(1-\nu)\rfloor+1)\)，可保 \(\alpha=(1-\nu)^2/17\)；这不是一条序列适配所有 \(\nu<1\)。

## 2. 概率一格，整数全部格

记 \(T_D(\cos\theta)=\cos(D\theta)\) 为第一类 Chebyshev 多项式。令
\[
 Q(k)=T_D(1-2k/D^2),\quad Z\sim{\rm Pois}(1),\quad
 m=\mathbb E Q(Z),\quad F(k)=\frac{Q(k)-m}{1-m}.
\]
注意 \(Q\) 在 \(k>D^2\) 可无界，不能用 \(|Q|\le1\) 直接估算整个 Poisson 尾。以下先证 \(m<0\)。

对 \(k=1,2,3,4\)，角度 \(\varphi_k=2D\arcsin(\sqrt k/D)\) 满足
\(2\sqrt k\le\varphi_k\le2\sqrt k(1+k/(4D^2))\)，由 \(0\le t\le1/2\) 时 \((1-t^2)^{-1/2}\le1+3t^2/4\) 积分。因此
\[
         Q(1)<-.41,\quad Q(2)<-.94,\quad Q(3)<-.86,\quad Q(4)<0.
\]
第一项用 \(\cos 2\) 的交错上和，后两项用 \(|\varphi_2-\pi|<.33,\ |\varphi_3-\pi|<.50\)；最后 \(\pi<\varphi_4<3\pi/2\)。在 \(k>D^2\)，
\[
 |Q(k)|\le(4k/D^2)^D,\qquad
 \sum_{k>D^2}\frac{|Q(k)|}{k!}
 \le\frac{(4(1+D^{-2}))^D}{(D^2+1)!}\frac1{1-\exp(1/D)/(D^2+2)}<10^{-8}.
\]
首界由实轴 Chebyshev 闭式；级数比按 \(k\to k+1\) 得到，末界以 \((17/4)^D/(D^2+1)!\) 在 \(D\ge4\) 递减即可。故
\[
 e m\le e-1.41-1.94/2-1.86/6-1/24+10^{-8}<0.
\]
所以在整数区间 \([0,D^2]\) 有 \(|F|\le1,F(0)=1\)，且 \(\mathbb EF(Z)=0\)。Newton 展开
\[
       F(k)=\sum_{r=0}^D(-1)^r w_r {k\choose r},\quad
       w_0=1,\qquad \sum_{r=0}^D(-1)^r w_r/r!=0.                    \tag{3}
\]
这里 \(m=\sum_{r=0}^D\Delta^r Q(0)/r!\) 为有理数，\(\Delta\) 是向前差分。

还需每个 \(w_r>0\)。Chebyshev 方程或递推给出
\[
 Q(k)=\sum_{j=0}^D(-1)^j c_j k^j,\qquad
 c_j=\frac{4^j}{(2j)!}\prod_{i=0}^{j-1}(1-i^2/D^2).
\]
对 \(1\le r\le D\)，\((1-m)w_r/r!=\sum_{j=r}^D(-1)^{j-r}c_j{j\brace r}\)，花括号是第二类 Stirling 数。每个 \(j+1\) 元 r 划分有一对同块，合并这一对，故 \({j+1\brace r}\le{j+1\choose2}{j\brace r}\)。相邻绝对项比最多 \(j/(2j+1)<1/2\)，严格正性成立。零均值和带符号的有限差分都不是“标记数渐近 Poisson”的假设。

## 3. 硬截的真实整数

对 \(n\ge2\)，令
\[
           k(n)=\#\{p\mid n:\ n^l<p\le n^b\},\qquad
           a'_n=1+\lambda(n) F(k(n)).
\]
令 \(a'_1=1\)。不同素数之积至多 n，故 \(k(n)<D^2\)，从而 \(0\le a'_n\le2\)，所有素数均为零。先证 \(a'\) 满足 (1)。在 \(I\subset(X,2X]\) 上逐模证明，d 的上限先以 X 计。展开 (3)，r 枚不同标记素数无序，令 \(R=\prod p_i\le(2X)^T\)。固定 R 后，标记范围等价于把 I 再截成单个区间 \(I_R\)（空积不截），模为 \(q=[d,R]\)。

无号扰动为 \(\sum_{n\in I_R,q\mid n}\lambda(n)\)，由完全乘性和普通 PNT 的 Liouville 版本为 \(O_B((X/q)\log^{-B}X)\)：\(q\ll X^{\nu+T}\)，所以真长度 \(X/q\) 有固定幂，即使截后短也可用前缀差。累加时
\[
       d\sum_R 1/[d,R]\ll_D 1:
\]
\(d\) 中 \(>X^l\) 的不同素因子数有界，其余标记给 \((\sum_{X^l<p\le(2X)^b}1/p)^r=O_D(1)\)。无号基线取整即可。

有号基线对 \(\lambda\) 如上，对 \(\mu\) 若 d 方自由写成
\(\mu(d)\sum_{m\in I/d,(m,d)=1}\mu(m)\)，否则为零。用
\(\mu(m)1_{(m,d)=1}=\sum_{k\mid d^\infty,k\mid m}\mu(m/k)\)。
\(k\le \sqrt{X/d}\) 用 PNT 与 \(d/\varphi(d)\)；余项用
\(\sum_{k\mid d^\infty,k>\sqrt{X/d}}k^{-1}\ll (X/d)^{-1/4}\prod_{p\mid d}(1-p^{-1/2})^{-1}\)，末积 \(X^{o(1)}\)。这里 PNT 均指经典任意对数省版本，\(\lambda=\mu*1_{\rm square}\)。

有号扰动中 \((d,R)=1\)，因为 \(\alpha<l\)。\(\lambda\lambda=1\) 直接取整；\(\mu\lambda=\mu^2\) 时只需 d 方自由，用
\[
 \sum_{n\in I_R,\ dR\mid n}\mu^2(n)
  =\frac{|I_R|}{\zeta(2)}\prod_{p\mid dR}\frac1{p+1}
       +O(\tau(dR)\sqrt{X/(dR)}).
\]
由 \(n=dRv\) 后 v 方自由且与 dR 互素、平方反演和容斥即得。每档 r 的两类误差都为 \(O_D(X^{T}+X^{o(1)}\sqrt{(X/d)X^T})\)，在 \(\alpha+T<1\) 下有幂余量。主项按空间位置 \(v\in I\) 先合并；对 \(j=0,1\) 一致有
\[
 \sum_{\substack{v^l<p_1<\cdots<p_r\le v^b}}\prod_i(p_i+j)^{-1}
   =\frac{(\log(b/l))^r}{r!}+O_{D,B}(\log^{-B}X)
   =\frac1{r!}+O_{D,B}(\log^{-B}X).                              \tag{4}
\]
这是 PNT 分部；重复点及 \(p^{-1}\) 改 \((p+1)^{-1}\) 只费 \(O_D(X^{-l})\)。故 (3) 精确消主项。

回到 (1)，取稍大的 \(\nu'<1-T,\alpha'<l\) 及 \(c<1\) 使 \(c\nu'>\nu,\ c\alpha'>\alpha\)；\(n>x^c\) 合并各倍增窗，以下直接费 \(O(x^c/d+1)\)，可取全部前缀。**无需按模另择序列**。

## 4. 全部固定阶严格亏损，与真实标记的精确系数

普通均值 \(\sum_{n\le x}\Lambda_j(n)=(j+o(1))x\log^{j-1}x\)，且
\[
     \sum_{n\le x}\lambda(n)\Lambda_j(n)
        =c'_j x+O_{j,B}(x\log^{-B}x),\qquad
     c'_j=\frac{(-1)^j}{\zeta(2)}
             \left(\frac d{ds}\right)^j\!\frac{\zeta(2s)}{\zeta(s)}
                           \Big|_{s=1},\quad c'_1=-1 .            \tag{5}
\]
前者从 \(\mu*(\log)^j\) 在首因子 \(\sqrt x\) 处分割：大于者交换求和用 PNT，小于者以积分代替对数幂和，误差 \(O_j(\sqrt x\log^j x)\)。主多项式 \(P_j(y)=y^j-jy^{j-1}+\cdots\)，用 PNT 把 \(\sum_{d\le\sqrt x}\mu(d)P_j(\log x-\log d)/d\) 延至无穷；\(\sum\mu(d)/d=0,\sum\mu(d)\log d/d=-1\)。后者用 \(\lambda\Lambda_j=\mu^2*(\lambda(\log)^j)\)；后因子 \(\le\sqrt x\) 时平方自由计数取主项，误差 \(O_j(x^{3/4}\log^j x)\)，其余及主和补尾用 PNT，得 (5)。

记 \(t=u_1+\cdots+u_r,\quad dM_r=\prod_i(du_i/u_i)/r!\)。
则 \(e_1=1\)，对 \(j\ge2\)
\[
 e_j=j\sum_{r=1}^{\min(D,j-1)}w_r
     \int_{[l,b]^r}
      \left\{\sum_{S\subset[r]}(-1)^{|S|}
                         (t-\textstyle\sum_{i\in S}u_i)^{j-1}\right\}\,dM_r .
                                                                    \tag{6}
\]
大括号是总量 \(t^{j-1}\) 乘以按 \(u_i/t\) 抽 \(j-1\) 次全占 r 箱的概率。各项非负，r=1 项严格正。

为证明 (6)，在倍增窗上展开标记 \(R\mid n\)，令 \(n=Rm\)。有 \(R\ll X^T\) 故 \(m>1\)。若 \((m,R)>1\)，原式与以下展开式的总绝对界都可吸收于 \(O_{D,j}(X^{1-l}\log^j X)\)：固定 R 后计数 \(\le\sum_{p\mid R}2X/(pR)\)，又 \(\sum_R1/R\ll_D1\)；且 \(0\le\Lambda_i(m)\le\log^i m\)，由按 \(\log_m p\) 抽取整除素数、允许空抽的全占概率得。故可先在互素处展开，再补全 m：
\[
  \Lambda_j(Rm)=\sum_{S\subset[r]}(-1)^{|S|}
        \sum_{i=1}^j{j\choose i}
        \big(\log(R/\prod_{s\in S}p_s)\big)^{j-i}\Lambda_i(m).
\]
零次项因 \(m>1\) 消失。乘上 \(\lambda(Rm)(-1)^rw_r=w_r\lambda(m)\)，在 \(I_R/R\) 用 (5)，误差任意对数；\(i\ge2\) 总计 \(O_{D,j}(X\log^{j-2}X)\)。\(i=1\) 的负号来自 \(c'_1\)，按空间位置 v 合并，\(u_i=\log_v p_i\)，用 (4) 的多项式插权版（填入固定幂 \(u_i^\ell\) 逐素分部）即得 (6)。\(r=0\) 按 (5) 单列，\(j=1\) 直接由无素性。合并倍增窗得 (2) 的首式。

最后 \(j\to\infty\)。仅 \(r=D,\ S=\varnothing\) 逼近 T，其余项底数至多 \(T-l\)。该项取 \(v_i=j(b-u_i)/T\)，则
\((t/T)^{j-1}=(1-\sum_i v_i/j)^{j-1}\to e^{-\sum_i v_i}\)，由 \(e^{-\sum_i v_i/2}\) 控制，分母 \(\prod u_i\ge l^D\)。积分给 \(T^{j-1}(D/j)^D/D!\) 的等价式，得 (2) 末式。

## 5. 一条两值序列

各 n 独立地以 \(a'_n/2\) 概率取 2，否则取零。素数处概率就是零。对每个整数 x 和全部 \(d\le x,\ y\le x\)，三种 (1) 的偏差超过 \(\sqrt{x/d}\log x\) 的概率总和 \(\ll x^2 e^{-c\log^2 x}\)（Hoeffding，整数端点即足）。对每个固定 j，(2) 偏差超过 \(\sqrt{x}\log^{j+1}x\) 的概率也可求和。Borel–Cantelli 与可数交集给出所求同一无限序列；由取整和严格指数余量覆盖所有实数参数及 x。

## 6. 与外部问题的对照（不宣称优先）

* Reichardt 的 [源码 L38–73](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L38-L73) 定义 \(R(\nu)\) 和 \(S_k\)，其 A 对**所有** \(\nu<1\) 同时保无号且杀素，另一推论混合后 \(S_1\sim x/2\)，并非杀尽素点；[A′ 与 B，L194–277](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L194-L277) 中 A′ 的有号模为 \(x^{1/(7\log\log x)}\)，B 的固定幂反向推论要求**同一序列**的所有 \(\nu<1\)。本文一经固定 D 就有 \(1-\nu>e/D\)；既不取代 A′，也不反驳 B。对 [Ford 2005，pp.1665–1666](https://ford126.web.illinois.edu/wwwpapers/asymsieve.pdf#page=3) 的进程附言，若 Hooley 条件含 d=1，必须先核全局 (1.5)；此处 (1) 含 d=1。
* 对照 [Aquila 2611.01251v1，Thm 6](https://hexagonmath.org/pdf/2611.01251v1#page=9) 及其后 flat partial converse。其两层线性补偿在普通层 \(\gamma\)、有号层 \(1-\gamma-h\) 给出素点 \(1-h/2\)；本文用有界多项式在整数格上精确归零，**不**在该文 \(h\) 充分小的逼近交界区间。特别本文 \(\nu+\alpha<1\)，不解决跨界问题。本文证明不用上述预印本结论。
* 固定 \(D\) 后每个 \(F(k)\) 可用有理数表示；但 (1)–(2) 是渐近纸证。用 py -3 -B flat_barrier.py 做有限复核：双法重算差分与 Poisson 均值、格上界、率域及层公式 (6)，均不作素数定理或布尔抽样存在性的数值替代。
