# R97-L25 · Both signs at the exact square-root cut on genuine shifted primes

**Paper transfer, using a preprint as stated.** Here the order grows **with X**. This is not [L24b](three-orders.md) at a limiting value of b, nor an assertion at any fixed order. The decisive input is [Hughes, 2612.15815v1, Theorem 12, second display](https://arxiv.org/html/2612.15815v1#S1), with the precise bands of §2. We use its written statement, not a fresh proof of it or a Lean replay. The author's verification and external hypotheses are discussed in the last paragraph of his §1. We need neither a prime-pair estimate for an individual multiplier nor any independence assumption on factors of actual shifted primes.

## 1. Statement

Fix \(h=+2\) or \(-2\). Put \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\) over primes. Write \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\), \(I_j=1_{\mu^2(n)=1,\,\Omega(n)=j}\). For a squarefree n let \(p=P^-(n)\), and define
\[
        A(n)=\sum_{d|n,\ d<\sqrt n}\mu(d),\qquad
        A^\#(n)=\#\{d\mid n/p:\sqrt n/p<d<\sqrt n\}.
\]
Pairing at p, A is exactly the sum of \(\mu(d)\) over these oriented divisions. The two complementary orientations have equal sign for odd j and opposite sign for even j. Fix \(1/2<\alpha<\beta<1\). Uniformly over **every odd integer** \(j\in[\alpha\ell,\beta\ell]\) and **each** sign \(\sigma=\pm1\),
\[
       \boxed{\quad [I_j1_{A^\#=2,\,A=2\sigma}]\asymp_{\alpha,\beta}2^j.\quad}         \tag{1}
\]
In particular \([I_j A^2]\gg_{\alpha,\beta}2^j\) on each of these odd orders. We do not apply a fixed-order upper bound for a squared kernel uniformly in j; our matching upper bound in (1) is for counts and the first unsigned incidence. This distinguishes a single unordered division with a prescribed sign from a lower bound on rows of either sign combined.

## 2. The moving band and the freedom on its complement

Choose \(1-\alpha<\vartheta<1/2,\ 0<\kappa<\min(1-\beta,\vartheta,(1-2\vartheta)/3)\). Take Hughes's \(c=2\), log saving exponent 10, shift \(\nu=-h\), band weight identically 1, and constants \(K=K_0\ge1,\ B\) from that theorem. Use \(w_i=16^{i-1}L^\kappa\), up to \(2w_i\le L^\vartheta\). For any K consecutive bands starting at i, put \(w=w_i\); a product a of one prime with log in \((16^s w,2\cdot16^s w]\) for each \(0\le s<K\) belongs to \(\mathcal A_i\). Thus
\[
    w<\log a\le A_0 w,\qquad A_0=2(16^K-1)/15,\qquad
    \sum_{a\in\mathcal A_i}1/a=(\log2)^K+o(1).
\]
With \(z=L^{\max(B,2)}\), \(\Lambda_z(u)=\prod_{p\le z}(1-1/p)^{-1}1_{p\nmid u}\) (the indicator is per prime), Hughes gives
\[
 \sum_g\left|\sum_{\substack{a\in\mathcal A_i\\ X<ag+h\le2X}}
          (\Lambda-\Lambda_z)(ag+h)\right|\ll X L^{-10}.               \tag{2}
\]
The constant is uniform in i. In particular we may multiply the inner sum by **any bounded function of g**. It may depend on i, X, j and the chosen sign, but **not** on the particular a.

Put \(D=A_0+3,\ C=2^{130}D,\ k=j-K-2\), and use the auxiliary prime pool
\[
    \mathcal R_i=\{p:Cw<\log p\le .01L\},\qquad
    \lambda_i=\sum_{p\in\mathcal R_i}1/p
              =\log(.01L/(Cw))+o(1).
\]
Take all starts i with \(|\lambda_i-k|\le\sqrt k\). There are \(\asymp\sqrt k\) such starts: the means drop in steps \(\log16+o(1)\), from \((1-\kappa)\ell+O(1)\) to \((1-\vartheta)\ell+O_K(1)\). These constants are fixed before letting X grow; k tends to infinity uniformly. Write \(\lambda=\lambda_i\).

## 3. Many isolated orientations of the auxiliary primes

For every squarefree product R of k primes in \(\mathcal R_i\) with \(\log R\le .1 L\), consider a factor \(b\mid R\). Call b isolated if
\[
             |\log b'-\log b|>D w\quad(b'\mid R,\ b'\ne b).
\]
For either parity of \(\Omega(b)\) one has
\[
 \sum_R\frac1R\,\#\{b\mid R:\ b\text{ isolated, prescribed parity}\}
       \gg 2^k\lambda^k/k! .                                         \tag{3}
\]
No independence of the \(2^k\) different subset sums is needed. Indeed draw k **independent** pool primes with probabilities \(1/(\lambda p)\), only as a device to evaluate this reciprocal sum. Fix an arbitrary subset of the k indices before drawing. Repetition costs \(o(1)\). By Mertens, \({\bf E}\log R=(k/\lambda)(.01L+O(1)-Cw)\le .011L\), so the length rejection costs at most .11.

Let \(N_m\) count all drawn labels with \(\log p\le Cw e^{m+1}\), \(m=0,1,\ldots\). Uniformly \({\bf E}N_m\le1.01(m+1)\) for large X. Except with probability \(<.001\),
\[
                    N_m\le(5/4)(m+1)+100 \quad\text{for every }m.       \tag{4}
\]
Apply Markov with multiplier 9/8: \(\log(9/8)>.117\) gives a total at most \(e^{-11.7}\sum_{m\ge0}e^{-.02(m+1)}<.001\).

If isolation fails, take a largest flipped prime, say \(\log p\in(Cw e^m,Cw e^{m+1}]\). Fix its index and condition on all other labels. For the failure *together with* (4), those other labels up to this scale must themselves satisfy the upper count in (4). Each can flip or not, with sign determined by the original fixed subset. Thus at most \(2^{(5/4)(m+1)+100}\) candidate sets remain. For each such choice, the missing log must belong to an interval of length \(2Dw\), within the designated scale. Its conditional probability is at most \(3D/(\lambda C e^m)\) by Mertens with reciprocal error \(O(1/\log P)\) at lower endpoint P; use \(w\to\infty\). Summing over the k possible indices and m costs less than \(10^{-5}\) since \(k/\lambda\le2,\ (5/4)\log2<.9,\ \sum_{m\ge0}e^{-.1m}<11\). This conditions on the other labels only, not on a postselected largest value. Hence more than half the reciprocal mass is retained for every fixed subset. Sum over \(2^{k-1}\) subsets of the desired parity and divide by \(k!\) to prove (3).

## 4. Force exactly two valid orientations

For each such pair R,b take a genuine prime q in
\[
                  \sqrt X e^{-.6w}<q b\le \sqrt X e^{-.4w}.
\]
Take \(g=Rqr\) with r another genuine prime, \(r\ne q\); restrict both q,r to \(>X^{.38}\). Define \(\gamma_i(g)\) as the number of such representations including the parity condition \((-1)^{1+\Omega(b)}=\sigma\). This is independent of a. It is at most 2: g recovers R and the unordered pair of big primes, and for each q at most one isolated b fits the interval. These conditions do not include the output primality or the interval test on \(ag+h\).

If \(n=ag\sim X\), the least prime p of n lies in the first band, \(w<\log p\le2w\). There are j distinct factors. Any valid d contains exactly one of q,r, since \(aR<X^{.11}\) and \(qr>X^{.76}\). Consider the orientation containing q. It must have the form \(d=q b' a'\), \(b'|R,\ a'|a/p\). The gap from \(qb\) to \(\sqrt n\) in logarithms lies in \((.4w,.61w)\). Validity implies \(|\log b'-\log b|<(A_0+3)w\), hence \(b'=b\). Then \(a'=1\), since any added band prime is already larger in log than the gap. Conversely \(qb\) is valid. Complementation accounts for exactly one more orientation, with the same sign when j is odd. Thus **every represented row** has \(A^\#=2,\ A=2\sigma\). Different starts i refer to disjoint rows because the least prime identifies i. The same argument works with \(X<ag+h\le2X\) up to the harmless end shift.

## 5. Genuine prime replacement, including the model computation

Use \(\gamma_i\) in (2). For fixed a,R,b,q let \(Y=X/(aRq)\), so \(X^{.39}<Y<X^{.61}\) eventually, uniformly: \(q\le\sqrt X\), \(R\le X^{.1}\), \(q>X^{.39}\). For r in the required interval the \(X^{.38}\) cutoff is automatic. The Cramér sum over primes r in the interval, with \(r=q\) excluded, is
\[
              \sum_r\Lambda_z(aRqr+h)
                        =(\mathfrak S_2+o(1))\,Y/\log Y.               \tag{5}
\]
Here every factor of aRq exceeds z. Each odd prime \(\ell'\le z\) forbids one reduced residue of r, while 2 forbids none. For detail, use Bonferroni through the even order \(J=2\lceil(\log L)^2\rceil\) and the next odd order; squarefree odd moduli are at most \(z^{J+1}=Y^{o(1)}\) with coefficient at most one in absolute value. For each fixed a,R,q use [Bombieri–Vinogradov in the maximum endpoint and residue form](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3), with partial summation for prime counts. The total error is \(O_A(Y(\log Y)^{-A})\) for any fixed A, uniformly in the coefficients, and endpoint changes and \(r=q\) are negligible. The model truncation error is bounded by \((\sum_{2<\ell'\le z}1/(\ell'-1))^J/J!\), smaller than any log power. Multiplying by \(\prod_{\ell'\le z}(1-1/\ell')^{-1}\ll\log z\) leaves the factor \(2\prod_{2<\ell'\le z}(1-1/(\ell'-1)^2)\). This proves (5) without a hypothesis on any fixed pair of linear forms.

By Mertens \(\sum_q1/q\gg w/L\) throughout the displayed q window (the endpoint error \(O(1/L)\) is smaller). Equations (2), (3), (5), after dividing by the log of the output and removing prime powers, give at each i
\[
      \frac1H\sum_{a\in\mathcal A_i,g}\gamma_i(g)
              1_{\{X<ag\le 2X,\ ag+h\ \mathrm{prime}\}}
       \gg_{\alpha,\beta} \frac{w}{L}\,2^k\frac{\lambda^k}{k!}
                                -O_{\alpha,\beta}(L^{-9}).
\]
Here the a reciprocal sum is bounded below; a is recovered from the bands, so the prime power and endpoint error uses at most two representations per row, also for composite outputs. The interval \(X<ag+h\le2X\) in (2) may therefore be shifted back. We have \(w/L\asymp_C e^{-\lambda}\), and \(e^{-\lambda}\lambda^k/k!\gg 1/\sqrt k\) by Stirling in the selected range. Summing over the disjoint \(\asymp\sqrt k\) starts and allowing multiplicity 2 yields the lower bound in (1).

## 6. A uniform first-incidence upper bound

We give the matching bound \([I_j A^\#]\ll 2^j\) without Hughes. This strengthens the fixed-order crude pivot charge of [L18 §2](low-pivots.md) for the present moving range. Let \(p=P^-(n)\), and for each valid oriented split of \(n/p\) write the two sides as \(qA,rB\), with q,r the largest primes on their respective sides. Use \(t=\log p/L\). For large X, \(t\le 2/j\), and each side has log at least \(.4L\). Take dyadic \(a_1,a_2\in(0,1]\) so that
\[
   a_1L<\log q\le2a_1L,\qquad a_2L<\log r\le2a_2L .
\]
Both \(a_i\gg1/j\); set \(d=\min(a_1,a_2)\). Write \(\mathcal S(m)=\prod_{\ell'>2,\,\ell'|m}(\ell'-1)/(\ell'-2)\).

For fixed \(p,A,B,q\) with \(Y=X/(pABq)\), r has the two prime tests r and \(pABqr+h\). Their count in \(Y<r\le2Y\) is
\[
             \ll \mathcal S(pABq)Y/(a_2L)^2,
\]
as \(\log Y\gg a_2L\) whenever a possible r exists. This is the elementary two-root upper sieve with level any sufficiently small fixed power of Y: the odd primes dividing the slope have one rather than two forbidden residues, the prime 2 has one, and the divisor-weighted CRT rounding errors are absorbed by the level margin. Equivalently apply the standard sieve upper bound of fixed dimension two as in [L4 of round 95](../../round95/literature/least-tv.md). The constant is absolute, uniform in the varying slope since decreasing local counts preserves the dimension upper hypothesis. The q reciprocal cost for fixed p,A is \(\ll t/a_1\): its log interval from validity has width at most \(\log p+O(1)\); sum the prime upper bound on dyads using \(\log q>a_1L\). The factors in \(\mathcal S\) at p,q are bounded.

For each of the \(j-3\) other primes there are two assignments to sides. To sum them at fixed p, we need suppression when d is small. If \(d<.1\), on the side with smaller maximum the non-pivot primes are all \(\le e^{2dL}\) and have log sum \(\ge .2L\). Insert the majorant
\[
  e^{-.1/d}\prod_{\substack{s|AB\ \mathrm{prime}\\s\le e^{2dL}}}
                         \exp((\log s)/(2dL)).
\]
If \(d\ge.1\), the same majorant multiplied by e is enough. The per-prime reciprocal sum, including \(\mathcal S\) and this tilt, is at most \(\log(1/t)+C_1\), with an absolute constant: the excess from \(\mathcal S\) is summable, and \(e^u-1\le(e-1)u\) on \([0,1]\), so the further excess is \(O(1)\) by Mertens. After expansion over ordered distinct lists and division by \((j-3)!\), the total normalized charge is
\[
 \ll \sum_{a_1,a_2}\frac{e^{-.1/d}}{a_1a_2^2}
       \frac{2^{j-3}}{(j-3)!}
       \sum_{p\le X}\frac{\log p}{pL}\left(\log\frac{L}{\log p}+C_1\right)^{j-3}.
\]
The dyadic sum converges absolutely. For the prime sum use \(\sum_{p\le X^u}(\log p)/(pL)\ll u\), integrate the decreasing weight, and bound by \(O(e^{C_1}(j-3)!)\). This finishes (1).

**Audit boundary.** The large K and thresholds from the preprint are not made numerical. Run `py -3 -B true-centre97.py` for directed safety checks, exact formal subset tests (630/1008/630, both odd signs and even zero), and an independent enumeration of the minimum-pair identity at \(X=2^{18}\) (1401 and 1371 unique unordered rows on the two directed samples). These are diagnostics, not a finite specialization of Hughes. Even if (2) is accepted, (1) is a result on growing composite orders, not the target at \(j=1\); it does not control the signed square in R97r or remove the hypothesis in any twin-prime criterion.
