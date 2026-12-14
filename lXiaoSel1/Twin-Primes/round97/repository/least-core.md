# R97r-AF · 最小微素配对：边界只看 \(\log\rho\)

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者核）。** 仍是 R97y 的原 \(h=\pm2\) 各自、真 \(P(n+h)\)、原长模权 \(C^*\)、同一 \(H=\mathfrak S_2 X/L^2\)。与 [AE](balanced-core.md) 分立：AE 用仿射整族，AF 只用一个最小微素配对，不需要整族纳入或避 f 的结点。只付下述指定真记录族，不并到 AC 或 AE 的总额，不改真素门。

## 1. 固定原 q 窗、同一 n 与精确配对

取固定 \(0<\kappa<1/3\)，原 \(Y=\exp(L^\kappa)\)，原短长门 \(D\)。固定
\[
 \max(\kappa,.4)<\theta<.5,\qquad \theta<\eta\le\chi<1,\qquad 0<\alpha<1.
\]
在原 \(M_X\) 选一个窗口 \(\mathcal J=(Q_-,Q_+]\)，\(Q_->D\)、\(\log_XQ_\pm\to.5\)、\(\log(Q_+/Q_-)\ll L^\alpha\)。保原 n 粗、平方自由和 \(X<n\le2X\) 的门。在这个窗口只取
\[
 \begin{gathered}
 n=B r A,\quad B=p_1p_2,\quad p_1,p_2,r\ {\rm true\ primes},\\
 v_{p_1}\in(.23,.249],\quad v_{p_2}\in(.251,.27],\quad v_r\in(.49,.51),\\
 1<A\le\exp(L^\chi),\quad P^-(A)>e^{L^\theta},\quad
 \rho=P^-(A)\le \exp(L^\eta).
 \end{gathered}
\]
\(v_d=\log_Xd\)。这里只取 \(q=Bd,\ m=rA/d,\ d\mid A\)，并取其真正满足 \(q\in\mathcal J\) 的记录。两大素和 r 按固定尺度唯一恢复，A 的所有素是 \(X^{o(1)}\)。各记录同一 \(n\)；q 始终合数，m 可为 r，且粗门与最大素排序均不变。AC 监测带顶端若 \(\le e^{L^\theta}\)，两轴也都保持零标记。

固定 \(n\) 后，对 \(a\mid A/\rho\) 配
\[
          q_0=Ba,\ m_0=r\rho b;\qquad
          q_1=Ba\rho,\ m_1=rb,\qquad b=A/(\rho a).
\]
\(a,b,\rho\) 互素。两个记录**若**进窗都要计；只计一个时不擅自加入另一项。因 \(q_0\) 方自由且 \(\rho\nmid q_0\)，从原定义逐项相消，精确为
\[
 \begin{split}
 C^*(q_0)+C^*(q_1)
 &=\mu(q_0)\left(\sum_{d\mid q_0}R(d)^2-2\right)
   -\mu(q_0)\left(\sum_{d\mid q_0}R(d)^2+\sum_{d\mid q_0}R(d\rho)^2-2\right)\\
 &=-\mu(q_0)\sum_{d\mid q_0}R(d\rho)^2 .                          \tag{1}
 \end{split}
\]
两项带的是同一个 \(P(n+h)\) 与同一个 n；不先对 \(C^*\) 取绝对。这里未假定任何大素的指数避开 knots，也未把 (1) 当成逐点具有固定符号（\(\mu(q_0)\) 仍在）。

## 2. 两边只看 \(\log \rho\)，并先配真素才上包

令 \(J_w=1_{Q_-<w\le Q_+}\)。拆成双入 \((C^*(q_0)+C^*(q_1))J_{q_0}J_{q_1}\)，和两单入。单入只可能
\[
         Q_-/\rho<q_0\le Q_-\quad\text{或}\quad Q_+/\rho<q_0\le Q_+ . \tag{2}
\]
第一种是 \(q_0\) 未过下门而 \(q_1\) 入，第二种 \(q_0\) 已入而 \(q_1\) 越上门；若区间重叠，合两笔上包即可。原下端严格、上端可等，故 (2) 正确接住等号。特别宽度由**同一个**配对素 \(\rho\)，不是整个 A。

原 f 延到实线作 \(C^\infty\) 紧支函数，沿 R97y (5)，记 \(d\nu(t)=|\widehat f(t)|dt\)，\(M_t(p)=\min(4,4\pi^2t^2v_p^2)\)，\(W_t(a)=\prod_{p\mid a}(1+M_t(p))\)。由 Cauchy 和原平方自由项的 Fourier 因子，
\[
 \begin{split}
 |C^*(q_i)|&\ll_f 1+\int W_t(a)d\nu(t) \quad(i=0,1),\\
 \left|\sum_{i=0,1}C^*(q_i)\right|
     &\ll_f v_\rho^2\int t^2 W_t(a)\,d\nu(t).
 \end{split}                                                       \tag{3}
\]
确 \(|R(d\rho)|^2\le\|\nu\|\int M_t(\rho)\prod_{p\mid d}M_t(p)d\nu\)；对 \(d\mid Ba\) 合并 Euler 乘积，B 的两因子和单入时的 \(\rho\) 至多付 \(5^3\)。这使 knots 无需另取例外段。余谐价统一
\[
 \sum_{\substack{\mu^2(a)=1\\p\mid a\Rightarrow e^{L^\theta}<p\le e^{L^\chi}}}\frac{W_t(a)}a
      \ll L^{\chi-\theta}(2+|t|)^C,\qquad
 \sum_b\frac1b\ll L^{\chi-\theta}.                                  \tag{4}
\]
素域是 \(e^{L^\theta}<p\le e^{L^\chi}\)，可在 Euler 上包补到全域；\(\prod(1+1/p)\) 给 \(L^{\chi-\theta}\)，\(\sum_{p\le2X}M_t(p)/p\ll\log(2+|t|)\) 给固定频率幂，仍可对 Schwartz \(\nu\) 积分。

固定 p₁,p₂,\(\rho,a,b\) 后令 \(C=B\rho ab\)。r 的窗是 \(X<Cr\le2X\)，\(r\) 真素且 \(P(Cr+h)\) 真素；在任何含这条实际记录的盒 \(X/C\gg X^{.48}\)，所有 \(C\) 的素很大，奇 \(p\mid C\) 的局部补因有界。原两根上筛给 \(O(X/(C L^2))\)。**到这一步**才丢 \(\rho=P^-(A)\)、互素及总 A 乘积条件以放大正求和：仅留 \(\rho\) 自身的窗和 a,b 各在原阈下的素域/单个上限，\(C\) 仍约根号的指数，连扩大后的统一上筛也有效。不会把不合最小素条件的记录加入 (1)；它们只出现在 (4) 的绝对上包。若作 AC 对照，仍保 r 真素，另一边只筛到 Y，再乘原 \(P_Y\ll(\log Y)/L\)，得同一尺度。

对固定 p₁,\(\rho,a,b\)，(2) 给 p₂ 的 log 窗长 \(\log\rho\)，单位 log 格的真素谐估给 \(O((1+\log\rho)/L)=O(v_\rho)\)；双入只用原全窗口 \(O(L^{\alpha-1})\)。p₁ 固定指数带的谐和 \(O(1)\)。把 (3)–(4) 代回真两根价，最后对 \(\rho\) 用
\[
 \sum_{\substack{\rho\ {\rm prime}\\\rho\le e^{L^\eta}}}\frac{v_\rho}{\rho}\ll L^{\eta-1},
 \qquad
 \sum_{\substack{\rho\ {\rm prime}\\\rho\le e^{L^\eta}}}\frac{v_\rho^2}{\rho}\ll L^{2\eta-2}.
\]
得同一 \(H\) 下的整笔**有号**和上界
\[
 \boxed{\quad
 H^{-1}\left|\sum_{\text{本原 q,m 子族}} C^*(q)P(qm+h)\right|
  \ll_f L^{\eta-1+2(\chi-\theta)} + L^{\alpha+2\eta-3+2(\chi-\theta)} .
 \quad}                                                           \tag{5}
\]
参考和也同界，故同一子族的真减参考差亦可付。没有改变原 M 任何不在本族的记录；尽管 q0,q1 可能同一 n，不声称在模值 q 本身上有绝对小量。

## 3. 一组数值与首停

例如 \(\kappa=.2,\ Q_-=\sqrt X e^{L^{11/30}},\ Q_+=\sqrt X e^{L^{.85}},\
 (\alpha,\theta,\eta,\chi)=(.85,.49,.52,.72)\)。单入指数 \(-.02\)，双入 \(-.65\)，整个本族 \(o(H)\)；逐记录在原全窗照上筛只得指数 \(+.31\)。这里 AE 的全族边界指数 \(3\chi-2\theta-1=+.18\)，不能换用其结论。“可删”是实际同权子族，**不是**全长端降价，更不从 AE 再扣同一组记录。结点损失 0（(1) 未用仿射，(3) 只用原光滑 f）。

若最小微素不满足 \(\rho\le e^{L^\eta}\)，或者 \(\eta+2(\chi-\theta)\ge1\)，第一笔单入边界不再付到目标。一般有多枚大的微素而没有可动短 \(\rho\) 时，仍缺 AC 换权后的真有号量。没有重新定义粗门或真素条件来回避。
