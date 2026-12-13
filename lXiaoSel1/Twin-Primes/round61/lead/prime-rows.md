# R61 · A large prime modulus, a very short multiplier, and a fixed number of factors

**Inputs.** This companion to [same-row](same-row.md) is independent of its typical-record theorem. It uses the second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed, [R53 reverse §§2–3](../../round53/lead/reverse.md) and classical prime estimates. No proof-level alteration of Hughes is assumed. The modulus here really is prime. The shortened factorization below is imposed on the **multiplier**, not the prime modulus.

## 1. The assertion

Fix a nonzero even integer h and \(0<\rho<1/2\). There are sufficiently large constants \(F,K\), K an integer, with the following property. Let
\[
 L=\log Y,\qquad \ell=\log L,\qquad
 \log D/\ell\longrightarrow\infty,\qquad
 \log D\le L^\rho,\qquad U=L^F,\qquad
 s=\log(\log D/\log U)\longrightarrow\infty .
\]
Given fixed \(b,\tau\ge0\) and \(A>0\), take **any fixed integer**
\[
                   k>4K+3+b+\tau+A .
\]
Except for \(O_{h,k,\rho,b,\tau,A}(Y/(L s^A))\) primes \(Y<q\le2Y\), the following holds **simultaneously** for all \(I\subset(D,2D]\) intervals of length \(\ge D/s^b\), and classes \(r\bmod m,\ m\le s^\tau,\ (r(qr+h),m)=1\):
\[
\begin{split}
 &\#\{d\in I:\ d\equiv r\ (m),\ P^-(d)>U,\ \Omega(d)=k,\
                            qd+h\ {\rm prime}\}\\
 &\qquad=
   (1+O(1/s))\,
      \frac{\mathfrak S_h}{J_h(m)}
      \frac{|I|}{L\log D}\frac{s^{k-1}}{(k-1)!},                         \tag{1}\\
 &\mathfrak S_h=
    \prod_{l\mid h}\frac l{l-1}\!
    \prod_{l\nmid h}\left(1-\frac1{(l-1)^2}\right),
 \quad
 J_h(m)=\prod_{l^e\Vert m}l^{e-1}\big(l-1-1_{l\nmid h}\big).
\end{split}
\]
Products are over primes. Squarefree d may be required without changing (1). Other residue classes are impossible, and \(J_h(m)\) is the exact number of allowed classes. The choice of D is made before the exceptional set; we do not take the union over all D. Finite lists of h and k with common admissible parameters can be imposed at once. The starting threshold F may be enlarged, fixed in advance.

For example take \(h=\pm2,\ I=(D,2D],m=1\). For almost every **prime** q in the dyad one gets asymptotic counts of primes \(qd+2\) and of primes \(qd-2\), each with the stated fixed number of large prime factors of d. The two multipliers need not agree. In particular a shifted output has exactly \(k+1\) prime factors, and q is its largest; this says **nothing** about \(d=1\). Even for D just above every fixed log power, the right side tends to infinity. K is not a numerical small constant.

## 2. A signed comparison, keeping the extraction weight

As in R53 take Hughes band parameter 2, \(\rho<\vartheta<1/2\), an admissible fixed \(\kappa>0\), and a fixed large log saving, say 1000. Take K from that estimate, \(w=L^{B_2}\) above its model threshold and \(F>C_\flat+B_2+100\). Let
\[
             \Lambda_w(n)=1_{P^-(n)>w}\prod_{l\le w}(1-1/l)^{-1}.
\]
Use bands starting at U with log endpoints \(2^i F\ell\) through \(2D\), retaining the complete ones. The four subsequences modulo four are legal Hughes bands, with starting coefficients \(2^jF\ell,\ 0\le j<4\); the last endpoints have log \(\le 2L^\rho\). Use the first color having K occupied bands, the first K therein, and extract one prime in each. With \(d=a u,\ a\) the extracted product, weight each choice by \(\prod_i(1+k_i(u))^{-1}\) over those K bands, \(k_i\) counting distinct prime divisors there. The total \(W(d)\) lies in \([0,1]\) and is one if such a color exists and no prime repeats.

For each test (even a shorter interval) and \(m\le s^\tau\),
\[
 \sum_{\substack{Y<q\le2Y\\q\ {\rm prime}}}
 \left|\sum_{\substack{d\in I,\ d\equiv r\ (m)\\P^-(d)>U,\ \Omega(d)=k}}
     W(d)(\Lambda-\Lambda_w)(qd+h)\right|\ll YD L^{-50}.              \tag{2}
\]
The same holds with squarefreeness imposed on u, **not** on a joint pair \((a,u)\). That option is unnecessary. To verify (2), take the phase for each q on the outside. As in R53 (3), split into output dyads \(x=YD/2,YD,2YD,4YD\), split off the unit class of a by characters, and cut \(a u\in I\) by the half-integer Perron integral. For each of the \(O_K((1+\ell)^K)\) possible lists, the complementary variable \(n=uq\) determines q and u uniquely, since \(u\le2D<Y<q\) eventually. Earlier failed colors and skipped bands can all be tested on u, as can \(P^-(u)>U,\Omega(u)=k-K\); the weights and the q phase are on this same complementary variable. The tag coefficients are individual prime characters and powers from Perron. Thus (2) follows from the printed estimate; the character, Perron and list costs are \(O(m L (1+\ell)^K)\) up to constants, and \(\log x\asymp L\). The total cost of higher prime powers in \(\Lambda\) is at most \(O(\sqrt{YD}L^2)\) by uniqueness of q, negligible here.

## 3. The full positive model, including very slow growth of D

For a fixed admissible test and every prime q under consideration, we have
\[
 \sum_{\substack{d\in I,\ d\equiv r\ (m)\\P^-(d)>U,\ \Omega(d)=k}}
       \Lambda_w(qd+h)
  =(1+O(1/s))\frac{\mathfrak S_h}{J_h(m)}
              \frac{|I|}{\log D}\frac{s^{k-1}}{(k-1)!}.                \tag{3}
\]
This time integrate the **largest** prime \(p\) of d, so \(d=v p,\ \Omega(v)=k-1,\ P^-(v)>U\). It suffices to take \(p\ge P^+(v)\), \(vp\in I\), \(p>U\); this representation is unique as a pair of integers even with multiplicity. Necessarily \(p>D^{1/k}\), and every prime divisor of v exceeds w and m. A nonempty variable interval has lower endpoint comparable to \(D/v\ge D^{1/k}/2\). There is one reduced class for p modulo m. Outside m each prime \(l\le w\) not dividing h excludes one unit class, all distinct moduli; divisors of h impose no condition, and the class at m already passes.

Here are details ensuring the model computation uses no uniformity beyond classical BV. Split the primes of the sieve into blocks
\((w^{2^{-i-1}},w^{2^{-i}}]\), \(i\ge0\), ending when the next upper endpoint is below 2. Within each block the sum of forbidden unit probabilities is \(O(1)\) and the survival product is bounded below, since \(2\mid h\). Use adjacent Bonferroni orders \(2(\lceil s\rceil+i)\) and one larger, combining the upper polynomials and subtracting single differences times the remaining uppers for the lower bound, as in R53 §3. The Euler relative gap is \(O(e^{-3s})\) by factorial tails. All moduli are
\[
                  m w^{O(1+s)}=D^{o(1)}
\]
since \(\log D=F\ell e^s\). For each selected squarefree product there is one unit class and at most \(O(1+\log\log w)\) occurrences of the term. Maximal prime BV at scale \(2D/v\) gives an absolute discrepancy per v \(O_N((D/v)(\log D)^{-N})\) for arbitrarily large fixed N, absorbing the occurrence count and \(\prod_{l\le w}l/(l-1)\ll\log w\). This bound is uniform even on a clipped interval next to \(P^+(v)\). The main multiplier on \(\int dp/\log p\) is
\[
 \frac1{\varphi(m)}
   \prod_{l\le w}(1-1/l)^{-1}
   \prod_{\substack{l\le w\\ l\nmid mh}}(1-1/(l-1))
         =\frac{\mathfrak S_h}{J_h(m)}(1+O(1/w)).
\]
The integral denotes ordinary logarithmic measure of the prime-variable interval.

Finally
\[
 \sum_{v:\ \Omega(v)=k-1,\ P^-(v)>U,\ P^+(v)\le 2D}1/v
   =\frac{s^{k-1}}{(k-1)!}+O_k((1+s)^{k-2}),\qquad
 \sum_v\frac{\log v}v\ll_k (\log D)(1+s)^{k-2}.
\]
Expand the reciprocal prime sum (repeated primes have reciprocal-square tail \(O(1/U)\)) and use \(\sum_{p\le 2D}(\log p)/p\ll\log D\). Thus the v's beyond \(D^{1/3}\) have harmonic weight \(O_k((1+s)^{k-2})\), and their integrals are bounded by \(k|I|/(v\log D)\). For the others no clipping occurs and \(1/\log p\) may be replaced by \(1/\log D\) with relative cost \(O((1+\log v)/\log D)\). Summing gives (3); the summed BV errors are negligible since \(m,D/|I|\) are bounded by fixed powers of s.

## 4. Removing the weight on prime rows

The loss from simply paying \(O(\log w)\) for the model would be serious for s growing slowly. Instead put an upper sieve on q in **both** sums. Write \(\mathcal D\) for all d in \((D,2D]\) in the factorization range of (2), and mark as bad any d with a repeated factor or no successful color. Then
\[
  \#\mathcal D_{\rm bad}\ll_k
             D/U+\frac D{\log D}(1+s)^{4K}.                         \tag{4}
\]
Indeed a square of a prime above U costs \(O(D/U)\) by counting multiples. Otherwise at most \(4(K-1)\) complete bands and one last partial band are occupied. There are \(O((1+s)^{4K})\) choices for this support. Its reciprocal prime mass is bounded in terms of K. For each support remove the largest prime \(p>D^{1/k}\) as in §3; its count is \(O_k(D/(v\log D))\) by the elementary upper estimate for primes, and the sum of \(1/v\) is bounded. This proves (4), independently of all the tests.

For every fixed \(d\in\mathcal D\) we have
\[
 \sum_{\substack{Y<q\le2Y\\q\ {\rm prime}}}
  \big((\log(qd+h))1_{qd+h\ {\rm prime}}+\Lambda_w(qd+h)\big)
                      \ll_h Y/L.                                    \tag{5}
\]
In the first term sieve the forms q and \(dq+h\) up to \(Y^{c}\), c sufficiently small and fixed. In the second sieve q to that level and \(dq+h\) only to w. The elementary dimension-at-most-two estimate in R53 (4) gives the two counts before multiplication by log weights as \(O_h(Y/L^2)\), \(O_h(Y/(L\log w))\), respectively. Indeed there are two excluded residues at primes testing both forms except at divisors of \(dh\), where just the zero residue of q is excluded. Their extra factor away from h is at most \(\prod_{l\mid d}(1+1/(l-2))\ll_k1\), since \(d\) is U-rough. The one-root case at 2 is harmless. No uniform lower-bound sieve for simultaneous primes is being used here.

Consequently the sum over all prime rows of the **whole** positive loss from bad d, counting both sides of (2) with either squarefree convention, is
\[
                    \ll \frac{YD}{L\log D}(1+s)^{4K}.
\]
This single bound dominates the loss in every tested subinterval and class. By Markov, outside \(O(Ys^{4K+2+b+\tau-k}/L)\) prime rows the loss is
\(O(Ds^{k-2-b-\tau}/\log D)\), sufficient for relative \(O(1/s)\) even in the smallest cells of interest. The same threshold for the retained signed discrepancy follows from (2) on a grid of spacing comparable to \(D s^{-b-3}\), summing over **all** grid intervals and residue classes. This adds only fixed powers of s, negligible next to \(L^{-50}\). Use the model (3) also at length \(D/(2s^b)\) (increase b there if necessary). Bracket any requested test by grid intervals on either side. The true counts are nonnegative, and \(\log(qd+h)=L+O(1+\log D)\) has relative variation \(o(1/s)\). This gives (1), including the option of disallowing every repeated prime.

**Quantifiers.** The exponent \(F\) can be taken fixed because the four colors start at \(2^jF\ell\), because the marked-prime BV is used at length at least \(D^{1/k}/2\), and because the last step sifts q, not a putative pair at any fixed d. Neither the small k layers nor a particular q are obtained by letting constants drift.
