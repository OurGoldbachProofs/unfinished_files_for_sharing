# R97r-AK · 最小素翻转后的完整远配对与真实顶端

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者审）。** 仍是 [R97y](../lead/deconvolve.md) 原 \(Y=e^{L^\kappa},D=\sqrt X e^{L^\beta},f,R,C^*\)，\(X<n\le2X\)、方自由粗 n、真 \(P(n+h)\)，固定 \(h=\pm2\) 各自，\(L=\log X\)、\(H=\mathfrak S_2 X/L^2\)。固定 \(\kappa<\chi<1,\ T=e^{L^\chi}\)。本稿扩大 [AJ](prefix-quotient.md) 的远配对族，**不重扣 AJ 或 AI**；不称剩余门降低。下面所有对应 q 至少 \(X/T>D\)（固定 \(\beta<1\)），不是近根已付带。

## 1. 二元选族、AJ 的包含及剩余的 m 位置

同一 n 中只取 \(p=P^-(n)\le T\)。写 \(N_0=n/p\)。对任一 \(m_0\mid N_0,\ m_0\le T/p\)，把原两记录 \(m=m_0\) 与 \(m=pm_0\) 成对：
\[
      (q_0,m_0)=(pB,m_0),\qquad (q_1,pm_0)=(B,pm_0),
      \qquad B=N_0/m_0 .
\]
p 依据 n 一次确定，p 与 \(N_0\) 互素，因此配对无重且同一 \(P(n+h)\) 两边共用。若 q_1=B 真素，原不列为合 q，但其权恰为零（\(B>X/T>X^{.48}\)），可无害补回。B 不会为 1。由原平方 Fourier 之前的反演直接得
\[
           C^*(pB)+C^*(B)=\mu(n/m_0)\sum_{u\mid B}R(pu)^2
                         =-\mu(B)\sum_{u\mid B}R(pu)^2.          \tag{1}
\]
注意总符号是 \(\mu(pB)=\mu(n/m_0)\)，**不**统一写成 \(\mu(n)\)；只有 \(m_0=1\) 时恰为 \(\mu(n)\)。绝对价以下只放在原两项已经有号相加之后。

AJ 的 \(A_*=p A'\le T\) 且 \(A'\mid N_0\)。任一 AJ 的 \(m\mid A_*\) 去 p 得 \(m_0\mid A'\)、\(m_0\le A'\le T/p\)；反之与它成对的乘 p 项仍 \(m\mid A_*\)。所以 AJ 每一记录已按同一 n 完整纳入本稿，重叠是**整对**。本稿还允许 \(m_0\) 含前缀外素，未再修剪真样本。

完整的未配记录是：

* 若 \(P^-(n)>T\)：原 \(m\le T\) 仅 \(m=1\)，取合 q=n；全部保留。
* 若 \(p=P^-(n)\le T\)：所有 **含 p** 的 \(m\le T\) 都已有伴侣。未配恰是 **\(p\nmid m,\ T/p<m\le T\)**，\(p\mid q=n/m\)。不能把此顶端写成含 p 的 m 或把其中 p 随意再换腿。
* \(m>T\) 全不动。若 \(p\le T\)，\(m_0=1\) 一定已配，故所列原 \(m=1\) 没漏；没有宣称这笔的**单独**有号和已估。

## 2. 真两根之后的全配对 \(o(H)\)

记 \(\mathcal R_T\) 为上述对的指标集 \((n,m_0)\)。则
\[
 \boxed{\quad
 \frac{1}{H}\sum_{(n,m_0)\in\mathcal R_T}
       P(n+h)\left|C^*(n/m_0)+C^*(n/(pm_0))\right|
       \ll_f \frac{\log T}{L}
                \left(1+\log\frac{\log T}{\log Y}\right)+O_{A,f}(L^{-A})
       =o(1) . \quad}                                            \tag{2}
\]
此处 \(\chi,\kappa\) 先固定；例 \(T=e^{L^\chi}\) 的上包 \(L^{\chi-1}(1+\log L)\)。不与 AJ 的另一种次序上包相加。

先剔 \(P^+(n)\le T\) 的真行。Rankin 以 \(1-1/\log T\) 给该整数支持
\[
             \ll X\exp(-L/\log T)L^{O(1)}
                =X\exp(-L^{1-\chi})L^{O(1)}.
\]
每 n 的全原对权 \(\ll_f\tau_2(n)^4\)，固定除数矩 Cauchy 后真 \(H\) 尺任意 log 省。**这是先暴露整个 n 的特别小支持再付款，包括它们的 m=1；没有借选 r>T 来略掉 m=1。** 其余唯一真最大素 \(r=P^+(n)>T\)，故 \(r\ne p\) 且 \(r\nmid m_0\)，确在共同 B 中。写 \(B=rB'\)，\(C=p m_0 B'=n/r\)。

同 AJ §2，分 \(r\in(X^{v/2},X^v]\)，\(v\) 按二进，若最高端 \(r>X\) 可并在 \(v=2\)（在本问题 \(p>Y>2\) 实际不需）。固定 C，真 \(r,\ Cr+h\) 在 \(X/C<r\le2X/C\) 以两根初等上筛计数 \(\ll X/(C(vL)^2)\)；原 \(P^-(C)>Y\) 使 \(p'\mid C\) 局部增益 \(\exp(O(L/Y))\) 一致，奇 \(p'\nmid C\) 两异根，2 一个根。\(C>X^{1-v}\) 可在**正的**倒数和中插 \(C^{1/(vL)}e^{1-1/v}\)，每个因子均 \(\le X^v\)。因此同 AJ，\(v^{-2}e^{1-1/v}\) 可和，倾斜增加 Euler 指数至多绝对常数（\(p'^{1/(vL)}\le e\)，加权剩 \(\sum_{p'\le X^v}(p'^{1/(vL)}-1)/p'\ll1\)）。

对原 (1) 的绝对，用 R97y (5) 的 \(d\nu(t)=|\widehat f(t)|dt,M_t(p')=\min(4,4\pi^2t^2v_{p'}^2)\)，\(v_{p'}=\log_X p'\)：
\[
    \sum_{u\mid B} R(pu)^2\ll_f
        \int M_t(p)\prod_{p'\mid B}(1+M_t(p'))\,d\nu(t).
\]
r 的因子 \(\le5\)。在真实上筛后放宽 \(m_0,B'\) 互素及积条件，只留所有其素 \(>p\)，以及 \(m_0\) 的素 \(\le T\)；\(m_0=1\) 始终含。倾斜后的 \(m_0\) 倒数价 \(\ll\log T/\log p\)，B' 倒数价 \(\ll (L/\log p)(2+|t|)^{C_f}\)，来自 Mertens 和 \(\sum M_t(p')/p'\ll\log(2+|t|)\)。固定 p 自身的倾斜 \(\le e\)。于是二重普通包在 \(M_t(p)\le4\pi^2t^2(\log p/L)^2\) 下给
\[
 \sum_{Y<p\le T}\frac{M_t(p)}{p}
             \frac{\log T}{\log p}\frac{L}{\log p}
       \ll t^2\frac{\log T}{L}\left(1+\log\frac{\log T}{\log Y}\right).
\]
在最后一行才把倾斜时要求的 \(p\le X^v\) 放开。Schwartz 积分、H 归一以及各 v 的收敛即 (2)。没有把两个正真素价相减。

**依赖范围提示。** 若把 T 另作移动，Euler 同式成立，但此稿的平滑支持付款还要 \(\exp(-L/\log T)\) 过固定除数矩、且 \((\log T/L)(1+\log(\log T/\log Y))\to0\)。不把 AJ 的独立结果直接外推成此整对族对所有次幂 T 都 \(o(H)\)。

## 3. 新的实际余项

从原 \(M_X\) 只去 (2) 已付的对（X 极限，不双扣），剩
\[
 \frac1H\sum_{\substack{qm\sim X,\ q>D\ {\rm composite}\\
          \text{original rough, squarefree}}}
 C^*(q)P(qm+h)
 \left\{1_{m>T}
    +1_{m=1,\ P^-(qm)>T}
    +1_{p=P^-(qm)\le T,\ p\nmid m,\ T/p<m\le T}\right\}+o(1).
\]
三支严格互斥。尤其第三支是有号**实样本顶端**，不是接受一条新密度模型。还需估它或第一、二支的真实联合价，未报任何孪生正下界／剩余门变化。
