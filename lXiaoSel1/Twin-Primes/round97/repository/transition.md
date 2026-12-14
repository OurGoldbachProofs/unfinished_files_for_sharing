# R97r-L · 真近根号行的过渡律：一个有号三标签块与一个反向两标签块

**口径。** 固定 \(h=+2\) 或 \(-2\)，分别成立。沿 [R97ℓ](../lead/annulus.md) 原来的 \(X<n\le2X,\ n+h\) 真素，
\[
 [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h) f(n),\qquad
 H=2\prod_{p>2\ {\rm prime}}(1-(p-1)^{-2})\,X/\log^2 X .
\]
每个大整数 k 固定后才令 X 趋于无穷，再令 k 趋于无穷。下文的极限 c 均指 \(\lim_{k\to\infty}\limsup_{X\to\infty}|\,\cdot-c|=0\)。输入为 R97g,j,k,ℓ 的已述平方及上筛转移，以及 [Maynard I v2，第3页 Cor.1.2](https://arxiv.org/pdf/2006.06572v2#page=3)。不以普通形状预测为输入。

## 1. 两项可以直接放回原式的子和

在 R97ℓ 的高阶项
\[
 Q^{\rm hi}(n)=-1_{\mathcal D_k(n)}
      \sum_S b(x|_S)\,{\cal W}_{u_S/4}(x|_{S^c}),\quad
 \mathcal D_k=\{\mu^2(n)=1,\ k+2\le\Omega(n)\le80k,\ \min x_j>e^{-14k}\},
\]
\(x_j=\log_n p_j\) 为 n 的各素因子指数，S 非空，\(\beta=x_S=\sum_{j\in S}x_j<1/2,\ u_S=1/2-\beta,\ w_S=\log(1/(2u_S))\in I_k=(k/25,16k/5]\)。\({\cal W}_a(y)=|\sum_{A\subseteq [\# y]}(-1)^{|A|}(1-y_A/a)_+|^2\)，b 是 [R97j (4)](../lead/volterra.md) 的原递推，不加秩衰减。所有子和都按 **(n,S) 事件** 计，保留原来的负号；不是不同 n 的去重计数。

令 \(Q^{(i)}\) 仅留 \(|S|=i,\ k-i-1<w_S\le k-i+1\)，并把 S 中指数升序排好。两种选择各用下列限制：
* \(i=3\)：第一枚 \(x\in(.09,.099]\)，第二枚 \(y\in(.14,.20]\)；
* \(i=2\)：第一枚仍在 \((.09,.099]\)。

则
\[
 \begin{split}
 [Q^{(3)}]&\longrightarrow
 -4\int_{.09}^{.099}\int_{.14}^{.20}
          \frac{dy\,dx}{xy(.5-x-y)}
       =-.57607556\ldots,\\
 [Q^{(2)}]&\longrightarrow
 +8\log\frac{.099\cdot .41}{.09\cdot .401}
       =+.94004729\ldots .                                    \tag{1}
 \end{split}
\]
更一般地，把各窗中心移到 \(k-i+v\sqrt{k}\)，任意固定实 v，右端均乘 \(2\Phi(v)\)，其中 \(\Phi\) 为标准正态分布函数。**中心处保留的恰是全平方主项的一半**，不是用贡献行数占一半作假设。若只提走三标块，R97ℓ (1) 中其余含低阶的合项须与 \(+.57607556\ldots\) 比较；再提走两标块，比较点反而为负。没有估掉其余项，不宣称新正下界。

## 2. 广义过渡与误差归一

用 R97j 的倒数切片 \(d\mu_i^\beta=\prod_{j<i}dx_j/(i!\prod_{j\le i}x_j)\)，末坐标为差额。固定每个 k 的一组有限分段的对称形状集 \(\mathcal A_i\)，\(1\le i<80k\)，在 \(\beta=.5-u,\ u=e^{-w}/2,\ w\in I_k\) 上。其边界在全形状体积下零测，且每个允许的首向量至少有一个**子集和**在 \([k^{-2},.099]\) 内（例如一枚素标签；可以是合数因子）。记
\[
 A_i^\circ(w)=\int_{\mathcal A_i}b\,d\mu_i^\beta,\quad
 E_i^\circ(w)=\int_{\mathcal A_i}|b|\,d\mu_i^\beta,\qquad
 {\cal B}=4\int_{I_k}\sum_i E_i^\circ(w)\,dw .
\]
若 \(Q^\circ\) 在高阶和中只取这组首向量，则
\[
 \limsup_X\left|[Q^\circ]+4\int_{I_k}\sum_i
     A_i^\circ(w)\Phi\left(\frac{w+i-k}{\sqrt w}\right)dw\right|
 \ll \frac{\log k}{\sqrt k}\,{\cal B}+e^{-k/80}.                  \tag{2}
\]
式中可把 b 换成 \(|b|\)。相对于**同组全平方绝对价** \(\mathcal B\) 的误差，不能不带 \(\mathcal B\) 施于所有秩。实质上过渡项比较可在每个首向量乘数 t 上先取绝对误差再和，只有最后把 t 主项换成连续积分才需合计。此处绝非逐 t 相对素数定理。

具体取奇方自由 \(t=\prod_{j\in S}p_j,\ i=\Omega(t),\ P^-(t)>P_{81k}\)（前 \(81k+1\) 枚奇素中最大者），在 t 上先用 \(\log_X\) 而非 \(\log_n\) 定义首向量、\(\beta,u,w,\mathcal A_i,b_t=b(\log_X p:p\mid t)\)。令 \(m=n/t,\ Z_t=X^{u/4}\)，取 [R97g §2](../lead/recursive.md) 不含 3 的真平方 \(W_t\)，即排除 \(6t\) 的素因子；写
\[
 \mu_t(f)=[1_{t\mid n,\,3\nmid n}W_t(m) f(n)],\qquad
 g_t=\frac4{u\phi(t)}\prod_{p\mid t}\frac{p-1}{p-2}.
\]
这是非负测度。R97j (11)–(12) 给出
\[
 \sum_t |b_t||\mu_t(1)-g_t|=o_X(1),\qquad
 \sum_t |b_t|g_t\longrightarrow{\cal B} .                         \tag{3}
\]
这里采用辅助阶 \(81k\)。首向量固定 k 下 \(u\) 有正下界，b 有界；遇到一个小坐标 \(x_r\)，由 R97ℓ §2 及 b 递推有 \(|b|\ll_k\min(1,x_r/u)\)。故可在原系数换 b 前后均用几何平均付小坐标的尾；内切上即 Mertens，支持带边界可去。若权再乘任意固定 k 的有界连续函数，例如 (2) 的 \(\Phi\)，两式按同样方式成立。

## 3. 加上 100k 个槽的真实素数轴

置 \(c=k^{-4},\ M=100k\)，\(N_t=\#\{p\mid m:p\nmid t,\ Z_t<p\le X^c\}\)（各 p 为素数），\(\lambda_t=\log(4c/u)=w+\log(8c)\)。k 充分大使 \(0<u/4<c\)、\(k/50\le\lambda_t\le3.2k\)。对 \(0\le j\le M\) 有
\[
 \sum_t |b_t|\left|\mu_t\left(\binom{N_t}{j}\right)
                      -g_t\lambda_t^j/j!\right|=o_X(1).             \tag{4}
\]
展开平方的两内因子 r,s，先合成 lcm，另有 \(3\nmid n\) 的两分支。若 \(d\) 为所选 j 枚不同标的积，模数为
\[
       q=t [r,s]_{\rm lcm}d\,3^\iota,\qquad
       \iota=0,1,\quad q\le3X^{1/2-u/2+100/k^3}.
\]
这里 r,s 与 \(6t\) 互素，且标都大于 \(Z_t\)，所以外面 t、d 与平方 lcm 彼此互素。用 Maynard 所引推论，\(\delta'=\eta=1/(8k^2)\)，\(a=h\)（固定、与所有 q 互素）。对两个**共同**端点 \(x'=X+h,2X+h\)，有
\[
 q\le(x')^{1/2+\delta'},\quad
 (x')^{2\delta'+\eta}<t_0<
 (x')^{\min(.1-7\delta'/5-\eta,\;.5-19\delta'-\eta)}
\]
其中 \(t_0\mid t\) 是形状集所给因子；不对任选 \(t_0\) 另记次。原因是 \(100/k^3<1/(8k^2)\)，\(3/(8k^2)<1/k^2\)，上限严格大于 .099。参数还满足 \(\eta<(1-42\delta')/4\) 和 \(\delta'<1/42\)。这些均按 k 固定再取 X 大。

原推论给所需模的绝对误差和 \(O_{k,A}(X\log^{-A}X)\)，不要求每模不同端点。每模重数至多 \(2\tau(q)^2 3^{\omega(q)}\le 2\tau(q)^4\)，先取 t,d 两除数再拆 lcm，平方内系数至多 1。以单模粗误差 \(O(X\tau(q)/q)\) 做 Cauchy，\(\sum_{q\le X}\tau(q)^9/q\ll(\log X)^{512}\)，足以在乘 b 后除 H 而为 \(o_X(1)\)。这一步允许每个 t 独立选择误差符号。主项因子为原平方主价乘 \(\sum_d1/\phi(d)\)；Mertens、\(\sum_{p>Z_t}1/p^2=o_X(1)\) 及排除至多 \(80k\) 个 t-素，给后者 \(\lambda_t^j/j!+o_X(1)\)，固定 k 一致。由 (3) 得 (4)。

有限容斥：对 \(0\le v<M\) 在反演 \(\binom{N_t}v\sum_{j\ge v}(-1)^{j-v}\binom{N_t-v}{j-v}\) 中截至 \(j<M\)。误差至多 \(\binom Mv\binom{N_t}M\)，而 \(v\ge M\) 的总尾由 \(\binom{N_t}M\) 控制。对 Poisson 模型也照做。先取 X 极限，由 (4) 得
\[
 \limsup_X\sum_t|b_t|\sum_{v\ge0}
 \left|\mu_t(1_{N_t=v})-g_t\,{\rm Pois}_{\lambda_t}(v)\right|
 \le 2\left(\frac{2e\cdot3.2}{100}\right)^{100k}{\cal B}
 \ll e^{-100k}{\cal B}.                                            \tag{5}
\]
这是标记数的结论，还不是商总阶。特别不能把平方内所有小素当作不存在。

## 4. 补回商的两端与真截面

先在各 t 用 \(\mu_t\) 的全测度。对 \(k+2\le i+\Omega(m)\le80k\) 用真方自由和最小指数门截回 \(\mathcal D_k\)，以及把 b、端点与平方换回 \(\log_n\) 版时，用 [R97ℓ §§2–4](../lead/annulus.md) 的紧集转移，具体如下。

1. 先去任一侧的指数 \(<\epsilon\) 再令 \(\epsilon\downarrow0\)，首侧由 (3) 的几何平均，商侧由 R97j §4 条件平方估计（\(\epsilon<\min u/4\)）使代价趋零；重复素在紧集上用整数计数。此时各阶有界，R97g (7) 给一致平方逼近，并可去 \(\log_X\) 与 \(\log_n\) 之间位移的零测边条。与 \(3\nmid n,P^-(t)>P_{81k}\) 不合者在最终形状截断内为空。实际删去 \(i+j>80k,\ j=\Omega(m)\) 由 R97ℓ (3),(4),(8) 的非负尾界付 \(O(e^{-k/80})\)：在整个 \(w\le16k/5\) 区间，指数为 \((13/2+1/3)16k/5-80k\log(4/3)\)。再删最小指数 \(\le e^{-14k}\) 的部分，由该稿 (13) 仍仅 \(O(e^{-k/80})\)。删失界是整域非负价，故可在任意首侧子域与标记事件上沿用。以上是用**全**测度作近似时的损失，\(i+j<k+2\) 留待 (5) 处理，未称它很小。

2. 在剩余行上，\(j-N_t\) 是商中指数 \(\le u/4\) 或 \(>c\) 的个数。令 \(\rho=4/3\)。将 R97ℓ (3) 里的商切片带上 \(\rho^{j-N_t}\)，其全阶和满足
\[
 \sum_{j\ge1}\int {\cal W}_{a}(y)
     \rho^{\#\{r:\,y_r\le a\ {\rm or}\ y_r>c\}}d\mu_j^{1/2+u}(y)
                 \ll u^{-1}c^{1-\rho},\quad a=u/4 .               \tag{6}
\]
复核 R97j (6) 和 R97k (11) 的两帐篷证明：在 \(s=1/2+u\) 上以 \(\sum y_r/s=1\) 消掉一个倒数因子，末位标权至多 \(\rho\)，按末位是否入子集分两个平方。其余 \(y_r>a\) 者不进平方里的非零子集（末位取补集时只对活跃的 \(y_r\le a\) 取补），固定这些大坐标时第二帐篷中心已定。大坐标放开独立盒后，只付
\(\exp(\int_a^c dy/y+\rho\int_c^1dy/y)=a^{-1}c^{1-\rho}\)。
小坐标全给 \(\rho\) 的两频 Fourier 上包仍是 R97k (11)：两频同 dyad T 费 \(O(T^{2\rho-3})=O(T^{-1/3})\)，相离频带费 \(O(T^{\rho-2})\)，均可和。先在所有坐标远离零时放开正积分，再单调延伸。这给 (6)。这里切片积分不曾按大坐标数计一份额外阶乘。

取 \(J=\lceil32\log k\rceil\)。由 R97ℓ (3) 的带条件大素双根上价与 (6)，\(j-N_t>J\) 的整组绝对误差上极限
\[
 \ll (80k)^2\rho^{-J} c^{1-\rho}
         \int_{I_k}\sum_i E_i^\circ(w)\,dw \ll k^{-5}{\cal B}.
\]
标的上下端均可在紧集上先按零测面处理，(6) 只用于上包；没有把 \(\rho\) 乘到中间全部坐标上。

3. 因 \(N_t\le j\le N_t+J\)（去掉上述部分后），真高阶事件夹在 \(N_t\ge k+2-i\) 和 \(N_t\ge k+2-i-J\) 之间，(5) 可用。Poisson 参数 \(\lambda_t=w+O(\log k)\asymp k\)，两个尾概率均为
\(\Phi((w+i-k)/\sqrt w)+O((\log k)/\sqrt k)\)，全 t 一致。此处普通 Poisson 正态误差 \(O(\lambda^{-1/2})\) 也可直接由 Stirling 得到：标准化坐标 \(|z|\le\lambda^{1/10}\) 上相对格密度误差 \(O((1+|z|^3)/\sqrt\lambda)\)，尾由六阶中心矩 \(\lambda+25\lambda^2+15\lambda^3\) 处理；取整误差同阶。至此每 t 的有向夹逼按 \(|b_t|\) 求和，继而 (3) 转连续即 (2)。

回到 (1)。三标末坐标为 \(.5-u-x-y\)，对 k 足够大恒大于 .20；各非空真子集被删后，余下每个坐标都至少是当时余量的四分之一，因为 \(.09=(.5-.14)/4\)，其余不等式更松。二标亦同。故每个递归平方为 1，有限差分反演给 \(b_i=(-1)^{i-1}4\beta(1-\beta)\)（在这里 i=2,3）。对 \(w=k-i+v\sqrt k+O(1)\) 此值趋于 \((-1)^{i-1}\)，正态因子趋于 \(\Phi(v)\)，\(\mathcal B\) 有界。升序消去切片的 \(1/i!\)；宽二、主价四和 \(\Phi(0)=1/2\) 相乘给 (1)。这两项都是原本**无缩放**的真实有号和，外部的负号不可忘。

## 5. 无特殊因子假设的低秩两翼

另有一项 **绝对** 去除，不靠中心律。令 \(m=\lfloor k/200\rfloor\)，保留 \(|S|=i\le m\) 的所有形状，**不要求** t 有上述因子。记 \(Q_{\le m,J}\) 为 §1 高项限于 \(w\in J\)；记 \(A_i(w)\) 为不限 \(\mathcal A_i\) 的切片。则
\[
 \begin{split}
 \limsup_X [\,\text{在 }I_k\cap\{w\le.7k\},\ i\le m
         \text{ 的高项各事件绝对值和}\,]&\ll e^{-k/80},\\
 \limsup_X\left|[Q_{\le m,(1.4k,3.2k]}]+4
       \sum_{1\le i\le m}\int_{1.4k}^{3.2k} A_i(w)\,dw\right|&\ll e^{-k/80}.
                                                                    \tag{7}
 \end{split}
\]
第二行的主项不能也删除。两端皆使用平方样本的原阶条件，不是先在 k 的极限里认定所有 i 都固定。对 \(r=.001\)，R97k (4) 给 \(\sum_jr^j\kappa_j\le4r\)，故由 R97j (7) 迭代
\[
 \sum_i r^i E_i(w)\le(4r+2r^2)e^{4rw}.
\]
前段只计 \(i+j\ge k+2\)，插入 \(\rho^{i+j-1-k}\ge1,\ \rho=7/5\)；后段由全平方价减去 \(i+j\le k+1\)，对去掉的低端插入相同幂，\(\rho=3/4\)。全平方主项与上端 80k、最小坐标去除依 §4 第一步。两段的目标绝对误差由 R97ℓ (3) 及 R97j (6)、R97k (11) 均至多
\[
 Ck^2\rho^{-k}(\rho/r)^{k/200}
       \int_J\exp((\rho-1+4r)w)\,dw .
\]
取端点的指数每 k 分别为
\(-\log(1.4)+\log(1400)/200+.404\cdot.7<-.0174\)，
\(-\log(.75)+\log(750)/200-.246\cdot1.4<-.0236\)，足以吸收多项式。这里的技术界只解决两个翼；(2) 的中段仍缺不含适中因子的 t，并且 \({\cal B}\) 可随 k 很快增大。**未证**整项的过渡误差为 \(o(1)\)，更没有把任意一项真负价单独扣作孪生下界。

配套 [transition97.py](transition97.py) 以有理区间复核 §1 常数、两翼方向、Maynard 阶数及阈值换算；有限格不作为极限依据。
