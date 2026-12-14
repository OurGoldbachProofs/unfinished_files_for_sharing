# R97o · Derivative jumps, diffuse curvature and a hierarchy of sharp order prices

**Scope.** Genuine shifted-prime averages, either sign separately, not a sign estimate or a lower bound for twins. Inputs: [R97m](moment.md), [R97n](order-tail.md), including their BV and elementary upper-sieve inputs, and the fixed-order compact cap [LD12 (6)](../../round89/long-divisors/riesz.md). No priority claim. We allow infinitely many breakpoints accumulating even at the one used to obtain the lower bound.

## 1. Price at each integer degree

Use the same \(v_d=\log_X d,\ H=\mathfrak S_2 X/\log^2 X,\ [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\) as in R97n; \(h=2\) or \(-2\). For fixed integer \(r\ge1\), let c be any finite real signed measure supported in a compact subset of \((0,1)\). Set
\[
 f(x)=\int (a-x)_+^r\,dc(a),\quad R_c(n)=\sum_{d\mid n}\mu(d)f(v_d),
 \quad \beta_r=2/(2r+1),\quad E_j(c)=\limsup_X[1_{\omega(n)\ge j}R_c^2].
\]
Here \(\omega\) counts distinct primes. Then
\[
 \boxed{\quad E_j(c)\ll_r \|c\|_{\rm TV}^2\beta_r^j\quad(j\ge r+2),
 \qquad
 \limsup_{j\to\infty}\beta_r^{-j}E_j(c)\ll_r\sum_a |c(\{a\})|^2.\quad}       \tag{1}
\]
In particular **non-atomic c gives little o** at this scale. In the opposite direction, suppose that at some \(0<b<1/2\)
\[
                 \gamma=\big||c(\{b\})|-|c(\{1-b\})|\big|>0 .
\]
Then with a fixed integer \(C\) depending on c and r,
\[
     \liminf_X[1_{\mu^2(n)=1,\ j+2\le\omega(n)\le j+C}R_c^2]
                  \gg_{r,c}\beta_r^j\qquad(j\ge r+1).               \tag{2}
\]
Thus the critical multiplier for \([\rho^{\omega(n)}R_c^2]\) in this case is \(r+1/2\); the limiting prices are comparable to \((r+1/2-\rho)^{-1}\) from below, and divergent at and above it. As in R97n, **X tends to infinity first**, and the comparison uses finitely many disjoint order blocks before increasing their number. At the central breakpoint alone, or if all mirrored atom magnitudes match, we claim only (1), not (2).

For example, take the [LD49](../long-divisors/extremal.md) optimal test \(g_t\) at fixed \(a<1/2\). Its primitive \(f=1-G_t\) has the degree-one measure
\[
      c=\frac{\delta_a}{a+r_*}+
           \frac{2G_t(u)}{u(1-u)}1_{(b,d)}(u)\,du,
\]
where \(r_*\) is LD49's r. Thus the full absolute tail has order \((2/3)^j\). The remaining part with the atom removed has square tail \(O((2/5)^j)\), by writing the integral with its BV density k as
\(-\tfrac12\int (u-x)_+^2 dk(u)\) (density extended by zero). For \(t<m\) this last rate is itself sharp, by the jump at b. Cauchy bounds the unsigned or signed cross-tail of the two parts by \(O((4/15)^{j/2})\). None of these statements bounds the full signed average from above by the required constant.

## 2. Passing to shapes and integrating the breakpoint

For \(0\le\rho<r+1/2\) we first have
\[
                [\rho^\omega R_c^2]\ll_{c,r,\rho}1 .                  \tag{3}
\]
Here and below a coefficient depending on c is for fixed c. We give the changes needed in the two-frequency proof of [R97m §2](moment.md). Extend f to negative arguments by the same integral times a fixed smooth cutoff equal to 1 on \([-1,\infty)\) and zero below \(-2\); do not use the even extension, which can create a first-derivative kink at zero. The resulting transform is \(O_r(\|c\|_{\rm TV}(1+|\xi|)^{-r-1})\) by its distributional derivative of order \(r+1\). Choose \(\max(1,\rho)<\eta<r+1/2\). In trimming \(\omega\), replace \(30\log L\) by \((30+20\eta)\log L\), \(L=\log X\), so \((30+20\eta)\log2>8\rho+1\). All repeated-factor and largest-once-prime estimates are as there, using the Lipschitz bound of f. The Euler kernel of R97m (3) is unchanged, including the phase of all prime powers of M. On a dyadic frequency T multiply the square estimates there by \(T^{-2(r-1)}\), from the transform bound alone. The resulting bound for the squared supremum is
\[
 \ll_{c,r,\eta,\epsilon}
 \begin{cases}
 T^{2\eta-2r-1},&1\le T\le L,\\
 L^{2\eta-2r-1+\epsilon}(L/T)^{2r-1},& L<T\le L^6 .
 \end{cases}
\]
The tail above \(L^6\) costs \(O_{c,r,\eta}(L^{4\eta-12r})\), which vanishes. This proves (3), makes the contribution of orders above any fixed cutoff negligible as that cutoff grows (use a larger multiplier), and permits compact exhaustion at each fixed order as in R97m. In particular the true upper bound on any fixed finite range of orders \(l\ge3\) is \(K=3.243310\) times the corresponding ordinary simplex integral in limsup. No multiplicity-dependent constant is applied to this cap.

On j positive coordinates y, \(s=\sum y_i,\ y_A=\sum_{i\in A}y_i\), write
\[
 D_y(a)=\sum_{A\subseteq[j]}(-1)^{|A|}(a-y_A)_+^r,\qquad
 d\nu_j=\frac1{j!}\prod_i dy_i/y_i .
\]
For \(j>r\) this is supported on \([0,s]\) and \(D_y(s-a)=(-1)^{j+r+1}D_y(a)\). By Plancherel, the exact free-breakpoint formula is
\[
 \begin{split}
 M_j(R)&=\int_{s<R}\int_\mathbb R D_y(a)^2\,da\,d\nu_j(y)\\
 &=\frac{(r!)^2 R^{2r+1}}{(2r+1)!\pi j!}
         \int_0^\infty\frac{\log^j(1+\xi^2)}{\xi^{2r+2}}\,d\xi\\
 &\sim \frac{(r!)^2 R^{2r+1}}{(2r+1)!(2r+1)\pi}\beta_r^j .           \tag{4}
 \end{split}
\]
The last line is a lower bound for all \(j>r\). Indeed \(D_y^{(r+1)}=r!\sum_A(-1)^{|A|}\delta_{y_A}\), and radial homogeneity gives \(R^{2r+1}/(2r+1)!\) for passing from weight \(e^{-s}\) to the sharp cutoff. The substitution \(w=\log(1+\xi^2)\) leaves the factor \(\frac12e^{-(r+1/2)w}(1-e^{-w})^{-r-3/2}\) against \(w^j dw\). This proves (4) as for R97n (3), with j tending to infinity at fixed r.

For comparison, if \(c\) is supported in \([a_0,1-a_0]\), size bias at the last coordinate of a unit simplex of order l and scaling as in R97n (4) give the **explicit** bound
\[
 \int_{\sum x_i=1}\left|\int D_x(a)dc(a)\right|^2 d\mu_l^1(x)
 \le \frac{4(2r+1)\|c\|_{\rm TV}^2}{a_0(1-2^{-2r-1})}\,M_{l-1}(1)
                    \qquad(l\ge r+2),                            \tag{5}
\]
with \(d\mu_l^1=dx_1\cdots dx_{l-1}/(l!\prod_i x_i)\). In fact for a single breakpoint \(\int_{s<1}|D_y(a)|^2d\nu_j\le (2r+1)M_j(1)/(a(1-2^{-2r-1}))\) by integrating \(v^{2r}\) over \(1/2<v<1\); removing the last reciprocal leaves the difference at a and the signed reflection at \(1-a\). Apply Cauchy in \(|c|\). Formula (5) alone does not give the second assertion of (1).

## 3. A frequency test separating atoms from diffuse curvature

For \(j>r\) majorize \(\int_{s<1}|\int D_y(a)dc(a)|^2d\nu_j\) by e times its exponential version with weight \(e^{-s}\), denoted \(V_j(c)\). We show
\[
 V_j(c)\ll_r\|c\|_{\rm TV}^2\beta_r^j,\qquad
 \limsup_j V_j(c)/\beta_r^j\ll_r\sum_a|c(\{a\})|^2 .                  \tag{6}
\]
By Fourier inversion and the exponential integral in each coordinate, an upper bound up to an r-dependent constant is
\[
 \frac1{j!}\int_{\mathbb R^2}
  |\widehat c(\xi)\widehat c(\tau)|\,\frac{|L(\xi,\tau)|^j}
                           {|\xi\tau|^{r+1}}\,d\xi d\tau,\qquad
 L=\log(1+i\xi)+\log(1-i\tau)-\log(1+i(\xi-\tau)).
\]
Use principal logs. In taking the Fourier integral the inner kernel is first integrated **with** its phase:
\(\int_0^\infty e^{-y}(1-e^{-i\xi y})(1-e^{i\tau y})dy/y=L(\xi,\tau)\).
Fubini is valid even in absolute value before the coordinates are integrated, by Cauchy and the finiteness of
\(\int_0^\infty \xi^{-r-1}\log^{j/2}(1+\xi^2)d\xi\).

For \(\min(|\xi|,|\tau|)\le1\) use
\(|L|\ll\min(1,|\xi|)\min(1,|\tau|)\) by the integral. The contribution is \(O_r(\|c\|_{\rm TV}^2 C^j/j!)\). For the rest let the larger absolute frequency be in \([e^l,e^{l+1})\), the smaller in \([e^n,e^{n+1})\). If \(n\le l-2\), the modulus of L is at most \(n+C\): the quotient of moduli inside the log is comparable to \(e^n\), with bounded phase. This gives at most
\[
  O_r\left(\frac{\|c\|_{\rm TV}^2}{j!}
         \sum_{n\ge0}e^{-2rn}(n+C)^j\right)
             =O_r(\|c\|_{\rm TV}^2(2r)^{-j})=o_c(\beta_r^j).
\]
Here and below, a sum on a translated unit grid of \(e^{-\lambda t}(t+C)^j\) for \(t\ge0\) is bounded by \(O_{\lambda,C}(j!\lambda^{-j})\) by integrating on the unit interval to the right of each grid point.

In the remaining bands \(n\ge l-1\), take \(1+|\xi-\tau|\in[e^m,e^{m+1})\), \(0\le m\le l+2\). Thus \(|L|\le2l-m+C\). Use \(2|\widehat c(\xi)\widehat c(\tau)|\le|\widehat c(\xi)|^2+|\widehat c(\tau)|^2\), and set
\[
       h_l=e^{-l}\int_{-e^{l+1}}^{e^{l+1}}|\widehat c(t)|^2\,dt .
\]
Then \(h_l\le2e\|c\|_{\rm TV}^2\), and \(h_l\to 2e\sum_a|c(\{a\})|^2\) by averaging the two exponentials in the squared transform and using dominated convergence for \(|c|\otimes|c|\). The price is bounded by
\[
  \frac{O_r(1)}{j!}\sum_l\sum_{0\le m\le l+2}
      h_l e^{-(2r+1)l+m}(2l-m+C)^j.
\]
Put \(t=l-m/2\). The exponential is \(e^{-(2r+1)t-(2r-1)m/2}\). Sum on the t-grid first (\(t\ge-1\)) and then the convergent geometric m-series. This gives the first assertion of (6). Any fixed number of l bands contributes \(O_{c,r,l_{\max}}(C_{l_{\max}}^j/j!)\); use the limit of \(h_l\) on the others to obtain the second assertion. Size bias on the last simplex coordinate again bounds the ordinary order-l square by \(2e(V_{l-1}(c)+V_{l-1}(Jc))\) for \(l\ge r+2\), where J reflects about \(1/2\). Now (1) follows from the true compact cap and (3), summing a geometric series. This step is why a narrow but non-atomic curvature need not have the price of an individual kink in the large-order limit.

## 4. Lower bound even for an accumulation of kinks

The proof of R97n isolated a crossing by excluding finitely many bands. We instead pay **all** nontrivial outer-divisor interferences in mean square. In this section take \(0<a_0<\min(b,1/2-b)\) with \(\operatorname{supp}(c)\subset[a_0,1-a_0]\). Fix \(\eta>0\) so that \(4\eta<a_0\), and let \(0<R<\eta\) be decreased later independently of j. Use [R97n §§3–4](order-tail.md): t is the unordered product of j distinct primes \(p_i\), \(y_i=v_{p_i}>\epsilon,\ s=v_t<R\); q is prime with \(b-s<z=v_q<b\); \(n=tqm\) is squarefree and \(P^-(m)>X^\eta\). Keep the actual prime test on \(n+h\), but **no** exclusions (6) of R97n. Write \(\|\cdot\|_*\) for the square norm on labelled triples (i.e. square root of their \(H^{-1}\)-weighted sum of squares). Take \(X\to\infty\) at each fixed \(j\ge r+1\) and \(0<\epsilon<R/j\), then \(\epsilon\downarrow0\).

On these triples reflect c to \([a_0,1/2]\), each right-hand part taking the sign \((-1)^{\omega(n)+r+1}\); leave the midpoint itself alone. Write the resulting measure as \(c_n^*\), and denote by \(\tilde c\) the folding of the variation measure with positive sign on both sides. The change in the value of the sum from replacing \(v_n-a\) by \(1-a\) when reflecting is \(O_{j,\eta,c,r}(1/L)\) pointwise by Lipschitz continuity and bounded \(\omega(m)\). The total labelled count divided by H is bounded at each fixed \(j,\epsilon,\eta\) by R97n's two-root upper bound. Grouping divisors by their part in \(qm\), the interference-free summand is
\[
             -c_n^*(\{b\})D_y(b-z).
\]
Its absolute value is at least \(\gamma |D_y(b-z)|\). By R97n (5) with weight \(D_y(b-z)^2\), its squared norm has iterated liminf at least
\[
                  \frac{2\gamma^2\log2}{3\eta b}M_j(R) .            \tag{7}
\]
As there, this takes all the small factors of n for t, the number of possible q is uniformly bounded, and \(j+2\le\omega(n)\le j+1+\lceil2/\eta\rceil\).

The contributions with outer divisor \(1,m,qm\) vanish since \(s<a_0\) and \(v_m>1/2\). For outer divisor q, all the other contributions involve only
\[
        a\in [b-R,b+R]\setminus\{b\},\qquad
        \tau_R=\tilde c([b-R,b+R]\setminus\{b\})\longrightarrow0.
\]
The squared norm of this error has iterated limsup \(\ll_{\eta,b}\tau_R^2 M_j(R)\). Indeed use the two-root upper bound \(O_\eta(1/(tq))\) in H units at fixed t,q, then Cauchy in the indicated restriction of \(\tilde c\). In the limiting reciprocal sum the z-integral for each a is bounded by \((b-R)^{-1}\int_{\mathbb R}|D_y(u)|^2du\). The passage at fixed \(\epsilon,j\) uses only compact Mertens sums and continuous functions; either integrate their upper majorant against the finite measure first, or use uniform convergence in a. Constants in the resulting bound do not grow with j.

The rest consists of divisors \(d_0=u q^i\), \(i=0,1,\ 1<u<m,\ u\mid m\). The number of these is \(O_\eta(1)\) on each row. Cauchy in this list and \(\tilde c\), and the same two-root upper sieve as in R97n (7) for \(m=uw\), give for the squared norm
\[
 \ll_\eta \|\tilde c\|\sum_{i=0}^1\int
          \sum_{t,q}\frac1{tq}
          \sum_{\substack{X^\eta<u\le X^{1/2}\\P^-(u)>X^\eta}}
             \frac{|D_y(a-v_u-iz)|^2}{u}\,d\tilde c(a).
\]
The omitted range \(v_u>1/2\) cannot contribute. In the retained range \(X/(tqu)>X^{3\eta}\), and the local singular factor is bounded by 2 for all sufficiently large X at the fixed cutoffs. As in R97n, on any fixed subinterval of \([\eta,1/2]\) the inner reciprocal measure has mass \(O_\eta(|I|+1/L)\). Its limiting upper integral against each continuous nonnegative function is consequently at most \(O_\eta(1)\) times Lebesgue integral, uniformly on fixed equicontinuous bounded families (partition into short intervals first). Here the family indexed by \(a,y,z\) has this property at fixed j. We obtain \(\int_{\mathbb R}|D_y(u)|^2du\) times an \(\eta\)-dependent constant, then \(\int_{b-s}^b dz/z\ll_b R\). Thus the iterated upper squared norm of this error is
\[
                     \ll_{\eta,b}\|\tilde c\|^2 R M_j(R).           \tag{8}
\]
This estimate does not pay for the number of atoms or for an inverse distance between adjacent breakpoints.

By the reverse triangle inequality, first choose R so that the square roots of the last two error bounds together are less than half the square root of (7), then take the indicated limits. The bounded multiplicity and (4) give (2). In particular the lower result is not obtained by applying a finite-atom theorem with constants that could collapse under approximation of c.

## 5. What the estimates distinguish

For an interior cutoff not mirrored by another jump, (2) detects a jump of the r-th derivative at its actual order of smoothness. A degree-one ramp has critical multiplier \(3/2\), but the **square of the divisor sum of a quadratic ramp** has critical multiplier \(5/2\). This last object differs both from LD12's unsquared sum of quadratic weights and from the pointwise fourth power of a linear-ramp divisor sum. A smooth compact transition in the slope, constant near zero and zero near 1, admits representations in every degree by integrating by parts, so its absolute order tail beats every fixed geometric rate. Such smoothing changes the signed observable; no power saving in X or cancellation of its low orders follows.
