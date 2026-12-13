# Independent audit of the smooth-modulus translated graphs

12 December 2026. Reviewer nt_scout, independent of author erh, audit 30. Both pinned inputs match their SHA-256 digests.

| Paper | SHA-256 |
| --- | --- |
| [Smooth-modulus addendum](long-prime-graphs-smooth.md) | bae44fbc00dc9a0798bb6bf4dced268ce4a6e73a4119f3da29163cb7cc0a578d |
| [Long prime graphs](long-prime-graphs.md) | ec5707d40e5b001b0d1eb60c34cfaeedb1a4134f6559f6ee278c01a63b0094f0 |

**Decision.** The one-graph assertion (B) and the version of the two-graph estimate with independent translates follow under their stated hypotheses. The proof uses an arbitrary common residue and gains endpoint uniformity by discretization. The short average is inside the absolute square and translates both the slope weight and the reflected prime test. For the new support to be nonempty one needs $a<\delta(\epsilon)/2$ because $q$ itself is a factor of the modulus. The calculation gives no single-translate conclusion, common-translate product estimate, or C4 sign bound.

## 1. Exact source and quantifiers

The source checked was Julia Stadlmann, [arXiv:2309.00425v3, Theorem 1, p. 1](https://arxiv.org/pdf/2309.00425v3#page=1), [version history](https://arxiv.org/abs/2309.00425v3) dated 22 February 2025. [Crossref metadata](https://api.crossref.org/works/10.1016/j.aim.2025.110190) matches [Advances in Mathematics 468 (2025), 110190](https://doi.org/10.1016/j.aim.2025.110190). I used the actual v3 theorem statement for the following check. I did not independently reprove the external theorem or compare the journal text line by line.

For each $\epsilon>0$ the theorem provides $\delta=\delta(\epsilon)>0$. Its quantifiers allow every real $X>1$, every integer $b$ and every $V>0$, and the displayed implicit constant depends only on $V,\epsilon$. In the notation of this review it states
\[
 \sum_{\substack{m\le X^{21/40-\epsilon},\ (m,b)=1\\
                 m\mid\prod_{\ell<X^\delta}\ell}}
 \left|\pi(X;m,b)-\frac{\#\{p'\le X:\ p'\text{ prime},\ (p',m)=1\}}
                              {\varphi(m)}\right|
 \ll_{V,\epsilon} X(\log X)^{-V}.
\]
The index $\ell$ runs over primes. This is a count of primes, so no prime-power error is needed to get a log-weighted prime count by partial summation.

* **Size.** The exponent $1/2+1/40$ is $21/40=0.525$. For $N/4\le X\le3N/4$, $N^{21/40-2\epsilon}/X^{21/40-\epsilon}\le4^{21/40-\epsilon}N^{-\epsilon}$. The restriction $\epsilon<1/80$ keeps $21/40-2\epsilon>1/2$.
* **Smoothness and squarefreeness.** Since $N^{\delta/2}/X^\delta\le4^\delta N^{-\delta/2}$, every prime in (A) satisfies the strict source cutoff eventually. The product has each prime once. Thus $m=qd$ is squarefree, $q\nmid d$, $d$ is squarefree and $q<N^{\delta/2}$. There is no assertion for a smooth nonsquarefree modulus. No lower numerical bound for $\delta$ is needed. The old support in (1) of the base paper is still available independently via the base estimate.
* **Residue.** One integer $b=N$ serves the entire added reduced-modulus family, even when $N>X$. The constant is independent of this choice. There is no maximum over residues inside the modulus sum. In particular, the condition $d\mid k$ at the surviving low frequencies has the exact consequence $x=N-qk\equiv N\bmod qd$, and switching to an interval of $x$ does not change that class. The possibility of a different Fourier phase for each label is handled by partial summation after an absolute error estimate.

## 2. From a single endpoint to arbitrary subintervals of the central range

Write $D_*=N^{21/40-2\epsilon}$ and restrict $m$ to the fixed reduced family of (A) with $(m,N)=1$. Put
\[
 E_m(X)=\pi(X;m,N)-\pi(X)/\varphi(m),\qquad I=[N/4,3N/4].
\]
The change of numerator from the source costs at most $\omega(m)/\varphi(m)\ll L$, where $L=\log N$. Its total $O(D_*L)$ is negligible for all fixed log savings. The inclusion of the entire fixed family at each $X\in I$ follows from §1, and positivity of the summands permits this restriction. Thus $\sum_m|E_m(X)|\ll_{V,\epsilon}NL^{-V}$ at every such fixed $X$.

For any fixed $v\ge0$ the elementary bound $|E_m(X)|\ll N\tau(m)/m$ gives
\[
 \sum_m\tau(m)^v |E_m(X)|
 \le \left(\sum_m |E_m(X)|\right)^{1/2}
      \left(\sum_m\tau(m)^{2v}|E_m(X)|\right)^{1/2}
 \ll_{v,V,\epsilon} N L^{-V/2+O_v(1)}.
\]
Here $\sum_{m\le N}\tau(m)^w/m\ll_w L^{O_w(1)}$ for every fixed $w$, from the Euler product. Each $m$ permits at most $\tau(m)$ choices of its prime label $q$, which then determines $d$. Hence $v=c+1$ suffices for the entire coefficient multiplicity. Fixed overlaps with the original support may be assigned to one family.

A grid on $I$ with $O(L^D)$ points including both endpoints and mesh at most $N/L^D$ gives
\[
 \sum_m\tau(m)^v\sup_{X\in I}|E_m(X)|
 \ll N L^{D-V/2+O_v(1)} + D_* L^{O_v(1)}
                         + N L^{O_v(1)-D}.
\]
Indeed the variation of each count between neighboring grid points costs at most $O(1+N\tau(m)/(mL^D))$ by counting integers in the class and in the interval. The grid maximum is bounded by the sum over the grid, and the interpolation cost is incurred only once per modulus. Choose $D$ for the desired saving, then $V$. This supplies independent choices of endpoint for each modulus while keeping the common residue fixed.

Taking differences and partial summation by $\log x$ costs $O(L)$ for any subinterval $I'\subset I$. Endpoint atoms may alternatively be allowed an extra $O(L)$ per modulus. The prime number theorem with arbitrary fixed log saving, multiplied by $\sum_m\tau(m)^v/\varphi(m)\ll_v L^{O_v(1)}$, converts the numerator of the main term to real interval length. Thus for all $U>0$,
\[
 \sum_m\tau(m)^{c+1}\sup_{I'\subset I}
 \left|\sum_{\substack{x\in I'\\ x\equiv N\bmod m}}P(x)
                    -\frac{|I'|}{\varphi(m)}\right|
            \ll_{c,U,\epsilon} NL^{-U}.                              \tag{1}
\]
The scale is the full $N$, even for very short subintervals. The source supplies no relative short-interval estimate.

The $P^\sharp$ comparison in [the base paper §2](long-prime-graphs.md#2-small-denominators-in-the-slope-fourier-transform) works at this level. In a reduced class, primes below $y=\exp(L^{1/10})$ outside the modulus each remove one progression class. Consecutive Bonferroni truncations at even degree $j\asymp_U\log L$ and $j-1$ have independent gap bounded by $(e\sum_{\ell<y}1/\ell\,/j)^j$, made smaller than any required log power. The cumulative rounding cost is $O(C_y y^j)=N^{o(1)}$, absorbed by the full length $N/m\ge N^{19/40+2\epsilon}$. The adjusted density is $(m/\varphi(m))(1+O(L/y))$. This gives the same aggregate bound as (1), after allowing the divisor moments. For $(m,N)>1$, $P$ vanishes since $m<N/4$ and a prime in $I$ cannot have any common prime with $m$. A common factor below $y$ also kills $P^\sharp$. The remaining cost is at most
\[
   NL^{O_c(1)}\sum_{\ell\mid N,\ \ell\ge y}\ell^{-1}
           \ll NL^{O_c(1)}/y,
\]
by summing the progression length against $\tau(m)^{c+1}$ and using $\tau(\ell n)\le2\tau(n)$. This completes the added-support comparison for $P-P^\sharp$.

## 3. Geometry and the translates

Use exactly the boxed coefficients, $p\in(N/Q,2N/Q)$ prime, and the zero-extended periodic representatives $f_q$ from the base paper. On the original box,
\[
 0.275N\le q(Aq+B)\le0.725N,\qquad
 0\le qi<2QT=o(N)
\]
for every $i<T=\lceil L^K\rceil$ and fixed $K$. The same holds on the other line. Thus all translated reflected arguments still lie in $I$, all marked slopes are strictly between zero and $p$, and no wrapping replaces an actual arithmetic input. The enlarged intercept average is only used to bound a nonnegative square. Its cost is $O(p/\#\{B\})=O(1)$.

For a fixed interval of labels absorb the restriction in $b_q$. The equal-weight average takes the form $T^{-1}\sum_{i<T}f_q(Aq+B+i)$. On the whole intercept field, inversion and orthogonality give precisely
\[
 \sum_{h\bmod p}|\mathcal K(h)|^2
     \mathbb E_A\left|\sum_q b_q\widehat f_q(h)e(hAq/p)\right|^2,\qquad
 \mathcal K(h)=T^{-1}\sum_{i<T}e(hi/p).
\]
This identity would change if only the primality argument were shifted. The geometric sum gives the stated bound on $\mathcal K$. For each label Parseval gives
$\sum_h|\widehat f_q(h)|^2\ll_c L^{C_c}$ for a fixed exponent $C_c$, since $|W_q(k)|\le\tau(k)^{c+1}$ and $|P|+|P^\sharp|\ll L$. The two pieces separately satisfy the same estimate.

For $H=L^R$ call the frequencies major according to the base paper. The number of such frequencies is $O(H^2)$ since each $r\le H$ permits $O(H)$ integers $rh-bp$, each determining $h\bmod p$. Split as follows.

1. **Away from zero.** Whenever $\|h/p\|\ge1/(2H)$, $|\mathcal K(h)|\le2H/T$. Cauchy in $q$ followed by Parseval in $h$ gives, even over all such frequencies,
\[
  \frac{4H^2}{T^2}\sum_q|b_q|^2
         \sum_{q}\sum_h|\widehat f_q(h)|^2
       \ll_c QL^{C_c}\frac{H^2}{T^2}\sum_q|b_q|^2 .                 \tag{2}
\]
This independently gives a slightly stronger bound than the addendum's $H^4/T^2$.
2. **Major and near zero.** If $\|h/p\|<1/(2H)$, any approximating $b/r$ with $r\le H$ and error $\le2H/(rp)$ must be an integer, since otherwise $\|b/r\|\ge1/H$ and $2H/p=o(1/H)$. Thus $\|h/p\|\le2H/p$. Partial summation of the Fourier phase costs $O(1+H)$ and adds no residue condition. The $k$-interval maps to an $x$-interval in $I$ with the single class $N\bmod qd$. Equation (1), the model comparison, the basic support estimate and division by $p\asymp N/Q$ give $\sum_q|\widehat f_q(h)|\ll QL^{-U}$ for any fixed $U$, increasing the input saving. Cauchy with $\max_q|\widehat f_q(h)|\ll L^{C_c/2}$ pays for all major frequencies.
3. **Minor.** One may discard the factor $|\mathcal K|^2\le1$. Dirichlet approximation gives $H<r\le p/H$ and error $\le1/r^2$. With $s=\#\{A\}\asymp p/Q$, the absolute Gram row sum is at most a constant times $(1+Q/r)(1+(r/s)\log(2r))\ll_a QL/H$. This follows by splitting the label differences into intervals of length $\lfloor r/2\rfloor$ with spacing at least $1/(2r)$ modulo one, then summing the geometric bound $\min(1,1/(s\|n h/p\|))$. The last inequality uses $Q/p\ll N^{-2a}$ and $Q\ge N^a$. Summation by Parseval costs $\ll Q L^{C_c+1}H^{-1}\sum|b_q|^2$.

Thus for a desired exponent $M'$ on fixed intervals one can choose $R>M'+C_c+2$, then $K>R+(M'+C_c+2)/2$ using (2), then increase the exponent in (1) to pay for major counts, partial summation and polynomial log factors. All are fixed before $N$ tends to infinity. No selection of the intercept shifts depends on the prime data.

## 4. Maximal interval and the second coordinate

Each interval of labels in a padded dyadic block decomposes into at most two dyadic intervals per scale. Cauchy costs $O(L)$ times the sum of the squared sums over all dyadic intervals. At each of $O(L)$ scales the squared outside-weight norms add exactly. Reserving two more log powers therefore proves (B) with the order of expectation and supremum as stated. It holds for $b_q$ fixed independently of $(A,B)$, as in the base paper.

For independent graph pairs denote the averaged prime terms by $U,V$ and the corresponding averaged model terms by $U^\sharp,V^\sharp$, as functions of $q$. The uniformly and independently translated product difference equals
\[
             (U-U^\sharp)V+U^\sharp(V-V^\sharp).
\]
For the first term condition on the entire second graph and put $b_q=\alpha_q V(q)$, and reverse the roles for the second. Jensen on the translates and the separate square bounds under intercept enlargement give $\mathbb E\sum|b_q|^2\ll_c QL^{O_c(1)}$. These bounds are uniform in $T$ within the no-wrap range. Reserve the extra log powers in $M'$ at the outset. This gives the translated analogue of the base paper's (2). Averaging identical shifts on both coordinates would prevent this factorization. Replacing the squared modulus of the translated mean with the mean of the squared moduli would also lose the suppression in (2).

This is a paper review only. No Lean run, submission or broader correctness certification is implied.
