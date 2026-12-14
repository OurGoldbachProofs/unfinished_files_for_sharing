# R97r-AB · 有限域半点启发：整数原长模的一整条窄带可去

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者核）。** 把所引的固定偶特征有限域结果作为成立的启发，只搬“分开半点主体和局部边带”的安排。下面真正估计的是 [R97y](../lead/deconvolve.md) 的原整数项：同一 \(h=2\) 或 \(-2\)、同一 dyad、同一平方权和真 \(P(qm+h)\)。一整条位于旧 BFI 起始段之外的窄带是 \(o(H)\)；不另扣主项，不改变 \(2.17586184757\) 的强度。这不是把函数域解析估计照搬到整数。

## 1. 真整带定理

所有记号按 R97y §1。固定 \(0<\kappa,\beta<1/3\)，\(L=\log X\)，\(Y=\exp(L^\kappa)\)，\(D=\sqrt X\exp(L^\beta)\)，\(H=\mathfrak S_2X/L^2\)。\(f,R,C^*(q)=\mu(q)(\sum_{r\mid q}R(r)^2-2)\) 仍按原定义，以 **X** 为对数底。设
\[
 \frac13<\gamma<\frac{1-\kappa}{2},\qquad
 0\le \sigma<1-2\gamma,\qquad
 Q=\sqrt X\exp(L^\gamma),\quad Q<Q'\le Q\exp(L^\sigma).
\]
（例如 \(\gamma=1/3+(1/3-\kappa)/4,\ \sigma=\kappa\)，对每一个原 \(\kappa<1/3\) 都可取。）
定义原和 M_X 的真子带
\[
 M_X[Q,Q']=
 H^{-1}\!\!\sum_{\substack{X<qm\le2X,\ \mu^2(qm)=1,\ P^-(qm)>Y\\
                     Q<q\le Q',\ q\ {\rm composite}}}
                      C^*(q)1_{\mathbb P}(qm+h).
\]
则对每一固定 \(h\) **各自**有
\[
                  \sup_{Q<Q'\le Q e^{L^\sigma}}|M_X[Q,Q']|=o(1).       \tag{1}
\]
不是 \(\sum_q\) 的绝对值。没有要求 \(P^-(q)>X^c\) 或 \(q\) 有既定真标；唯一原粗门仍是 \(Y\)。因 \(\gamma>1/3>\beta\)，\(Q>D\)；\(Q'\ll X^{.51}\) 在固定参数取 X 足够大后成立，所以此带 \(m>1\)。这不排除原 M_X 的其他地方 \(m=1\)。

## 2. 同真素、粗门和合并模的精确回放

令 \(J=2\lceil(\log L)^2\rceil\)。去掉 \(\mu^2(qm)=1\) 只会加入一些 \(n=qm\) 有 \(p^2\mid n,\ p>Y\)；总体 \(O(X/Y)\)。每 n 至多 \(\tau(n)\) 个 q 且 \(\sum_{q\mid n}|C^*(q)|\ll_f \tau(n)^4\)。固定除数矩和 Cauchy 使这一变化为 \(O_A(L^{-A})\)（已除 H，下同）。去掉 “q 合数” 也完全没有误差：在 q 长支上，真素 q 有 \(R(q)=R(1)=1\) 从而 \(C^*(q)=0\)。

保持 \(P^-(q)>Y\)。对 \(P^-(m)>Y\) 用奇素的包含排斥保留至 \(J\) 个不同素。超过 J 个小素的 n 至多
\[
 2X\sum_{\substack{e\ {\rm sf},\,P^+(e)\le Y\\\omega(e)=J}}\frac1e
 \ll X (C\log L)^J/J!.
\]
阈值以上只用含 \(\tau(n)\) 的绝对界，再用 Cauchy 和固定除数矩，仍为任意对数省。偶 q 在原门外，且 \(P(qm+h)=1\) 强制 m 奇；因此只取奇 e。合并模 \(j=qe\) 时 q 是 j 中全体 \(>Y\) 的素部（含重），且 \((q,e)=1\)，所以没有附带拆分重数。令
\[
 \pi_{X,h}=\pi(2X+h)-\pi(X+h),\quad
 E_j=H^{-1}\left|\pi(2X+h;j,h)-\pi(X+h;j,h)-\frac{\pi_{X,h}}{\phi(j)}\right|.
\]
用的是同一固定单位类 \(h\bmod j\) 和同一对公共端点。所有 j 落在
\[
 \mathcal J=(Q,Q'e^{J L^\kappa}],\qquad
 \log(\sup\mathcal J/Q)\le L^\sigma+J L^\kappa.                      \tag{2}
\]
绝不能在分开的 q 或 e 族上逐项收一份 BFI 的加性余。

在 [Fiorilli v1 Theorem 1.2, pp.1–2](https://arxiv.org/pdf/1108.0439v1#page=2)（其所列 BFI III）取 (2) 这个**区间**，而不是从半级一直填到最上端。已实核原文行 102–157：它对该区间内全体与固定 \(a\ne0\) 互素的模数，在共同 x 上给 \(K(\vartheta-1/2)^2 x/\log x+O_A(x(\log\log x)^2/\log^3x)\) 乘区间 \(1/\phi\) 质量，另有一个 \(O_{a,A}(x/\log^A x)\)；\(\vartheta=\log(\sup\mathcal J)/\log x\)，只需 \(\sup\mathcal J\le x^{3/4}\)。对 x 为两端都有 \(\vartheta-1/2=O(L^{\gamma-1})\)；确因 \(\kappa<\gamma\) 且 \(\sigma<1-2\gamma<\gamma\)，(2) 的伸长是 \(o(L^\gamma)\)。又 \(\sum_{\mathcal J}1/\phi(j)\ll1+L^\sigma+J L^\kappa\)，由常用的 \(j/\phi(j)\) 除数展开即可。因而
\[
       \sum_{j\in\mathcal J,\ (j,h)=1}E_j
           \ll_{A,h}(1+L^\sigma+J L^\kappa)L^{2\gamma-1}+L^{-A}
           \ll L^{-\eta}                                         \tag{3}
\]
其中可取任何 \(0<\eta<1-2\gamma-\max(\sigma,\kappa)\)，在 X 充分大后成立，一致于 Q'。这是本段新增的覆盖，来自局部**模区间**，不是一条更强的全模分布定理。

原 C* 不可用一般 \(\tau^A\) 粗权平白乘在 (3)。用已经证明的 [R97y (5)](../lead/deconvolve.md)：
\[
   \sum_{j\le X}F_j^{p_0}/j\ll_{f,p_0}L,\qquad
                 F_j=\max_{q\mid j}|C^*(q)|,
\]
任意先定 \(p_0\ge1\)。整数逐模粗值 \(E_j\ll L^3/j\)；于是
\[
   \sum_{j\in\mathcal J}F_j E_j
       \ll_{f,p_0}(\sum_{\mathcal J}E_j)^{1-1/p_0}L^{4/p_0}=o(1)
\]
明确的量词：令 \(\xi=1-2\gamma-\max(\kappa,\sigma)>0\)、\(\eta=\xi/2\) 吞掉 \((\log L)^2\)。选固定整数 \(p_0\ge 2(\eta+4)/\eta\) 后，真误至多 \(O_{f,\kappa,\gamma,\sigma}(L^{-\eta/2})\)。这里**高矩里的 L 指数始终是 1**：先提出 \(\prod_{p\le X}(1+1/(p-1))\ll L\)，再用 \((1+M_t(p))^{p_0}-1\ll_{p_0}M_t(p)\) 及 \(\sum_{p\le X}M_t(p)/p\ll\log(2+|t|)\)。剩余只是 \(t\) 的固定高次幂，由同一个固定 \(C^\infty\) 紧支延拓的 Fourier 衰减支付。以所举 \(\gamma,\sigma=\kappa\) 为例，\(\eta=(1/3-\kappa)/4\)；\(\kappa\) 越近 \(1/3\) 所需固定 \(p_0\) 越大，不允许 \(\kappa=\kappa(X)\)。未声称任意对数幂省，(4) 中的模型极限差也只称 \(o(1)\)。原 \(\mu(e)\) 权绝对值≤1，真素和主项至此才在每模对照。模型恢复全部 e 的尾项也任意 log 省：用 \((\sum_{2<p\le Y}(p-1)^{-1})^J/J!\) 乘 \(\sum_{q\le 2X}|C^*(q)|/\phi(q)\ll_f L^{O(1)}\)，\(q/\phi(q)\ll L\) 即足够。设 \(S(T)=\sum_{q\le T,\ P^-(q)>Y} C^*(q)/\phi(q)\)、\(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))\)，得到统一的原真素比较
\[
   M_X[Q,Q']=\frac{\pi_{X,h}}H V(Y)\big(S(Q')-S(Q)\big)+o(1).        \tag{4}
\]

## 3. 不重复扣款：同一个边界切片在两端相消

[R97y §§3–4 (7)–(8)](../lead/deconvolve.md) 的**普通整数**卷积是：对任意 \(T=T_X\) 且 \(\log_XT\to 1/2\)，
\[
        L V(Y) S(T)\longrightarrow -\mathfrak S_2\mathcal K_f(1/2).
\]
这里只是从其证明读取范围，并非把 §2 的 BFI 同步外推：微部逆乘子 \(b(k)\) 用 \(\log k\le L^a,\ \kappa<a<1/3\) 即够；截内一律 \(\log_X(T/k)\to1/2\)。中心函数是 \(H_0\)，在每个固定对数长度段用 (8) 的切片，再由衰减价控制外尾。PNT/切片、补除数和该尾界均未要求 \(\log(T/\sqrt X)=O(L^\beta)\)。这也给对所有 \(\log_XT=1/2+O(L^{\gamma-1})\) 的一致性（反证取坏序列）。两端各是一份**同一**常数，(4) 因而 \(o(1)\)；从不再减 \(\mathcal K_f(1/2)\)。故 (1) 可从原 M_X 直接拿走同一子带；原门和完整平方的高阶尾结论均不变。

## 4. 首个断点和有限域对照

用同一 BFI 拍扁从 D 到 Q 的**整段**会令 (2) 的宽变成 \(\asymp L^\gamma\)，(3) 的上包退到 \(O(L^{3\gamma-1})\)（还未收费 C*），\(\gamma>1/3\) 时不能推出 \(o(1)\)。不能把 (1) 给每个窄带的 \(o(1)\) 无速率相加来补这个洞。更长的 q，尤其 \(m=1\) 时 q=n，都不是该带的分布输入。切到 m 当模只能留下 \(C^*(q)\) 在内和里，既不是常系数的原素推进，也不享受无权互补商估计。真正还缺的是这块原长有号合计的同尺度上价，不是一个新常数。

从偶特征稿借的是“先明确同一边界常数，再查 collar 的局部分布”的分工。它的 \(\partial_1=\sqrt{B'}\)、固定余类中 \(W+\pi x^2\) 的纤维和迹论证都依赖偶特征；不能在 \(\mathbb Z\) 用平方线性或把固定 \(q\) 的真素余商当作域上的自由变量。整数原配对
\[
 \sum_{\substack{d\mid n\\d<\sqrt n}}
   (\mu(d)-\mu(n/d))\left(\tfrac12-\log_n d\right)
    =\Lambda(n)/\log n\qquad(n>1)
\]
由 \(\mu*1=0,\ \mu*\log=\Lambda\) 逐点成立，不要求方自由，但这**已在 R86 LD1 (1)**，不是新的费用；这里只把相同的“边带”思想真正代入 R97y 的另一原权 C*，没有换成锐 A 或 .302 采样。

## 5. 原 R97y 独审记录

源码 `00C83507` §§1、4–5 纸核：长素 C*=0、方自由处的除数反演和同一个 X 底；普通末一素的 PNT 与 \(j!\) 去排列、R97m (4) 的反射极性为负；两端平移卷积误差同向扣。重放 `py -3 -B ../lead/deconvolve97.py` (`17E6B012`) 成功：门有向下端 \(2.1758618475747713\)，局部 3493/263、平方自由恒等 79689、长素空 12175；\(-2,+2\) 各 1632/1679 原长合数记录，其中 m=1 为 1048/1056（这些有限样本属原稿，不属 (1)）。未运行 Lean 或有限域程序。
