# R97-L8 · The debit and the surviving signed tail have the same quadratic growth

**Result.** For the specific sloping correction of [L7](sloping.md), on the genuine integer input, fix either \(h=+2\) or \(h=-2\) individually. Use L7's \([\,],H=\mathfrak S_2 X/\log^2 X,B_X,D_k,T_k^\circ\). We prove
\[
 \boxed{\quad
 \limsup_{X\to\infty}|D_k-2e^{-\gamma} k^2|\ll k^{3/2},
 \qquad
 \limsup_{X\to\infty}|T_k^\circ-2e^{-\gamma} k^2|\ll k^{3/2}.
 \quad}                                                             \tag{1}
\]
Here \(\gamma\) is Euler's constant, k is a sufficiently large **fixed integer** in the X limit, and for the second assertion choose any admissible \(\delta=\delta_X\to0\) as in L7. The constants on the right are absolute. Equivalently, both double lower and double upper limits after division by \(k^2\), first in X and then in k, equal \(2e^{-\gamma}=1.122918967\ldots\). No uniform-in-X statement for arbitrary increasing k, no one-sided saving on the difference at unit scale, and no positive twin lower bound are claimed.

The first assertion is an independent estimate, **not** a replacement of actual prime counts by an ordinary factor distribution. The only analytic inputs for it are classical BV, Mertens and an elementary two-root upper bound. In particular [L1](forced.md), the Li preprint, and any asymptotic law of shifted primes on a fixed product layer are unnecessary. The second assertion then follows from (5) of L7 and \(B_X=O(1)\) by the usual two-root upper sieve. All test weights on orders \(>k+1\) vary with k. This rules out discarding that tail in this scheme.

## 1. Two different estimates on a marked prime

Write
\[
 p=P^-(n),\qquad r=\log_X p,\qquad p<q\mid n,\quad q\ {\rm prime},\qquad y=\log_X q.
\]
Count each pair \((n,q)\) once. The target \(D_k\) counts \(\Omega(n)\le k+1\) and
\[
                    \tfrac12-kr<y\le\tfrac12                       \tag{2}
\]
in limiting exponent coordinates. Strictly both endpoints in (2) use \(\frac12\log_X n\) in place of \(1/2\). We justify ignoring these \(O(1/\log X)\) shifts below, first away from \(r=0\). For \(r<1/(4k)\) the marked q is at least \(X^{1/4}\).

**Upper estimate by keeping q free.** On compact strips \(r\ge\epsilon>0,\ r\le1/(4k)\) in (2), allow any specified orders \(j=\Omega(n/(pq))\ge1\). Only finitely many are possible at fixed \(\epsilon\); \(j=0\) cannot occur since \(r+y<1\). Discard repeated primes at \(o(1)\) by the count of multiples of a square above \(X^{2\epsilon}\); the number of possible q is bounded. For \(n=pqm\) and fixed p,m, the length \(Q=X/(pm)\) is at least \(X^{1/4}/2\) on nonempty rows. Sieve q and \(pmq+h\) as two primes on \((Q,2Q]\). At every odd prime not dividing pm there are two distinct roots, at 2 and the odd primes of pm one. Thus the count is
\[
             \ll \frac{X}{pm\log^2 X}\prod_{\ell\mid pm,\ \ell>2\ {\rm prime}}
                        (1+1/(\ell-2))\ \ll\ \frac X{pm\log^2 X}
\]
by the same two-root estimate as [LD12 (3)](../../round89/long-divisors/riesz.md) through \(Q^{1/1024}\). The last implied constant is absolute after X is sufficiently large depending on \(\epsilon\), since pm has at most \(2/\epsilon\) prime factors all \(\ge X^\epsilon\). Do not fix the residue of q or its order amongst the other factors in this upper estimate.

On any such piecewise linear region \(\mathcal R\), the limiting upper price is therefore at most an **absolute constant** times
\[
 \int_{\mathcal R}\frac{dr}{r}\,dy\
     \sum_{j\ {\rm allowed}} \nu_{j,r}(1-r-y),\qquad
 \nu_{j,r}(s)=\frac{1}{s(j-1)!}
  \int_{\substack{t_i\ge r\ (i<j)\\\sum_{i<j}t_i\le s-r}}
                          \prod_{i<j}\frac{dt_i}{t_i}.                  \tag{3}
\]
Indeed the reciprocal-prime measure on the j unordered factors of m has the \(1/j!\) normalization, and \(y=1-r-\sum t_i+O(1/\log X)\). On the simplex \(\sum t_i=s\), use \(1=\sum t_i/s\) and symmetry before integrating out one variable. For \(j=1\) the integral is \(1_{s\ge r}\). Mertens on compact intervals justifies this fixed-dimensional limit, and the bound also pays vanishing boundary strips, including those in (2). Constants in (3) do not grow with j. Here \(s\ge1/3\) for large k. With \(w=\log(1/r)\), the bound simplifies to
\[
 \sum_{j\ {\rm allowed}}\nu_{j,r}(s)
       \le \frac{3}{r}\Pr\{1+\operatorname{Poisson}(w)
                                    \text{ is an allowed order}\}.  \tag{4}
\]
Only an upper bound is asserted; it follows by removing the simplex constraint and requiring each \(t_i\in[r,1]\).

For the target with its order restriction, passage to the open endpoint \(r=0\) in this argument is legitimate: at fixed k the limsup of the part \(r<\epsilon\) tends to zero as \(\epsilon\downarrow0\). Indeed \(q>\sqrt n/p^k\); take the two-large-prime argument of [L7 §2](sloping.md) with \(v_p<\epsilon<1/(10k(k+1))\). The two selected primes come from q and \(n/q\), leaving p among the other primes, with all others at least p. This gives \(O_k(\sum_{v_p<\epsilon}(v_p/p)(1+\log(1/v_p))^{k-2})=O_k(\epsilon(1+\log(1/\epsilon))^{k-2})\) in limsup, including repeats. No density bound at a moving \(\epsilon\) is needed.

## 2. Inner wedge: keep the marked pair inside the BV level

First drop the order cutoff entirely on
\[
 \mathcal C:\qquad e^{-k}\le r\le k^{-2},\qquad
             1/2-kr<y<1/2-\sqrt k\,r .
\]
Let \(C_k(X)\) be this normalized count, retaining that p is least. For fixed sufficiently large k,
\[
 \limsup_X\left| C_k(X)
   -e^{-\gamma}\int_{e^{-k}}^{k^{-2}}\frac{dr}{r^2}
               \int_{1/2-kr}^{1/2-\sqrt k\,r}\frac{dy}{y}\right|
 \ll R_K\int_{e^{-k}}^{k^{-2}}\frac{dr}{r^2}
               \int_{1/2-kr}^{1/2-\sqrt k\,r}\frac{dy}{y},
 \qquad K=\lfloor\sqrt k/10\rfloor,                                  \tag{5}
\]
where \(R_K\) is the factorial error of [L6 §1](diagonal.md), with an absolute constant.

For fixed p,q sum over \(pq\mid n\) in the true shifted-prime sample. Apply the grouped upper and lower polynomials \(U,U-E\) of L6 through the **odd primes strictly below p**, taking K in place of its k and p in place of Y. The same product estimate gives a relative model bracket \(1+O(R_K)\); the exact no-hit probability equals
\[
 \prod_{3\le\ell<p,\ \ell\ {\rm prime}}(1-1/(\ell-1))
              =(1+o(1))\mathfrak S_2 e^{-\gamma}/\log p
\]
uniformly at fixed k. Every expanded modulus has the form \(pqe,\ e\le p^{4K+4}\) with only smaller prime factors, hence
\[
               pqe\le X^{1/2-(\sqrt k-4K-5)r}.
\]
This is below the BV level by a **fixed positive margin for each sufficiently large k**, however small that margin. The two largest factors recover p and q, the remaining squarefree e is unique, and the polynomial coefficients cost \(O(1+\log\log X)\). Thus [Vaughan's BV bound](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3) for the fixed unit residue h, with prime-power removal and the two endpoints as in L6 §2, gives total \(o(H)\) error. After dividing by H the main factor is \(e^{-\gamma}/(r\phi(pq))\) up to the bracket and a vanishing term. Mertens yields (5); there is **no** \((1-r-y)^{-1}\) in this prime-progression calculation.

In the inner integral \(1/y=2+O(1/k)\) uniformly. Its length is \((k-\sqrt k)r\); \(\int dr/r=k-2\log k\). Thus (5) gives \(C_k(X)=2e^{-\gamma}k^2+O(k^{3/2})\) in the same limsup-error sense. The factorial relative error \(R_K=o(k^{-1/2})\) suffices.

## 3. Why the order cut and all complementary sectors cost at most \(O(k^{3/2})\)

* On \(\mathcal C\) the unwanted orders have \(j\ge k\). Outside it, on \(0<r<e^{-k}\), only \(j\le k-1\) count. Both costs together, by (3)–(4) and the width \(kr\), are bounded in limsup by an absolute constant times
\[
 k\left\{\int_0^k\Pr(\operatorname{Poisson}(w)\ge k-1)\,dw+
          \int_k^\infty\Pr(\operatorname{Poisson}(w)\le k-2)\,dw\right\}
   = k\,\mathbb E|G_{k-1}-k|\le k^{3/2},
\]
where \(G_{k-1}\) is the waiting time for \(k-1\) events in a unit rate Poisson process. Equivalently integrate the probabilities by parts against \(w^{k-2}e^{-w}/(k-2)!\). The last inequality uses variance \(k-1\) and mean \(k-1\). This is an integral bound, **not** a stochastic model for the marked primes.
* On \(e^{-k}\le r\le k^{-2}\) the missing strip at \(1/2\) has width \(\sqrt k\,r\), costing \(O(k^{3/2})\) by (4) even before the order cutoff. On \(k^{-2}<r\le1/(4k)\), the full width kr similarly costs \(O(k\log k)\).
* On \(r>1/(4k)\) one must not apply the large-q argument all the way down. Use instead \(Y=X^{1/(4k)}\). A row has no prime divisor through Y, and its number of possible q is bounded by 4 plus the number of its prime divisors in \((Y,X^{1/4}]\). The unmarked rough price is \(O(k)\), and the latter incidence price is \(O(k\log k)\): apply the L6 upper polynomial through Y, now with \(\lfloor k/10\rfloor\) in place of K, and keep at most one exterior prime in that interval per expanded incidence. The exponent is at most \(1/4+(4\lfloor k/10\rfloor+4)/(4k)<1/2\) for large k; recovery of that prime is unique. The model probability is \(O(1/\log Y)\), and the extra reciprocal sum is \(O(\log k)\). BV again pays all errors. This estimate allows any multiplicities.

These are disjoint comparisons to (5) up to negligible boundaries and prove (1). The obstruction is quantitative: forcing **every** fixed low order nonpositive by the largest-two mask does not permit a uniform small upper estimate on the surviving signed tail. One would need to compare it against the low debit accurately enough to recover a strict gap below 4 on the difference, not just to match their common leading price.

[sloping_price97.py](sloping_price97.py) checks the wedge density integral bounds, the Poisson cost identity and a finite true sample with least-prime labels. It is not how the asymptotic statement is inferred.
