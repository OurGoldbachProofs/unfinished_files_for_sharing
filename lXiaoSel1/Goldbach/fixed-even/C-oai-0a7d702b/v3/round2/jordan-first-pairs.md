# A polynomial-size necessary excess for one positive pair experiment

Continuation of batch 46 using [the real damping](jordan-signal.md). The only parameter of the experiment apart from $N$ is a large fixed real $s$. An explicit polynomial dependence on $s$ replaces the unknown norm of a cutoff used in an earlier criterion. The onset of the assertion in $s$ is not quantified.

## 1. Statement

Use the constants of the cited note, including $\zeta=\nu-2\varepsilon$, $N=2x$, $L=\log x$, $\Pi=x/(2L)$, the original normalized true and model weights $a,b$, and $w=a-b$. For any integer $r>0$ with $0<u=\log_x(x/r)<\zeta$ put
\[
 A_s(r)=(1-e^{-su})\prod_{\ell\mid r}(1-\ell^{-s/L}),\quad
 \mathcal P_r=\{p\text{ prime}:x/(2r)<p\le x/r\},\quad m_r=\#\mathcal P_r.
\]
Omit empty rows and use ordered pairs. Define
\[
 \mathcal Q_s(N)=\sum_r \frac{A_s(r)}{m_r}
               \sum_{\substack{p,q\in\mathcal P_r\\p\ne q}} a_{pr}a_{qr},
 \qquad M_s=s\int_0^\zeta(1-e^{-su})\frac{du}{u}.
\]
A sequence of misses satisfies, for each sufficiently large fixed $s$,
\[
 \liminf_{N\to\infty}\left(\frac{\mathcal Q_s(N)}{\Pi}-M_s\right)
   \ \ge\ \frac{1}{s}
   \begin{cases}
       4\cdot10^{-11} &\nu=.1663,\\
       8\cdot10^{-11} &\nu=.14970 .
   \end{cases}                                                       \tag{1}
\]
The latter option uses the additional analytic inputs of [the full layer](full-layer.md). The former avoids them. These constants concern **additive excess in units of $\Pi$**. They are not proportions of $M_s$. An upper bound with smaller coefficient along an unbounded sequence of fixed $s$ would suffice. This upper bound is open.

## 2. The first moment, with a large-$s$ error independent of the missed-integer assumption

Take $\eta=s^{-24}$ and initially require $\eta<u<\zeta$. On this range
\[
 \limsup_{N\to\infty}\left|\Pi^{-1}
           \sum A_s(r)(F_r-m_r)\right|\ll_A s^{-A}\quad(A>0),         \tag{2}
\]
where $F_r=\sum_{p\in\mathcal P_r}a_{pr}$. Here limits run over even integers without any miss assumption. Only the subsequent limit in $s$ matters. The model substitution on this fixed range is proved in [the signed calculation §3](jordan-signal.md).

To handle $w_{pr}$, use $J_s(r)=\sum_{d\mid r}\mu(d)e^{-s t(d)}$ and replace the exponential by its product with a smooth cutoff equal to one through $.20$, zero from $.25$, between zero and one. For fixed $s$ the resulting contribution is $o_s(\Pi)$. In fact for every $p,d$ the modulus in $n=pr$ is $pd\le x^{.4163}$ and the interval constraints on $r$ give an interval in $n$. The factor $1-e^{-su}$ is monotone as a function of $r$, lies in $[0,1]$, and so costs a bounded factor by partial summation. Multiplicity per modulus is at most its divisor count. Apply the maximal prime-minus-model distribution estimate in [the fixed-radius proof §3](ford-variance.md), which uses the standard maximal Bombieri–Vinogradov theorem with a fixed gap below the square root and the small-prime model. In particular the extension from $.34$ to $.4163$ is harmless: for modulus $m$ the trivial interval bound is $O(Lx/m)$ for both measures, $\sum_{m\le x^{.4163}}\tau(m)^2/m=O(L^4)$, and Cauchy absorbs the loss in the arbitrary inverse logarithmic savings. The model's inclusion-exclusion only introduces extra moduli $x^{o(1)}$.

For the omitted part use the Fourier inversion of [the signed calculation §2](jordan-signal.md) with the present cutoff. At frequency $\xi$ it suffices to bound
\[
 \sum_{\eta<u<\zeta}\sum_{p\in\mathcal P_r}(a_{pr}+b_{pr})
                   \prod_{\ell\mid r}|1-e^{i\xi t(\ell)}|
       \ \ll\ \Pi\,\eta^{-2}(1+|\xi|)^{16}.                         \tag{3}
\]
For $N$ sufficiently large depending on $s$, each $p$ has $t(p)\ge\eta/2$. Each $n=pr$ occurs at most $2/\eta$ times. Define $D_\ell=\min(2,(1+|\xi|)t(\ell))$. The product for $r$ is bounded by $(2/\eta)\prod_{\ell\mid n}D_\ell$, since a missing factor at $p$ is at least $\eta/2$ and no other factor can disappear. This bound covers repeated $p$ as well. The absolute majorant proof in [the frequency estimate §2](frequency-witness.md) applies to the product over all prime divisors: primes at least $z$ contribute at most $2^6$. Thus (3) holds. The Fourier error in (2) is at most a constant times $s^{48}(1+s)^{20} e^{-.20s}$ after the $N$ limit. This proves (2).

## 3. Keeping the distinct pairs

In the same restricted interval,
\[
 \Pi^{-1}\sum A_s(r)m_r\ \longrightarrow\
       s\int_\eta^\zeta (1-e^{-su})\,du/u.                           \tag{4}
\]
Replace $u$ by $t(p)$ and delete the two boundary intervals of fixed ratio at cost $o_s(1)$ as in [the real damping §3](jordan-signal.md). For each remaining $p$, sum $J_s(r)$ on $(x/(2p),x/p]$, obtaining $(s+o_s(1))\Pi/p$ uniformly by its mean formula. Prime harmonic summation yields (4). The difference of the right side from $M_s$ is at most $s^2\eta$.

Since $m_r\gg_s x^\eta/L$ on the restricted interval, the diagonal contributes at most $O(L^2)\sum A_s(r)=o_s(\Pi)$. Subtracting this diagonal and expanding $F_r^2/m_r$ yields the mass in (4), twice the first moment in (2) and the variance in [the real damping (5)](jordan-signal.md), up to $o_s(\Pi)$. All other distinct pairs are nonnegative, so we need not replace the diagonal there. Hence on misses the lower limit of the left side of (1) is at least
\[
       \frac{(\sigma-2\cdot10^{-6})^2}{158^2 s}
                  -s^{-22}-O_A(s^{-A}).
\]
The rational squares $.001018^2/158^2>4\cdot10^{-11}$ and $.001448^2/158^2>8\cdot10^{-11}$ give (1) for sufficiently large fixed $s$. The proof takes no diagonal limit over subpower prime slopes.

## 4. A bounded positive single-prime statistic

On the restricted interval the weight
\[
       A_s(r)\left(1+\frac{R(r)}{158(1+\omega(r_-))}\right)
\]
is between zero and two. By (2) and the signed bound (4) of the previous note its sum against $F_r-m_r$, divided by $\Pi$, has lower limit at least $(\sigma-3\cdot10^{-6})/158$ on misses for each sufficiently large fixed $s$. This alternative retains the large-factor conditions. In contrast the pair experiment in (1) needs no inspection of large-factor configurations on $r$ and no signed coefficient.
