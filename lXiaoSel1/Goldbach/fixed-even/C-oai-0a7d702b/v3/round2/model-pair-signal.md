RIGOROUS_PARTIAL_RESULT

# What the positive pair count detects in two parity models

12 December 2026. Second assignment of batch 44, synthesis_audit. All five input hashes matched. The [given model](../scout/rough-parity-model.md) has SHA-256 `f33f54c0083854a94a598ede78430083f6c075964b88166cd55e8061dafea351`. This calculation is unconditional. It concerns artificial nonnegative weights. Neither weight has the support of the reflected primes.

## 1. Result

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, $y=\exp(L^{1/10})$, the singular series $S(N)$ and
\[
 b_n=\frac{\prod_{\ell<y}(1-1/\ell)^{-1}}{S(N)}
              1_{(N-n,\prod_{\ell<y}\ell)=1},
 \qquad B=\exp(L^\beta),\qquad 1/10<\beta<1.
\]
All letters $\ell$ in prime products denote primes. With $\lambda(n)=(-1)^{\Omega(n)}$, $t(n)=\log_x n$, define
\[
 w^*_n=b_n\lambda(n)1_{P^-(n)>B},\qquad a^*=b+w^* .
\]
Here $B$ denotes the subpower cutoff, leaving $W$ for the Selberg square. The second weight uses the **same** cutoff and
\[
 b_0=.14950,\qquad U(n)=\sum_{\ell\mid n,\ \ell\le x^{b_0}}t(\ell),
 \qquad g(z)=1-10z+25z^2-16z^3,\qquad
 w'_n=g(U(n))w^*_n,\qquad a'=b+w'.
\]
In $U$ count a prime only once. Since $0\le U(n)\le1$ on $I$ and $|g|\le1$ there, both weights are between zero and $2b$. For the polynomial bound check the endpoints and the two stationary points $(25\pm\sqrt{145})/48$. Both weights vanish at every prime index and agree wherever $P^-(n)>x^{b_0}$.

Use complete rows $X_r=x/r$, $u=\log_x X_r$, $\mathcal P_r=\{p\text{ prime}:X_r/2<p\le X_r\}$, $m_r=|\mathcal P_r|$, omitting empty rows. Write $W_R$ for the square in [the fixed-radius test](ford-variance.md), $F_r(a)=\sum_{p\in\mathcal P_r}a_{pr}$. The mass and pair sums have summands
\[
 W_R(r)m_r,\qquad
 \frac{W_R(r)}{m_r}\sum_{\substack{p,q\in\mathcal P_r\\p\ne q}}a_{pr}a_{qr}.
\]
For the [scale-dependent version](scale-pairs.md), take $u_j=\nu/2^{j+1}$, $u_j<u\le2u_j$, $R=x^{u_j/2}$ and multiply both summands by $u_j^{3/2}$.

* For the fixed-radius test at any fixed allowed parameters, $Q(a^*)/V\to2$. The excess $(Q(a^*)-V)/\Pi$ tends to $\log(\zeta/\eta)/(\eta/2)$.
* For the scaled test $Q(a^*)/V\to2$ as well. The excess in units of $\Pi$ tends to $2\log 2\,\sqrt\nu/(\sqrt2-1)$, approximately $1.29492$ at $\nu=.14970$. The same limit holds either by fixing the number of bands and then increasing it, or by summing the entire test at each $N$.
* For the second weight the excess **relative to $V$** is much smaller. The following enclosures concern the limiting ratios $Q(a')/V-1$.

| Test | Lower | Upper |
|---|---:|---:|
| Fixed radius, $x\to\infty$ then $\eta\downarrow0$ at fixed $\zeta$ | $.15308$ | $.16580$ |
| Scaled, $\nu=.1663$ | $.08642$ | $.10142$ |
| Scaled, $\nu=.14970$ | $.07948$ | $.09453$ |
| Scaled, $\nu=.14956$ | $.07942$ | $.09447$ |

Both weights pass the divisor-discrepancy tests through $x^{.547}$ with arbitrary fixed logarithmic savings, annihilate the same subpower-hit tests below $B$, and have the same limiting signed compact signals computed in §6. This makes the second example a counterexample to inferring a doubling of the pair mass from those properties. Both examples violate a pair upper bound $Q\le V+o(\Pi)$. No minimal positive excess for a genuine miss is determined here.

## 2. Divisor tests and the change in the row means

For $w^*$ use [the unconditional estimate (C)](../scout/audit-unconditional-rough-parity.md), proved there at every $d\le x^{1-\delta}$ for fixed $\delta>0$. The original note separately uses GRH for a stronger character calculation. Here only sums on **multiples** are used. For $d\le x^{.547}$, every intersection introduced by expanding $g(U)$ is a multiple of $[d,\ell_1,\ldots,\ell_i]$ with $i\le3$, hence the modulus is at most $x^{.547+3b_0}=x^{.99550}$. Group equal primes and split according to divisibility by $d$. A distinct prime dividing $d$ costs at most $\sum_{\ell\mid d}t(\ell)\le1$ in total, and a new prime costs at most $\sum_{\ell\le x^{b_0}}t(\ell)/\ell=O(1)$ by Mertens. Further powers of the weights are at most one. Thus for $\widetilde w=w^*$ or $w'$,
\[
 \sup_{I'\subseteq I}\left|\sum_{n\in I',\ d\mid n}\widetilde w_n\right|
             \ll_{A,\beta} x/(dL^A)\qquad(d\le x^{.547}) . \tag{1}
\]
The supremum is over intervals. In particular one may sum with divisor-bounded coefficients. This includes the linear test in [full-layer (3)](full-layer.md) by collecting the divisor $qe$. There is no assertion of this strength for arbitrary residue classes, nor a claim that the modified sequence inherits the original near-one level.

Fix a band $a<u\le b$ with $a>0$, $b\le .1663$, and $R=x^\kappa$, $0<\kappa\le a/2$. For this proof take $b+2\kappa\le.24945$, which covers the relevant fixed and scaled bands. Changing an endpoint by a bounded factor in $X_r$ costs $o(\Pi)$ in mass. Suppress the external constant band weight. By [the interval mean and row estimates, §§2–3](ford-variance.md),
\[
 V_{a,b}=(\kappa^{-1}\log(b/a)+o(1))\Pi,\qquad
 F_r(b_{\rm data})/m_r=1+o(1)\quad(P^-(r)\ge y).
\]
The second display uses $b_{\rm data}=(b_n)$ and holds uniformly on those rows. The singular series has already canceled. For $2\le Z\le R$ the fraction of mass on $P^-(r)\le Z$ is
\[
 \ll_{a,b,\kappa}\frac{\log Z}{L}+O_{a,b,\kappa}(L x^{b+3\kappa-1}).
\]
Indeed conditioning on $\ell\mid r$ gives relative mass at most $(G(R)-G(R/\ell))/(\ell G(R))$ plus endpoint errors, where $G(R)=\sum_{d\le R}\mu^2(d)/\varphi(d)=\log R+O(1)$. Sum this using $\sum_{\ell\le Z}(1+\log\ell)/\ell\ll\log Z$. The endpoint error is $O(x^b Z R^2)$ before normalization, by exchanging the row prime and $r$.

Rows below $y$ cost $o(\Pi)$ even in the second moment, since the trivial squared multiplier is $O(L^{1/5})$ and their relative mass is $O(L^{-9/10})$. Rows from $y$ through $B$ have bounded normalized mean by the uniform model estimate, hence also cost $o(\Pi)$ for every fixed $\beta<1$. On the other rows $p>B$ for large $x$ and complete multiplicativity gives
\[
 \frac{F_r(a^*)}{m_r}=1-\lambda(r)+o(1),\qquad
 \frac{F_r(a')}{m_r}
    =1-\lambda(r)\,g\big(U(r)+u1_{u\le b_0}\big)+o(1). \tag{2}
\]
For the second formula $t(p)=u+O(1/L)$. Rows straddling $x^{b_0}$ have $o(\Pi)$ mass by the endpoint bound. The $O_a(1)$ primes in the row dividing $r$ cost $O_a(L^{1/10}/m_r)=o(1)$. The polynomial argument lies in $[0,1]$ since $U(r)\le1-u$.

The weighted first moment equals $V_{a,b}+o(\Pi)$ for both weights. Expand $W_R$ into divisors $d_1,d_2\le R$ with coefficients bounded by one. Apply (1) with modulus $p[d_1,d_2]\le x^{b+2\kappa}$ and sum, using $\sum_{d_1,d_2\le R}1/[d_1,d_2]\ll L^3$. The diagonal removed in $Q$ costs $o(\Pi)$ since $m_r\gg_a x^a/L$ and each weight is $O(L^{1/10})$. Consequently
\[
 \frac{Q_{a,b}(a')}{V_{a,b}}-1
 = \mathbb E_{a,b,\kappa}
       \left[g\big(U(r)+u1_{u\le b_0}\big)^2\right]+o(1), \tag{3}
\]
where the expectation gives each row mass $W_R(r)m_r/V_{a,b}$. For $a^*$ the polynomial is identically one. In particular the two signs of $\lambda(r)$ then have equal limiting weighted mass and the two normalized means are zero and two off a negligible set.

## 3. Infinite tail and existence of the limits

For a fixed band the expectation in (3) has a limit, even though we will use only five explicit moments. Discard $P^-(r)\le x^\xi$ for fixed $0<\xi<\kappa$ at cost $O_{a,b,\kappa}(\xi)+o(1)$. On the rest there are at most $1/\xi$ prime factors with multiplicity. Repetitions are negligible by the square-divisor bound with $W_R$ now bounded in terms of $\xi$. For squarefree divisors $d$ of these $r$ the coefficient of $1_{d\mid r}$ in the unsquared Selberg weight is uniformly
\[
 \frac{\mu(d)d}{\varphi(d)G(R)}
 \sum_{\substack{j\le R/d\\(j,d)=1}}\frac{\mu^2(j)}{\varphi(j)}
       =\mu(d)(1-t(d)/\kappa)_++o_{\xi,\kappa}(1).
\]
Indeed omitting multiples of a prime divisor of $d$ costs $O(G(R)/(\ell-1))$ per such prime. Now $m_r/\Pi=(1+o(1))/(ru)$ by PNT. On each fixed factor count use the prime harmonic measures in the coordinates $t(\ell)$, divide by the factorial, and use $u=1-\sum_{\ell\mid r}t(\ell)$. The integrands are bounded and piecewise continuous with null boundaries on $a<u\le b$. This gives a limit by Mertens. Letting $\xi\downarrow0$ proves the assertion.

For the full scaled test the [uniform tail mass argument](scale-pairs.md) gives $V_j/\Pi\ll\sqrt{u_j}$ **including** the external weight. For $u_j<L^{-1/2}$ the trivial bound $Q_j\ll L^{1/5}V_j$ costs only $O(L^{-1/20}\Pi)$ after summation. For $u_j\ge L^{-1/2}$ the proof of the model row estimate is uniform on $P^-(r)\ge y$. In fact the prime scale has logarithm at least $\sqrt L$ and the inclusion-exclusion moduli are $\le\exp(O_A(L^{1/10}\log L))$ for brackets of order $O_A(\log L)$. The maximal Bombieri–Vinogradov theorem at that prime scale absorbs all fixed powers of $L$ by increasing the saving, as in [the model proof](../scout/ford-window.md). Both artificial row means are bounded there.

For the excluded small primes in these bands, $\log R\gg\sqrt L$. The relative Euler cost from §2 is $O(\log y/\log R)=O(L^{-2/5})$. More explicitly, the harmonic mass of possible row primes in $[x^{u_j}/2,x^{2u_j}]$ is $O(1)$ uniformly. Exchanging the sums gives an unweighted bad mass
\[
 \ll \frac{x}{\log R}\frac{\log y}{\log R}
          +x^{2u_j}y R^2.
\]
After multiplying by $L^{1/5}u_j^{3/2}/\Pi$, the first term is $O(L^{-1/5}\sqrt{u_j})$ and the other is negligible even summed over $O(\log L)$ bands. Thus either artificial $Q$ has normalized tail $O(\sum_{j\ge J}\sqrt{u_j})+o(1)$. This proves convergence with all bands present. The limiting normalized mass is $\sum_{j\ge0}2\log 2\,\sqrt{u_j}=2\log 2\,\sqrt\nu/(\sqrt2-1)$. The limiting relative weights are $(1-\rho)\rho^j$, $\rho=1/\sqrt2$.

## 4. Five moments with the Selberg square still in the measure

For clarity this calculation keeps the dependence between $W_R$ and prime divisors of $r$. In particular, treating the primes below $R$ as independent would give a different answer. The uniform room used below is
\[
                b+2\kappa+5b_0\le .99695<1 . \tag{4}
\]
For a squarefree product $d$ of distinct marked primes, write $\mathcal D$ for its prime set and $M=\prod_{\ell\in\mathcal D,\ \ell\le R}\ell$. On an interval of length $H$,
\[
 \sum_{r:\,d\mid r} W_R(r)
   = \frac{H}{dG(R)^2}
     \sum_{\substack{m\le R\\(m,M)=1}}
       \frac{\mu^2(m)}{\varphi(m)}
        \left(\sum_{\substack{v\mid M\\v\le R/m}}\mu(v)\right)^2
     +O(R^2). \tag{5}
\]
The left side here is restricted to the interval. Expand the unsquared weight in Ramanujan sums. On multiples of $d$, the factors for primes of $M$ contribute $\mu(v)$ since $c_\ell(r)=\ell-1$. For the remaining primes the complete means are orthogonal by CRT. This gives the main term. To bound the endpoint error, use the two divisor expansions with coefficients of modulus at most one, costing $R^2$ regardless of $d$.

For moments of order at most five first expand $U(r)^i$ into prime tuples. Group equal labels and use (5) on the remaining distinct primes. After summing over the row prime the total rounding cost is $O(x^{b+2\kappa+5b_0})=o(\Pi)$. A bounded piecewise smooth multiplier of $u$ is allowed by partial summation or fixed subdivisions. In the main term the law of $u$ is $du/(u\log(b/a))$ by the interval mean and PNT. The divisibility multiplier, after removing $1/d$, is the inner sum of (5) divided by $G(R)$. On primes of exponent bounded away from zero replace its coprime $m$ sums by unrestricted sums with vanishing error as in §3. Expand the square and use $G(z)=\log z+O(1)$. The limiting multiplier depends only on the labels of exponents $t_i\le\kappa$ and equals
\[
 \int_0^1\left(\sum_{A}(-1)^{|A|}
      1_{\sum_{i\in A} t_i/\kappa\le v}\right)^2\,dv , \tag{6}
\]
where $A$ runs over subsets of these small labels. Passage to the integral uses the harmonic measures $dt_i/t_i$. Equal prime labels have already been grouped. For a group of multiplicity $h$ the additional factor is $t_i^h$. This makes the region $t_i<\xi$ negligible uniformly as $\xi\downarrow0$ by Mertens and the bound $4^5$ on the multiplier from (5). Thus no positive lower endpoint is required.

Here are explicit raw moments for use in (3). For vectors indexed $0,\ldots,5$ define
\[
 (D*E)_i=\sum_{j=0}^i\binom ij D_{i-j}E_j .
\]
The labels above $\kappa$ have moment vector $D$ given by $D_0=1$ and
\[
 D_i=\sum_{h=1}^i\binom{i-1}{h-1}
         \frac{b_0^h-\kappa^h}{h}D_{i-h}.
\]
Indeed choose the group containing the first position and integrate its prime label. The labels below $\kappa$ have vector
\[
 E_i=\kappa^i e_i,\qquad
 (e_0,\ldots,e_5)=(1,\tfrac12,\tfrac56,\tfrac{11}6,
                              \tfrac{73}{15},\tfrac{2651}{180}). \tag{7}
\]
To verify (7), sum over set partitions of $i$ positions. For each block of size $h$ use one variable $z=t/\kappa$ and measure $z^{h-1}dz$ on $[0,1]$. Expand (6) into pairs of subsets $A,B$ of the blocks. Let $p,q,c$ be the sums of block sizes in $A\setminus B,B\setminus A,A\cap B$ respectively. The contribution for this pair is
\[
 (-1)^{|A|+|B|}
 \left(\prod_{h\ {\rm outside}\ A\cup B}\frac1h\right)
 \left(\prod_{h\ {\rm inside}\ A\cup B}(h-1)!\right)
             \frac{\binom{p+q}p}{(p+q+c+1)!}. \tag{8}
\]
For fixed $v$ integrate first over the two exclusive simplexes, each with allowance $v$ less the sum of the common coordinates. Integrating the common coordinates by the beta integral gives the binomial factor times $v^{p+q+c}/(p+q+c)!$ and the displayed factorials. Integration over $v$ yields (8), including empty groups. The separation of the two sets of labels in (6) gives $D*E$ for $U(r)$.

Finally take $H_0=1$ and $H_i=(\min(b,b_0)^i-a^i)_+/(i\log(b/a))$ for $1\le i\le5$. These are the moments of $u1_{u\le b_0}$. The complete vector for the argument of $g$ is
\[
                         Z=D*E*H . \tag{9}
\]

## 5. Enclosure using only these moments

The sixth moment would exceed the elementary length budget in (4). On $0\le z\le1$ define
\[
 \begin{aligned}
 P_-(z)&=g(z)^2-256\big((z-.08)(z-.25)(z-.51)\big)^2,\\
 P_+(z)&=g(z)^2+256z(1-z)\big((z-.15)(z-.40)\big)^2 .
 \end{aligned}
\]
Then $P_-\le g^2\le P_+$ and **both** degree-six coefficients cancel. Thus apply the two coefficient vectors to (9). For the fixed test take $a=\eta$, $b=\zeta$, $\kappa=\eta/2$. As $\eta\downarrow0$ both $E,H$ converge to $(1,0,\ldots,0)$, so the limiting brackets use $D$ at $\kappa=0$. The limiting expectation itself exists. For any fixed $\xi>0$ first use only labels $t(\ell)>\xi$ in $U$. The expected discarded sum is $O(\xi)$ uniformly in the band parameters in the large-$x$ limit, by (5) for a single label. The shift $u1_{u\le b_0}$ has expectation tending to zero. For the remaining finitely many possible marked factors the moments through order six can instead be approximated by first cutting the total product of distinct labels below a fixed power $x^{1-\delta}$, as follows.

For $u\le\delta/4$ and $\kappa<\min(\xi,\delta/8)$ the calculation of (5) applies to the truncated products with a power margin. The complementary $u$ range has limiting relative mass $O_{\delta,\zeta}(1/\log(\zeta/\eta))$. Products exceeding $x^{1-\delta}$ require the sum of the distinct selected exponents to lie in $[1-\delta,1]$. To bound these occurrences choose one of the distinct labels and fix the others. For a tuple in that strip its remaining cofactor $h$ after removing **all** the distinct labels is at most $x^\delta$. The removed labels exceed $R$, so $W_R(r)=W_R(h)$. After fixing $p$, the other labels and $h$, the last prime in $r$ has at most $O_\xi(x/(p h L\prod\ell))$ choices by the ordinary prime upper bound, where the product runs over the other labels. Their harmonic sums cost $O_\xi(1)$. We need
\[
 \sum_{h\le x^\delta}\frac{W_R(h)}h\ll 1+\delta/\kappa .
\]
For $h>R^2$ this follows by partial summation of the interval mean. For $h\le R^2$ a direct alternative is to use the nonnegative Dirichlet series of the square at $1+1/\log R$. Expand the two divisor sums, giving $\zeta(s)\sum_{d,e\le R}\gamma_d\gamma_e/[d,e]^s$ there. The quadratic form is the expectation of the square under independent prime hits with probabilities $\ell^{-s}$ on $\ell\le R$. Relative to probabilities $1/\ell$, every hit reduces the likelihood ratio, while the product of the no-hit ratios is at most $\exp(\sum_{\ell\le R}(1-\ell^{-1/\log R})/(\ell-1))=O(1)$ by Mertens. Thus the form is $O(1/G(R))$ and the series is bounded. Replacing $h^{-s}$ by $h^{-1}$ through $R^2$ costs at most $\exp(2)$.

Dividing the resulting strip bound by $V$ gives $O_\xi(\kappa+\delta)$. For fixed $\delta,\xi$ the truncated moment limit as $\eta\downarrow0$ exists by the harmonic integral with multiplier one on those labels. Taking $\delta\downarrow0$ and then $\xi\downarrow0$ proves existence. Only the five moments from (9) are needed for the displayed numerical bounds.

For the scaled test use $(a,b,\kappa)=(u_j,2u_j,u_j/2)$ in (9). The following integers are floors at $10^{12}$ for the two bracket evaluations. The scaled calculation uses the first 80 bands and the indicated rational approximations.

| Input | Lower polynomial | Upper polynomial |
|---|---:|---:|
| Fixed-radius limiting brackets | 153082077437 | 165789410713 |
| $.1663$ | 86428301686 | 101417438846 |
| $.14970$ | 79483771007 | 94526181973 |
| $.14956$ | 79426863290 | 94469805595 |

To reproduce the calculation, initialize a zero vector $Y$ for each scaled row. With rational values $\rho_0=.70710678118654752440$, $\ell_0=.69314718055994530941$ for $\rho,\log 2$, respectively, for $j=0,\ldots,79$ add $(1-\rho_0)\rho_0^j Z$ to $Y$ using $\ell_0$ in $H$. Dot $Y$ with the ascending coefficients of $P_\pm$ and take the indicated floors. For example the $.14970$ vector rounded to ten decimals is
\[
 (1,\ .1898635653,\ .0486264516,\ .0151732024,\ .0055051947,\ .0022591558).
\]
Each input approximation has error below $10^{-20}$ by squaring for $\rho$ and the positive series $2\sum_{i\ge0}(1/3)^{2i+1}/(2i+1)$ through $i=24$ with geometric tail for $\log 2$. The entries of the moment vectors are nonnegative. Changing the log alters each $Z_i$ by a relative error at most $2\cdot10^{-20}$ since the dependence is affine in $1/\log2$ with nonnegative coefficients. The total variation in the 80 weights is below $10^{-16}$ by the power difference formula. The polynomial coefficient absolute sums are below $3000$, and the true moments are at most one. The omitted relative weight is $2^{-40}$ and $0\le g^2\le1$. In total an outward allowance of $10^{-10}$ suffices for the final brackets in §1.

## 6. The compact signed terms

The compact test is a separate linear constraint. In all formulas below fix the floor, take $\varepsilon>0$ sufficiently small, the smooth cutoffs as in the cited tests, then $\eta>0$ sufficiently small and fixed, and finally $x\to\infty$. The stated coefficients are the successive limits after sending $\eta$ and then $\varepsilon$ to zero. Take $\varepsilon<10^{-5}$, so $z=x^{\nu-2\varepsilon}>x^{b_0}$ for all floors here.

Let $J(n)$ denote either the ordinary smooth coefficient in [Ford compact (1)](ford-compact.md) or the two-branch coefficient in [full-layer (4)](full-layer.md). For either artificial sequence, (1) above gives $\sum_I \widetilde w_n J(n)=o(\Pi)$, since the divisor range ends at $x^{.547}$. The small-factor deletion in Ford compact §2 costs $O_{\Phi,\psi}(\eta)\Pi$ since $|\widetilde w_n|\le b_n$. For the marked branch use the same product over small primes by Fourier inversion in the short argument. The large part is bounded by fixed multiplicity. Repetitions above $x^\eta$ cost $o_\eta(\Pi)$. Consequently
\[
 \frac{1}{\Pi}
 \sum_{\substack{n\in I\ {\rm squarefree}\\x^\eta\le P^-(n)<z}}
            \widetilde w_n J(n)
 =-\frac1\Pi\sum_{\substack{n\in I\\P^-(n)\ge z}}
                      (-1)^{\Omega(n)}b_n J(n)
       +O_{\Phi,\psi}(\eta)+o_{\eta,\varepsilon}(1). \tag{10}
\]
The two models agree on the entire right-hand rough support. No global bilinear theorem for genuine primes enters (10).

For the Ford coefficient use $I_k$ of [the signed window, §§4–5](../scout/ford-window.md). The prime term gives one. Odd $k$ enter with the original coefficient and even $k$ with its negative. Thus the limit is
\[
             1+I_3-I_4+I_5-I_6\in[.154598379,.154750095]
\]
using the outward intervals of that calculation. The same signs carry to any compact finite-band approximation up to its stated approximation loss.

For the doubled rule let $B_3,I_5,J_{\rm pair},W_4,W_6$ have the meanings of [the five-factor calculation, §3](../scout/k5-window.md), with $J_{\rm pair}=2\int R\,dV_5$ for $R$ heavy pairs. The unmarked part in (10) gives
\[
                   C_* = B_3+6I_5-\tfrac32J_{\rm pair}+W_4+W_6 .
\]
The signs of $W_4$ and $W_6$ are positive since those rows have even factor count and negative coefficient. For the ordered selected triples of logs $(a,b,c)$ with sum $s$, set $r'=1-s$. The full limit adds to $C_*$ exactly
\[
 \frac32\int_{\rm selected}
   \left(\frac{1-\log((r'-\nu)/\nu)}{r'}
                    +\frac{F_3(r')}{6}\right)\frac{da\,db\,ds}{abc}, \tag{11}
\]
where $F_3$ is the ordered threefold integral at floor $\nu$. In fact the negative mark changes the alternating exterior sum by $+3/2$ on four-factor rows, $-3/2$ on five-factor rows and $+3/2$ on six-factor rows, per incidence. Choosing and sorting three labels cancels their factorial, leaving the residual factorial only. This is a linear identity, with no three-mark deduction. The bracket is positive because $.48\le r'<.5$ and $(.5-\nu)/\nu<\exp(1)$. Repeated primes and labels dividing $N$ have negligible mass, and the fixed hyperplane shifts have cost $O(\varepsilon)\Pi+o_\varepsilon(\Pi)$ by the model simplex formula.

For orientation, here are outward bounds on $C_*$ **before** adding (11). They require no enumeration of selected marks.

| $\nu$ | Lower | Upper |
|---|---:|---:|
| $.14970$ | $.08757409$ | $.08791597$ |
| $.14964$ | $.08734970$ | $.08769204$ |
| $.14960$ | $.08720029$ | $.08754294$ |
| $.14956$ | $.08705103$ | $.08739399$ |

For reproduction use the positive integral recursion in [the paired numeric audit, §3](audit-paired-boxes-numeric.md) with $M=100000$, scale $10^{12}$ and $a=M\nu$. For $J_{ij}(l,h)=\int_l^h F_i(t)F_j(1-t)\,dt$, bound
\[
 1-\frac{F_3(1)}3+J_{21}(2\nu,1/2)+\frac{F_5(1)}{20}
 -\frac{J_{23}(1/2,1-3\nu)}4+\frac{J_{31}(3\nu,1/2)}6+\frac{F_6(1)}{72}.
\]
Initialize $F_1$ on cell $i\ge a$ with scaled floor and ceiling of $10^{12}M/(i+1)$ and $10^{12}M/i$, zero below. In layer $k$ let $P_j$ sum the preceding cell entries through $j-1$, zero for $j\le0$. Take the floor of $kP_{i-a}/(i+1)$ for the lower direction and ceiling of $kP_{i+1-a}/i$ for the upper. At one use $kP_{M-a}/(10^{12}M)$. Cross-products use the reflected index $M-1-i$ and divide the sum by $10^{24}M$. Reverse the two directions on negative terms. These bounds follow by positivity and the endpoint inequalities in the recursion.

The hard-cutoff version in [compact-bridge](compact-bridge.md) gives the same expression with its own selected cells. To see this, bracket the small-prime avoidance in its marked term by $\Lambda_0^\pm$ and retain its $\Lambda_1$. The total discrepancy with the upper polynomial is negligible by (1), since the disjoint supports keep the level at $.547$. The absolute error when replacing the polynomial by avoidance is bounded by the model mass of $(\Lambda_0^+-\Lambda_0^-)\Lambda_1$, because $|\widetilde w|\le b$. The missing primes dividing $N$ are handled by the same model deletion there. The normalized error is $O((F(s_0)-f(s_0))/E')+o(1)$ with $s_0=1/\sqrt\eta$ and $E'=.027-\sqrt\eta$, tending to zero in the specified order. On the rough part the weight of each incidence is again one before multiplication by $3/2$.

## 7. Interpretation

The first construction has maximal row oscillation on almost all weighted rows. The second changes the oscillation at the prime scales tested, while leaving every compact rough term in (10) unchanged. In particular any argument for the $.14970$ scaled test using only the common divisor accuracy, the nonnegative ceiling $2b$, the prime-index zeros, the specified hit vanishings and those signed limits cannot force an excess of $.095V$. A genuine reflected-prime sequence has further structure and need not obey the artificial pointwise ceiling. The sufficient pair upper bound for the genuine sequence, and the least anomaly necessary for a genuine miss, remain open.
