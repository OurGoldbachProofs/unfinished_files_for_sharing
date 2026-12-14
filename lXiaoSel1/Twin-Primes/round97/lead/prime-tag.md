# R97z.4 · An internal prime tag and a second-order error on the true first band

Write \(L=\log X,\ \ell=\log L\), \(a=\pm2\) separately and
\(P=1_{\mathbb P}\). For any positive \(\Delta=o(1)\) with
\(\Delta L/\ell\longrightarrow\infty\), put
\[
 \mathcal D(\Delta)=
 \{d\le X^{.5+\Delta}:\ p\mid d\text{ for some prime }
                    X^{10000\Delta}\le p\le X^{.001}\}.
\]
On the **actual prime** sequence we get, for every fixed \(A,B>0\),
\[
 \boxed{\displaystyle
 \sum_{\substack{d\in\mathcal D(\Delta)\\(d,a)=1}}\tau_2(d)^B
 \left|\sum_{m\sim X}P(m)
          \left(1_{m\equiv a\ (d)}-\frac1{\phi(d)}\right)\right|
       \ll_{A,B} X L^{-A}.}                                       \tag{1}
\]
Here \(m\sim X\) means \(X<m\le2X\), \(\tau_2\) counts divisors, and the
starting X may depend on the asserted limits. No claim of this quality
for the complementary moduli is made. The prime tag may be subpower in X.
The point is **not** to vary a fixed epsilon in Maynard I.

As an application, on the [R97z.3](first-term.md) sample with
\(c\to0,\ cL/\ell^2\to\infty,\ Y=X^c\), keep \(\pi_a=\sum_{n\sim X}P(n+a)\)
and put \(b_X=L\pi_a/X\). Write \(M(\lambda),U_X,\mathcal K_f,J_f\)
exactly as there, with shift \(h=a\). For \(\Lambda\ge1,\ \Lambda c=o(1)\)
and \(|\lambda|\le\Lambda\) we obtain
\[
 \boxed{\displaystyle M(\lambda)=U_X+
     b_X\mathcal K_f(.5+(\lambda-1)c)+O_f(c^2(1+\Lambda)^4).}        \tag{2}
\]
In particular \(M(0)-M(1)=J_f c+O_f(c^2)\),
\(5.0264068087069991\le J_f\le5.0264068087069992\).
The factor \(b_X\) in (2) avoids charging an \(O(1/L)\) error when
\(c^2\ll1/L\). Neither statement estimates the still-longer residue
below the twin-prime threshold.

## 1. A balanced convolution

Here is the dispersion calculation used in (1). The method is in the
spirit of [Maynard I v2, §17](https://arxiv.org/pdf/2006.06572v2#page=63);
the special case below is proved directly. Let \(MN\asymp X\),
\(R\le X^{.002}\), \((\log R)/\ell\to\infty\), and
\[
   X^{1/2}R^{-.005}\le M,N,QR\le X^{1/2}R^{.005}.
\]
Use 1-bounded \(\alpha_n,\beta_m\) on \(n\sim N,\ m\sim M\)
with least prime factors \(>X^{.16}\), and assume
\(\sum_n\alpha_n\chi(n)\ll_{A,B}NL^{-A}\)
for every primitive nonprincipal character of conductor \(\le L^B\)
and every fixed A,B. Then
\[
 \sum_{q\sim Q,\ (q,a)=1}\ \sum_{\substack{r\sim R\ {\rm prime}\\(r,q)=1}}
 \left|\sum_{m,n}\beta_m\alpha_n
   \left(1_{mn\equiv a\ (qr)}
                   -\frac{1_{(mn,qr)=1}}{\phi(qr)}\right)\right|
 \ll_A X L^{-A}.                                                  \tag{3}
\]
Throughout this proof \(O(1)\) factors on the size estimates are harmless.
In particular \(N/Q,M/Q\in[R^{.99},R^{1.01}]\).

First insert \(r^{-1}1_{mn\equiv a\ (q)}\). All supported m,n are
coprime to r. Replacing \(1/(r-1)\) by \(1/r\) in the main term
costs \(O(X/R)\), since \(\sum_{q\sim Q}1/\phi(q)\ll1\).
The q-only discrepancy suffices for this inserted term. To see this, put
\[
 V=\sum_{q\sim Q}\sum_{b\bmod q}^*
  \left|\sum_{n\equiv b\ (q)}\alpha_n
       -\frac1{\phi(q)}\sum_{(n,q)=1}\alpha_n\right|^2
   =\sum_{q\sim Q}\frac1{\phi(q)}\sum_{\chi\ne\chi_0\bmod q}
                         \left|\sum_n\alpha_n\chi(n)\right|^2 .
\]
For primitive conductor \(d\sim D\) set \(q=kd\). Remove \((n,k)=1\)
by Möbius and Cauchy over \(s\mid k\). The multiplicative large sieve
on the primitive characters applied to \(\alpha_{su}\) gives
\[
 V(D)\ll\frac LQ\sum_{k\le 2Q/D}\tau_2(k)
           \sum_{s\mid k}(D^2+N/s)N/s
       \ll L^{C}(ND+N^2/D)
\]
for an absolute C; the remaining character on s has modulus at most 1
in absolute value. Thus all \(D>L^B\) suffice on taking B large enough,
since \(Q\le N R^{-.99}\). Smaller conductors use the assumed bound,
with \(O(N L X^{-.16})\) for deleting the n not coprime to k,
by roughness. There are \(O(L^{2B+O(1)})\) such induced characters per q.
Therefore \(V\ll_A N^2L^{-A}\). By Cauchy over q,m and at most
\(O(M/Q)\) occurrences of each invertible class of m, the q-only cost
is \(O((MQ)^{1/2}(MV/Q)^{1/2})\); the r sum costs \(O(1)\).

## 2. The two centered prime gates

Write \(\delta_r(z)=1_{r\mid z}-1/r\), and take arbitrary complex
\(|c_{q,r}|\le1\) on the admissible q,r in (3), zero off them.
After Cauchy over q,m the square of the remaining signed sum is
\(\ll MQ\,V'\), with
\[
 V'=\sum_q\sum_{m\in\mathbb Z}w(m/M)
   \left|\sum_{n:\ mn\equiv a\ (q)}\alpha_n\sum_r c_{q,r}
                        \delta_r(m-a\overline n_{r})\right|^2
\]
for a fixed nonnegative smooth function w of compact support at least
one on \([1,2]\). A bar with modulus subscript means modular inverse.
We need \(V'\ll_A (MN^2/Q)L^{-A}\). In the expansion,
\(n_1\equiv n_2\bmod q,\ (n_1n_2,q)=1\).

For equal tags \(r=s\), two hits require \(n_1\equiv n_2\bmod qr\).
Two hits, one hit times a mean, and two means therefore cost at most
a constant times, respectively,
\[
 QRN(1+N/(QR))(1+M/(QR)),\quad
 QN(1+N/Q)(1+M/(QR)),\quad
 (QN/R)(1+N/Q)(1+M/Q).
\]
All are \(O((MN^2/Q)R^{-.95})\).

For \(r\ne s\) use Poisson in m with period qrs. Since r,s are
distinct primes and the two gates have zero mean, their Fourier
conditions are **exactly** \((h,rs)=1\). Keeping the q residue,
the m sum for each q, pair of n's and pair of tags, before coefficients,
is
\[
 \frac M{qrs}\sum_{\substack{h\in\mathbb Z\\(h,rs)=1}}
 \widehat w\left(\frac{h M}{qrs}\right)
 e_q(ah\overline{n_1rs}_q)
 e_r(ah\overline{n_1qs}_r)
 e_s(ah\overline{n_2qr}_s),                                      \tag{4}
\]
where \(e_q(x)=\exp(2\pi i x/q)\) and the transform has negative sign.
Truncate at \(|h|\le H_1=R^{1.1}\); since \(qrs/M\ll R^{1.01}\)
the tails cost \(O_A((MN^2/Q)R^{-A})\) by Schwartz decay.
Call \(G(q,n_1,n_2)\) the sum of (4) over distinct r,s, with factors
\(c_{q,r}\overline c_{q,s}\), after removing \(M/q\).
In G retain \((n_1,r)=(n_2,s)=1\), not any other roughness conditions.
Cauchy after summing in the tags gives
\[
 |V'_{\ne}|\ll (M/Q)N
       \left(\sum_{q,n_1,n_2}|G(q,n_1,n_2)|^2\right)^{1/2}
      +O_A((MN^2/Q)R^{-A}).
\]
In the second moment extend to all \(n_i\sim N\) with the q conditions
above; their total number including q is \(O(N^2)\).

In this square let \(D=hr's'-h'rs\). If \(D=0\), reduced fractions
force \(h=h'\) and \(\{r,s\}=\{r',s'\}\), so the contribution is
\(O(N^2 H_1/R^2)\) with **no** \(X^{o(1)}\) loss. Otherwise fix
\(q,r,s,r',s',h,h'\), put \(n_2=n_1+kq\) and split \(n_1\)
into classes modulo \(d=[r,s,r',s']\ll R^4\). This freezes all tag
phases and coprimalities even when primes are shared across the two pairs.
We have \((d,q)=1\). The only phase left is
\[
            e_q(aD\overline{rsr's'}_q\,\overline{n_1}_q).
\]
For fixed k and class, complete the progression interval modulo q.
The [Weil bound](https://arxiv.org/pdf/2006.06572v2#page=37)
for complete Kloosterman sums gives
\[
 \ll Q^{1/2+o(1)}(1+N/(Qd))\, (D,q)^{1/2}.
\]
Indeed the progression variable runs through full periods and one
interval, and the normalized Fourier coefficients of an interval
have sum of absolute values \(O(\log(2q))\). The inverse coefficient
has gcd \((D,q)\); the additive coefficient is unrestricted.
Use \(|D|\ll H_1R^2\), \(O(1+N/Q)\) choices of k and at most d
classes. The four tag sums cancel \(1/(rsr's')\) in size.
Summing absolutely costs
\[
  \ll X^{o(1)} Q^{3/2} H_1^2 (1+N/Q)^2 R^4 (H_1R^2)^{1/2}
  \ll X^{o(1)} Q^{3/2} R^{11}\ll N^2 X^{-.19}.
\]
This proves (3), including the needed savings in the subpower range.

## 3. Removing the wall under the internal prime condition

Use [R97z.1](moving-wall.md) (1) for \(F=P+E\) and its exact (5)
for E. The indicated limits on \(\Delta\) suffice in that proof:
the BFI II logarithmic margin is \(\Delta L-O(1)\), and the remaining
strict power margins, including the initial divisor approximation,
are fixed. Below \(X^{.5-\Delta}\) use Bombieri–Vinogradov directly
on P. In the remaining range each mask of E admits the split

* \(W_4\): smallest and largest together, the two middle primes together;
* \(W_5\): the three smallest, the two largest;
* \(W_6\): the three largest, the three smallest.

Indeed each side has logarithm to base X within \(3\Delta+O(1/L)\)
of .5, by the **failed** placements defining the masks. Further masks
in \(a_j\) do not change that fact. Use precisely the multiplicative
cells of R97z.1 §1, with a fixed sufficiently large logarithmic exponent.
The cut-cell loss, including sorting, product endpoints, same-cell primes
and repetitions, has arbitrary log saving as there. On full cells
each side is a 1-bounded prime product sequence by disjointness,
and the character hypothesis of (3) follows by fixing all but one factor
and using prime Siegel–Walfisz on its full cell.

For \(d=qr,\ r\) a specified eligible prime, dyadically partition
q,r. All of \(M,N,QR\) have logarithms within \(3\Delta L+O(1)\)
of \(L/2\), whereas \(\log R\ge10000\Delta L-O(1)\).
Thus (3) applies. Moduli with \(r^2\mid d\) for any such r are
negligible by the trivial per-modulus bound \(O(X\tau_2(d)/d)\)
and summing multiples of \(r^2\); any fixed additional divisor powers
cost at most powers of L in this estimate by submultiplicativity.
Repeated counting of eligible moduli in (3) is harmless. For remaining
weights \(\tau_2(d)^B\) use Cauchy against the same trivial
per-modulus bound and divisor moments. The latter bound holds also
for a full cell because the products have bounded representation counts.
The difference between coprime and unconditional main terms is
\(O(X^{1-.16+o(1)})\) after summation, since any common prime exceeds
\(X^{.16}\). We have proved (1), with all log losses from cells and
dyadic intervals allowed for. Notice that (1) is not asserted for
moduli having only an arbitrary **composite** divisor in the indicated
interval.

## 4. The absolute strip and the first term

Use [R97z.3 §§1–4](first-term.md) for notation, the block polynomials
\(T_i,Z_i,U_N,V'_N\), the Fourier majorant W and \(V(Y)\). We improve
its (2) to
\[
 \frac1H\sum_{\substack{q\le\sqrt X Y^\Lambda\\P^-(q)>Y}} W(q)
    \left|\sum_{\substack{qm\sim X\\P^-(m)>Y}}P(qm+a)
                     -\frac{\pi_a V(Y)}{\phi(q)}\right|
       \ll_f c^2(1+\Lambda)^4.                                     \tag{5}
\]
All estimates are for fixed f and the same two common endpoints;
as in R97z.3 their shift by a costs \(X^{o(1)}\) rows before normalization.
Keep fixed \(0<\rho<\min(.001,\xi/40)\) with \(\xi\) from
R97z.1 (3). At stage \(1\le i\le N=\lceil c^{-1/2}\rceil\) use
\[
 \Delta_i=(4i+8+\Lambda)c,\qquad \epsilon_i=10000\Delta_i,\qquad
 \mathcal J_i=(\sqrt X Y^{-(4i+7)},\sqrt X Y^\Lambda].
\]
In particular \(\max\epsilon_i=o(1)\) and \(\min\Delta_i L\gg\ell^2\).
Moduli below the strip are handled as before by BV; throughout the
strip \(qd\le X^{.5+\Delta_i}\) for every divisor d in the polynomial
and q is recovered as the part supported above Y. If q has a prime
factor between \(X^{\epsilon_i}\) and \(X^\rho\), apply (1)
to \(qd\). If there is no such prime write \(q=AB\), where
A has prime factors \(Y<p<X^{\epsilon_i}\) and \(P^-(B)>X^\rho\).
In case \(A\ge X^{\rho/2}\), the prefix just crossing \(X^{\rho/2}\)
is \(\le X^\rho\). Thus the **fixed** margin argument of R97z.3 §2
([Maynard I v2 Theorem 1.1](https://arxiv.org/pdf/2006.06572v2#page=3))
applies to this prefix and the rest of \(qd\) with room \(\rho/2-o(1)\)
in the first inequality and fixed room in the other two. There is
no moving Maynard margin here.

In the remaining case \(A<X^{\rho/2}\) we have \(W(q)\ll_\rho W(A)\)
and now, uniformly,
\[
 \sum_{P^-(A)>Y,\ P^+(A)<X^{\epsilon_i}}
               \frac{W(A)}{\phi(A)}\ll_f \epsilon_i/c .
\]
Use the same Euler product as R97z.3 (4), **not** a restriction on
the size of A in that product: the prime list ends at \(X^{\epsilon_i}\).
In (5)–(6) there, the upper relaxation of B and the dispersed
estimate on E apply unchanged since \(A<X^{\rho/2}\) and
\(Adr\le X^{\rho/2+10\rho+o(1)}\). In particular d in \(Z_i\)
may share primes with the unrestricted B after this relaxation;
its conditional probability at such p is \(1/p\).
Both the actual and model charges are therefore
\[
 \ll_{f,\rho} L\Delta_i^2 b_i V(Y)
       \frac{\epsilon_i}{c}\frac{\log(\sup\mathcal J_i/\inf\mathcal J_i)}{L}
       +O_{A_0}(L^{-A_0})
 \ll_{f,\rho} b_i\Delta_i^4/c^2+O_{A_0}(L^{-A_0}).
\]
Here \(b_1=1\), \(b_i=(C/i)^{2i}+(C/(i-1))^{2i-2}\) for \(i\ge2\)
with an absolute sufficiently large C. Sum the factorial series and
use the old terminal \(V'_N\) bound
\(O_f((C/N)^{2N}/c^2)+O_{A_0}(L^{-A_0})\), smaller than \(c^2\).
All fixed log losses are allowed since \(i\le 2\sqrt L\) eventually.
This proves (5).

The remaining estimates in R97z.3 §4 already have the precision
needed: (7) there is \(O_f(c^2)\); repeats in the rough sum and
the replacement in (9) there have arbitrary log savings. The model
price is uniform for \(.5+\lambda c\in[.4,.6]\). To retain precision
keep \((\pi_a/H)V(Y)=b_X e^{-\gamma}c^{-1}(1+O_A(L^{-A}))\) by
Mertens with remainder, since \(\sqrt{cL}/\ell\to\infty\).
The Dickman probability with mean 1, second moment \(3/2\) gives
the same Taylor shift by c as before. This proves (2). Subtract
at \(\lambda=0,1\) and use \(b_X=1+O(1/L)\) and \(c/L=o(c^2)\)
to obtain the stated first-band formula. The remaining shift-prime
problem is not removed by a better expansion at this edge.
