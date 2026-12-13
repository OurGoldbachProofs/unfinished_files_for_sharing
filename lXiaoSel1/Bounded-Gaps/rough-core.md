# A physical rough-composite criterion for 168

**New paper reduction, subject to independent audit.** We use the actual
37-dimensional trial in [trial37.md](trial37.md), not the 176 or 180 papers.
The long-free-variable arguments are those in [four-compact.md](four-compact.md)
and [kl2-hb.md](kl2-hb.md). The advance here is to replace the signed
discrepancy problem by an **uncentred** test on finitely many sets of products
of large, distinct primes, with a concrete bounded coefficient on each set.
The test still has a signed weight. We have *not* established its inequality.

## 1. Test to aim for

Use $L=\log X$, $\ell(t)=\log t$, $\mathbf 1(n)=1$, and write $\delta$
for the identity of Dirichlet convolution. Fix smooth nondecreasing $\chi$
and smooth nonincreasing $\beta$ between 0 and 1 on $[0,\infty)$ with
\[
 \chi=0\text{ on }[0,.4635],\quad\chi=1\text{ from }.464;\qquad
 \beta=1\text{ on }[0,.234],\quad\beta=0\text{ from }.235 .
\]
Set $C(n)=\chi(\log_X n)$, $B(n)=\beta(\log_X n)$,
$\theta=\mu*\mu$, $\theta_B(n)=\theta(n)B(n)$. Define, for $X<t\le2X$,
\[
 \mathcal F(t)=\Lambda(t)-\ell(t)(\mu*C)(t)
      +\ell(t)\big(\theta_B*\mathbf1*(\tfrac12\mathbf1-C)\big)(t).           \tag{1}
\]
The visible prime term **cancels** as shown below.

Keep $k=37$, $K=L\varphi(W)/W$, $M=(X/W)K^{37}$, the 37-tuple of
diameter 168, $I$, $A$, $B_i$, and $b$ from trial37.md. Distinguish
the scalar cutoff $B$ from the companion weights $B_i$.
In $A_i^\sharp(n)$, replace every local factor with colour $i$ in
$A(n)$ by $1/(p-1)$, regardless of the primality of $n+h_i$.
Set $H_i(t)=A_i^\sharp(t-h_i)$, $J_i(t)=B_i(t-h_i)$,
$r_0=37\int V_1^2\,d\nu^{36}/I>1.000579398741$ and
\[
 \mathcal T_\eta =
 \frac K{MI\log(2X+176)}
 \sum_{i=1}^{37}
 \sum_{\substack{X<t\le2X,\ t\equiv b+h_i\bmod W\\
        t\ \mathrm{squarefree},\ P^-(t)>X^\eta\\
        P_1(t)\le X^{.464},\ P_1(t)P_2(t)\le2X^{.766}}}
      \mathcal F(t)H_i(t)J_i(t),                                           \tag{2}
\]
where $P_1,P_2$ are the largest two prime factors with multiplicity.
For large $X$ the conditions force $3\le\Omega(t)\le\lfloor1/\eta\rfloor$
for each fixed small $\eta>0$. A sufficient condition for $H_1\le168$ is
\[
 \boxed{\displaystyle
 \liminf_{\eta\downarrow0}\ \liminf_{w\to\infty}\ \limsup_{X\to\infty}
          (2\mathcal T_\eta-r_0)>1.}                                        \tag{3}
\]
The implication holds with fixed choices of admissible wheel classes
for each $w$. There is no universal quantifier over 37-tuples here.

To see the implication, the square comparison and BV companion in
trial37.md give, after division by $MI$, at least
\[
 \frac{2K}{MI\log(2X+176)}\sum_i
 \sum_{\substack{X<t\le2X\\t\equiv b+h_i\bmod W}}
       \Lambda(t)H_i(t)J_i(t)-r_0+O(1/w)+o_w(1)
\]
for the weighted prime count. The ordinary square in these units is
$1+O(1/w)+o_w(1)$. Sections 2–5 show that the first term is
$2\mathcal T_\eta+O(\sqrt\eta)+o_{w,\eta}(1)$, with the implied constant
of $\sqrt\eta$ independent of sufficiently large $w$. Choose $\eta$
small, $w$ large, and then arbitrarily large good $X$ in that order.
A strict surplus implies a translated interval with two distinct primes.

## 2. Why the representative is compact

Put $U=\mathbf1-C$, $V=\mu*C$. The formal Dirichlet logarithm
$\log_* D=\sum_{j\ge1}(-1)^{j+1}(D-\delta)^{*j}/j$ is coefficientwise
finite if $D(1)=1$. By the prime Euler factors,
$(\log_*\mathbf1)(t)=\Lambda(t)/\ell(t)$ for $t>1$.
Since $U=\mathbf1*(\delta-V)$, $V^{*3}$ vanishes through $2X$, and
$(\theta-\theta_B)*C*C$ vanishes there by $.234+2\cdot.4635>1$,
\[
 \mathcal F(t)/\ell(t)=(\log_*U)(t)+\tfrac12(\theta_B*U*U)(t).                \tag{4}
\]
Indeed the quadratic terms $-V*V/2$ and $\theta_B*C*C/2$ cancel.
Every factor in (4) is supported on integers below $X^{.464}$, proving
the largest-prime restriction.

If $pq=P_1P_2>2X^{.766}$, write $t=pq\,m$, so $m<X^{.234}$, and
assume $p\le X^{.464}$ since the other case is settled. Then $p,q>X^{.302}$
(up to swapping their order), coprime to $m$. For distinct $p,q$,
use the formal variables $x,y$ tracking them. On divisors of $m$ the
series of $U$ is $A+xD+yE$ modulo $(x^2,y^2)$, where $A=\mathbf1$,
$D(d)=U(pd)$, $E(d)=U(qd)$ and $U(pqd)=0$. Its logarithm contributes
$-(A^{-2}*D*E)(m)=-(\theta*D*E)(m)$ to $xy$; the second term of (4)
contributes exactly the opposite because $\theta_B=\theta$ on divisors
of $m$ and vanishes on their $p,q$ multiples. For $p=q$ take the $x^2$
coefficient in one variable, with $D=E$ and the extra factor $1/2$ on
both sides. This proves the second-largest restriction as well.

For a squarefree surviving $t=p_1\cdots p_r$, let $u_j=\log_X p_j$
and $s_D=\sum_{j\in D}u_j$. Formula (1) becomes the finite function
\[
 W_r(\mathbf u)=
 -\sum_{D\subseteq[r]}(-1)^{r-|D|}\chi(s_D)
 +\sum_{E\subseteq[r]}(-2)^{|E|}\beta(s_E)
     \sum_{D\subseteq [r]\setminus E}\big(\tfrac12-\chi(s_D)\big)             \tag{5}
\]
for $\mathcal F/\ell$. In particular $|W_r|\le2^r+4^r$.
For $r=3$, every pair has exponent $>.536$, so only three singletons
can contribute in the logarithm in (4). The second term in (4)
requires one singleton in $\theta_B$. Thus
\[
 W_3=2\prod_j(1-\chi(u_j))
       -2\sum_j\beta(u_j)\prod_{a\ne j}(1-\chi(u_a)).
\]
In the region $.235\le u_j\le.4635$ this is exactly 2. It is not
legitimate to discard the other $r$ or to assume $H_iJ_i\ge0$.

## 3. From residue discrepancy to actual sums

Use every mixed $Q=Wq$ from trial37.md §4, including $q\le X^{.4999}$,
with its original signed coefficients $c_{i;q,a}$. We first claim
\[
 \sum_Q \tau(Q)^D\max_{(a,Q)=1}
       |\Delta_Q(\mathcal F-\Lambda;a)|\ll_{D,A,w} X L^{-A}                \tag{6}
\]
for all fixed $D,A>0$. The last term of (1) is a two-free-factor term
with multiplier $m\le X^{.235}$ and coefficient bounded by $\tau(m)$.
The smooth log-scale cut and $\ell(t)$ have admissible dyadic derivatives
and $\log(muv)$ splits additively. Apply kl2-hb.md §§2–5. At the small
moduli $s=\log_X Q\le.49992$ use just the absolute estimate after
its (3), summed over all $r\mid Q$; $1.5s+.235\le.98488$.

The other term $\ell(t)(\mu*C)(t)$ has a free argument above $X^{.4635}$
and remaining multiplier $m\le2X^{.5365}$. With $z=X^{.251}$,
$\mu_z=\mu\,1_{[1,z]}$, the identity
\[
 \mu(m)=\sum_{j=1}^3(-1)^{j+1}\binom3j
       (\mu_z^{*j}*\mathbf1^{*(j-1)})(m)
\]
holds in this range by expanding $\mu*(\delta-\mu_z*\mathbf1)^{*3}$.
Apply four-compact.md §2 to its dyadic products: each restricted Möbius
argument is $\le X^{.251}$ and all other variables are free.
That proof needs a smooth dyadic cutoff and a lower support bound on
the large argument, not a transition of exactly factor two. For completeness
the small-$Q$ extension there is valid too: in a nonempty frequency block
$s+D'\ge1-O(\varepsilon)$ with $D'\le.5365+o(1)$ the exponent of the
remaining product. Thus $s\ge.4635-O(\varepsilon)$; the short frequency
conditions $N\ll R$ and $NZ=o(R)$ of its two cases follow respectively
from $D'-\nu\le.3765+o(1)$ and $v+\delta'\le.34467+o(1)$ in its notation.
If there is no such block, smooth Fourier decay pays the nonzero modes.
The floor, mean, endpoint and giant-variable arguments there are unchanged,
using the just noted small-modulus two-factor estimate. This proves (6).
To remove the centring, a separate input is required:
\[
 \sum_{\substack{X<t\le2X\\(t,Q)=1}}(\mathcal F-\Lambda)(t)
                 \ll_{A} X L^{-A}                                       \tag{7}
\]
uniformly for $Q\le X^{.53992}$. Here is the elementary PNT argument.

For $j=1,2$, the coprime harmonic moments of $\mu^{*j}(m)$ of log
degrees $0\le a<j$ vanish on the full half-line, with tails above
$X^\sigma$ bounded by $O_{\sigma,A}(L^{-A})$ for fixed $\sigma>0$.
Without the coprimality this follows from the classical PNT with
arbitrary log savings for $\mu$, the hyperbola identity for
$\mu*\mu$ (one factor $\le\sqrt{x}$), partial summation, and the
order-$j$ zero at 1 of $\zeta(s)^{-j}$. For coprimality convolve with
the coefficients of $\prod_{p\mid Q}(1-p^{-s})^{-j}$. Their absolute
harmonic sum is at most a fixed log power. The tail above $X^{\sigma/2}$
is power-small even with fixed log moments by Rankin, since
$\prod_{p\mid Q}(1-p^{-1/2})^{-j}=X^{o(1)}$
(use that the $l$th prime is at least $l+1$). For smaller multipliers
use the unrestricted tail from $X^{\sigma/2}$ and expand the logarithm.
These moment estimates also hold for sums with a smooth multiplier
identically one below $X^\sigma$, supported below $X^2$, of bounded
variation, by partial summation.

For the $\mu*C$ term sum the free variable first by coprime floors
and partial summation. The cost is $O(X^{.5365+o(1)})$; the main
integrand after summing over $(m,Q)=1$ is
\[
 \frac{\varphi(Q)}Q\log y\sum_m\frac{\mu(m)}m C(y/m),\qquad X<y\le2X.
\]
Here and below extend the cutoffs to positive real arguments by their
constant tails. The inner multiplier is 1 up to $X^{.536}$ and vanishes
above $2X^{.5365}$, so the moment estimate applies.

For the $\theta_B$ term write $t=muv$ with $u$ carrying $\tfrac12-C(u)$.
For $u\le X^{.49}$ sum $v$ first; otherwise that weight is $-\tfrac12$,
and sum $u$ first at fixed $v\le2X^{.51}$. The total floor cost is
$O(X^{.235+.51+o(1)})$. The main integrand is
\[
 \frac{\varphi(Q)}Q\log y
 \sum_{(m,Q)=1}\frac{\theta_B(m)}m
 \left(\sum_{\substack{u\le X^{.49}\\(u,Q)=1}}
          \frac{\tfrac12-C(u)}u
 -\frac12\sum_{\substack{v\le y/(mX^{.49})\\(v,Q)=1}}\frac1v\right).
\]
The second harmonic sum has lower cutoff scale $y/(mX^{.49})\ge X^{.275}$.
It equals $(\varphi(Q)/Q)\log(y/(mX^{.49}))+c_Q+
O(\tau(Q)X^{-.275})$ by coprime floors; $c_Q$ costs at most a fixed
log power by its divisor formula. The bracket is affine in $\log m$
up to the negligible error. Both moments of $\theta_B$ are small by
the $j=2$ estimate. This proves (7).

By trial37.md §4, $\sum_a|c_{i;q,a}|\ll L^{C_0}C_0^{\omega(q)}$,
and $\sum_q C_0^{\omega(q)}/\varphi(Wq)$ is at most a fixed log power.
Thus (6) and (7) replace $\Lambda$ by $\mathcal F$ **in the actual,
uncentred mixed term**, not only in its progression discrepancy. In
particular no probability-model extrapolation to the unsieved support
is made.

## 4. An elementary small-prime majorant

It remains to justify the deletion $P^-(t)\le X^\eta$ in the presence
of large, changing sieve weights. Formula (4) alone is not an adequate
absolute bound. Instead use (1), extending $\chi,\beta$ smoothly and
compactly outside $[0,2]$ without changing values on this interval.
Fourier inversion in $\log_X n$ has rapidly decreasing coefficient
densities. For fixed frequencies $\sigma,\tau$, put
$T=1+|\sigma|+|\tau|$. For the $\mu*C$ term the local series at $p$ is
\[
 \frac{1-z}{1-e^{i\sigma s}z},\qquad s=\log_Xp;
\]
for the second term the local series, apart from scalar Fourier weights, is
\[
 \frac{(1-e^{i\tau s}z)^2}{(1-z)(1-e^{i\sigma s}z)}.
\]
The constant half term uses $\sigma=0$. In both cases the absolute
coefficient at $z^a$, $a\ge1$, is bounded by
$8(a+1)\min(1,Ts)$ by factoring into two linear quotients and using
$|e^{iv}-1|\le\min(2,|v|)$. Define
\[
 g_T(t)=\prod_{p^a\parallel t}8(a+1)\min(1,T\log_Xp),\quad
 Z=X^{1/(1000T)},\quad \rho_p=16T\log_X p\quad(p\le Z).
\]
In particular $\rho_p\le.016$. Let $d_*$ contain the full prime powers
of $t$ for $p>Z$ and for $p\le Z$ occurring at least twice. Then
\[
 1_{P^-(t)\le X^\eta}g_T(t)
 \le \sqrt{1000T\eta}\ \tau(d_*)^4
                  \prod_{p\mid t,\ p\le Z}\sqrt{\rho_p}.                      \tag{8}
\]
Indeed for $p\le Z$ its contribution is at most
$\rho_p(a+1)/2$. Pull out one additional $\sqrt{\rho_p}$ from a prime
$\le X^\eta$ when it is $\le Z$; otherwise the prefactor is at least 1.

Put $R=X^{.08}$ and let $\mathcal D$ be integers $d\le R$ in which
each $p\le Z$ occurs either zero or at least twice. Then
\[
 \tau(d_*)^4\ll \sum_{\substack{d\mid t\\ d\in\mathcal D}}\tau(d)^{120}.       \tag{9}
\]
Split each small-prime power into pairs and triples, each $\le X^{.003}$,
and each larger prime power into single primes. Discard primes $>R$,
of bounded total multiplicity. Pack the rest consecutively into products
$\le R$, starting a new product only when the next factor would exceed
$R$. Each adjacent pair of completed products exceeds $R$ upon
multiplication, so there are fewer than 30 products. Use submultiplicativity
and the largest divisor count, including 1. This proves (9).

## 5. Paying the majorant against the true square

For $H=H_i$ or $J_i$ put $a_H=38$ or $36$, respectively. We claim
\[
 \sum_{\substack{X<t\le2X\\t\equiv b+h_i\bmod W\\P^-(t)\le X^\eta}}
        H(t)^2g_T(t)
 \ll \sqrt\eta(1+T)^{C_1}(X/W)K^{a_H-1}
         +O_w\big(\sqrt{T\eta}X^{.82+o(1)}\big).                             \tag{10}
\]
All constants may depend on the fixed trial. In particular the first
constant and $C_1$ do not depend on $w,X,T,\eta$, for $w$ large and $X$
large depending on $w$.

Fix $d$ in (9) coprime to $W$, and drop the factors $\sqrt{\rho_p}$
with $p\mid d$ in (8). Choose a random set $\mathcal P$ among primes
$w<p\le Z$, $p\nmid d$, by independent inclusion with probability
$1-\sqrt{\rho_p}$. The remaining product is exactly the expectation
of the indicator of no divisibility by $\mathcal P$. Majorize this
indicator by
\[
 \left(\sum_{\substack{a\mid t,\ a\le R\\a\mid\prod_{p\in\mathcal P}p}}
          \lambda_a\right)^2,\qquad\lambda_1=1 ,
\]
using the real coefficients given below, $\lambda_a=X^{o(1)}$ uniformly.

Expand $H^2$ as divisibility tests and constants as in trial37.md §4,
not as a pointwise absolute polynomial. The total absolute coefficient
cost is $X^{.58+o(1)}$ for $H_i^2$ and at most this for $J_i^2$. In a
joint CRT condition with $d\mid t$, two sieve divisors and the wheel,
each consistent test has counting error at most one, whether or not
some primes coincide. Including the sum over $d$ the combined error
before the prefactor in (8) is $X^{.58+3(.08)+o(1)}$. The main term is
exactly $(X/W)$ times an expectation under independent uniform local
residues for $t$ (full prime powers for $d$).

Let $I_p=1_{p\mid t}$ for $w<p\le X^{.13}$. In this product model,
\[
 \mathbb E[H^2\mid(I_p)]\ll K^{a_H}
       \prod_{w<p\le X^{.13}}(1+c/p)^{I_p}                                  \tag{11}
\]
for a fixed $c>0$. Indeed expand the **two root labels**, bounding
their profiles by their fixed suprema only after taking the local
conditional expectations. For $I_p=0$, at one prime the retained
single colour mean is $O(p^{-2})$, a matching retained pair contributes
$1/p+O(p^{-2})$ and a nonmatching pair $O(p^{-2})$ in absolute value.
There are 36 matching colours. For $H_i$ one erased colour alone gives
$1/(p-1)$ on either side (two choices), so the first-order coefficients
are 38 and 36. If $I_p=1$, all factors are $1/(p-1)$ since $p>w>176$,
giving a bound $1+O(1/p)$. Extend the sum of these local absolute
moments to unrestricted choices and use Mertens. Conditioning on $d\mid t$
does not affect this estimate beyond setting the required $I_p$ to 1;
higher digits are irrelevant.

After (11), fixing $d\mid t$ costs
$d^{-1}\prod_{p\mid d}(1+c/p)$. The other primes have normalization
$\prod(1+c/p^2)\ll1$ and tilted divisibility probabilities
$\alpha_p=(1+c/p)/(p+c/p)\ge1/p$. For the primes of $\mathcal P$ write
$\alpha(a)=\prod_{p\mid a}\alpha_p$, $h(a)=\prod_{p\mid a}\alpha_p/(1-\alpha_p)$
on squarefree products. With the same support as the sieve divisors put
$G=\sum_{a\le R}h(a)$, interpreting such sums only over products from
$\mathcal P$. The quadratic form is
\[
 \sum_{a,b}\lambda_a\lambda_b\alpha([a,b])
   =\sum_r h(r)^{-1}\left(\sum_{r\mid a}\lambda_a\alpha(a)\right)^2.
\]
Set the inner sums to $\mu(r)h(r)/G$. Inversion gives $\lambda_1=1$,
$|\lambda_a|\le h(a)/\alpha(a)=X^{o(1)}$ and the form $1/G$. In the
untruncated $h$ measure the mean of $\log a$ is
$\sum_{p\in\mathcal P}\alpha_p\log p\le\log Z+O_c(1)\le .001 L+O_c(1)$,
so by Markov $1/G\ll\prod_{p\in\mathcal P}(1-\alpha_p)$.

Averaging over $\mathcal P$ now costs at most a fixed constant times
\[
 \prod_{\substack{w<p\le Z\\p\nmid d}}
 \left(1-\frac{1-\sqrt{\rho_p}}p\right)
  \ll (T/K)\prod_{p\mid d}(1-1/p)^{-1},
\]
since $\sum_{p\le Z}\sqrt{\rho_p}/p\ll1$ by partial summation and
Mertens. When $Z<w$, use the trivial 1 and $T/K\gg1$.
Finally
\[
 \sum_{d\in\mathcal D}\frac{\tau(d)^{120}}d
      \prod_{p\mid d}\frac{1+c/p}{1-1/p}\ll (1+T)^{C_2}
\]
by the Euler product: the prime powers of order at least two cost a
convergent product and $\sum_{Z<p\le R}1/p\ll 1+\log(2T)$.
This proves (10).

Cauchy applied to (10) with $H_i,J_i$ gives the main scale
$(X/W)K^{(37+35)/2}=(X/W)K^{36}$ for the mixed term, times
$O(\sqrt\eta(1+T)^{C_1})$. Integrate against the rapidly decaying
Fourier weights and restore $\ell(t)$ and the normalization of (2).
Errors from the CRT floors vanish at fixed $w,\eta$. The $\Lambda$
piece of (1) on the deleted set consists only of prime powers of
exponent at least two. Finally, integers with $P^->X^\eta$ having
a repeated prime have count $O(X^{1-\eta})$, and all of
$\mathcal F,H_i,J_i$ are $X^{o(1)}$ pointwise by divisor bounds and
the local constant/indicator expansion. This proves the asserted
replacement and completes the reduction.

**Remaining task.** The positive coefficient 2 in a region of the
three-prime shell is not a positive lower bound for (2). One must
evaluate the signed interaction with the shifted mixed weight and
control all other shells jointly, or exhibit a different lower
minorant with a fully costed loss. No such last step is asserted here.
