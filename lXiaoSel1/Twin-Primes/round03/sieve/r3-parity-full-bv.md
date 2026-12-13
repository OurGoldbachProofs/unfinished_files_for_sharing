# R3: a Boolean parity model passes *full* BV and defeats the relaxed kernel

**Status: information-separation lemma, not a counterexample for primes.** The idea \(1+\lambda(m)\) is the classical parity construction, independently also adopted by the literature seat. The point here is preservation of *all reduced output classes*, including the non-coprime input classes after the shift, plus an explicit evaluation of the [R3 kernel](r3-kernel.md). This is stronger than matching the single class \(m=0\bmod d\), and different from [red's perturbation](../red/marginal-countermodel.md) of the actual prime predicate. The comparison is asymptotic; no exact matching to the genuine primes in each short block is claimed.

## 1. Claim and construction

Use the notation \(I=(X,2X],L=\log X,S,t,H,E_k,Q,Y,{\cal R},{\cal Z},T,D_Q,P_Q,K,V_Q\) of [R3](r3-kernel.md), with \(a=.175,\ w=L^{10},\ \sigma=1/3200\). Let \(Z=\exp(\sqrt L),\ Z_*=\exp(L^{3/4})\), \(\lambda(m)=(-1)^{\Omega(m)}\), and for \(n=m+2\) put
\[
 \Lambda_Z(n)=\prod_{\ell\le Z,\ \ell\ {\rm prime}}(1-1/\ell)^{-1}
                     1_{P^-(n)>Z},\qquad
 B_i(n)=\Lambda_Z(n)(1+i\lambda(m)1_{P^-(m)>Z_*}),\quad i=0,1.
\]
The red seat suggested the extra rough cutoff to localize the parity perturbation: it leaves every fixed-power rough shell unchanged relative to the uncut parity construction. Independently over n sample a Boolean label \(P_i(n)\) with probability \(B_i(n)/\log n\), and put \(Y_i(n)=(\log n)P_i(n)\). For each n one may use the same uniform random variable for both labels. These probabilities are admissible for large \(X\) by Mertens. There exist realizations for which, for either i and every fixed \(A>0\),
\[
 \sum_{d\le X^{.495}}\max_{(b,d)=1}\sup_{J\subset I}
 \left|\sum_{\substack{m\in J\\ m+2\equiv b\ (d)}}Y_i(m+2)
                       -\frac{|J|}{\varphi(d)}\right|
       \ll_A X/L^A. \tag{B}
\]
Here \(J\) is an interval of real length \(|J|\). The same proof gives any fixed exponent strictly below \(1/2\). In particular this includes all the mixed terms of R3 with the deterministic weight \(T(q)\) and \(h d\le X^{.495}\).

Nevertheless, for \(i=1\) there are **no** labeled outputs on \(m\) prime, the hit rate on \(E_2\cup E_3\) is \(>1.43t\), and the off-diagonal inequality (K) fails on interior blocks by a fixed amount on the required scale. The scalar lower and tail bounds of [R2b](../../round02/sieve/r2-175.md) still hold. For \(i=0\) the relaxed kernel satisfies (K). Both have the diagonal and the absolute upper orders of R3. Thus (B), the two mixed estimates, and those upper orders cannot themselves imply (K), even with the genuine input factors and a nonnegative Boolean output predicate avoiding all primes up to \(Z\).

## 2. The Liouville BV input, including maxima over intervals

We use, for \(U\) large,
\[
 E(U,k)=\max_{(c,k)=1}\sup_{J\subset(U,2U]}
 \left|\sum_{v\in J,\ v\equiv c\ (k)}\lambda(v)\right|,\qquad
 \sum_{k\le U^{.498}}\tau(k)E(U,k)\ll_A U/(\log U)^A. \tag{L}
\]
The classical Bombieri–Vinogradov theorem for Liouville is stated at [Shao, arXiv:1607.01814v2, p. 1](https://arxiv.org/pdf/1607.01814v2#page=1), not the qualitative higher-uniformity corollary on p. 2. To spell out the passage: in a dyadic modulus group \(R/2<k\le R\), apply the stated exceptional-set theorem at each fixed endpoint \(y\in[U,2U]\), \(R\le 2U^{.498}\), with any prescribed log saving. Bad moduli cost \(O(U/R)\) each by the trivial count, good ones \(O_A(U/(R\log^A U))\) each apart from the principal term. The latter is negligible after summation since \(\sum_{v\le y}\lambda(v)\ll_A y/(\log y)^A\), by the classical Mertens bound for \(\mu\) and \(\lambda(v)=\sum_{r^2\mid v}\mu(v/r^2)\) (split at \(r=y^{1/4}\)), and \(\sum_{k\le U}1/\varphi(k)\ll(\log U)^2\). If using a principal term restricted to \((v,k)=1\), expand \(1_{(v,k)=1}=\sum_{e\mid(v,k)}\mu(e)\): here \(e\le k\le U^{.498}\) and the extra harmonic divisor sum costs at most a log. Include \(k=1\) directly.

A grid of \(O((\log U)^C)\) endpoints suffices since moving an endpoint to the grid costs at most \(O(U/(k(\log U)^C)+1)\); take \(C\) and then the fixed-endpoint savings sufficiently large. Finally Cauchy–Schwarz and \(E(U,k)\ll U/k\) absorb the divisor weight using \(\sum_{k\le U}\tau(k)^2/k\ll(\log U)^4\), from \(\tau(k)^2\le\tau_4(k)\). This proves (L).

## 3. Full residue classes, including \(\gcd(b-2,d)>1\)

First establish (B) with the deterministic means \(B_i\). Impose oddness of \(n\) first. A reduced class \(b\bmod d\) then gives a unique odd reduced class \(\tilde b\bmod\delta\), \(\delta=[2,d]\). The map \(d\mapsto\delta\) has multiplicity at most two. Only **odd** primes \(\ell\le Z\) not dividing \(\delta\) still have to be excluded from \(n\).

For the signed part only, first set \(g=(\tilde b-2,\delta)\). If any prime dividing \(g\) is at most \(Z_*\), the signed part vanishes. Otherwise also exclude odd primes \(\ell\le Z_*\) not dividing \(\delta\) from \(m\); those dividing \(\delta\) are already excluded. Thus at a prime there are at most two forbidden residues, and they are distinct because it is odd.

Truncate the joint inclusion-exclusion at \(2J_0\), \(J_0=\lceil(\log L)^2\rceil\). Even on a signed sequence bounded by 1, the absolute error is bounded pointwise by the sum of divisibility indicators with exactly \(2J_0+1\) distinct such forbidden events, by Bonferroni. Write \(e\mid n,\ e'\mid m\); nonempty intersections have \((e,e')=1,\ (ee',\delta)=1\) and \(ee'\le D_*:=Z_*^{2J_0+1}=X^{o(1)}\). In the unsigned case \(e'=1\). Summing errors over the progressions, before the \(O(\sqrt L)\) normalization, costs at most
\[
 \ll \sum_{d\le X^{.495}}\left(
 \frac X\delta\frac{(2\sum_{\ell\le Z_*,\ \ell\ {\rm prime}}1/\ell)^{2J_0+1}}
 {(2J_0+1)!}+X^{o(1)}\right)\ll_A X/L^A .
\]
There are at most \(D_*^2\) possible pairs in the rounding error. The factorial estimate uses \(\sum_{\ell\le Z_*,\ \ell\ {\rm prime}}1/\ell=O(\log L)\) and the longer cutoff \(J_0=\lceil(\log L)^2\rceil\); taking merely \(\lceil\log L\rceil\) here would not give arbitrary log savings.

For the unsigned term \(B_0\), each progression has expected mass
\[
 \frac{|J|}{\delta}\prod_{\substack{\ell\le Z\\\ell\mid\delta}}(1-1/\ell)^{-1}
 =\frac{|J|}{\varphi(d)}\big(1+O(L/Z)\big),
\]
up to the summable errors just estimated: count each CRT class modulo \(\delta e\) with \(O(1)\) rounding and restore the product. The factor from 2 is accounted for by \(\delta\); \(\varphi(\delta)=\varphi(d)\). Primes of \(d\) above \(Z\) contribute only the indicated error.

For the signed term put \(m=g e' v\). It is essential not to assume \(g=1\). The two conditions become
\[
 v\equiv((\tilde b-2)/g)(e')^{-1}\bmod \delta/g,\qquad
 v\equiv-2(ge')^{-1}\bmod e .
\]
Both classes are reduced, even when \(g\) and \(\delta/g\) share prime factors. The product modulus is \(k=(\delta/g)e\), and \(\lambda(m)=\lambda(ge')\lambda(v)\) without a coprimality condition. For \(U=X/(ge')\ge X^{.505-o(1)}\) we have \(k\le 2X^{.495+o(1)}/g\le U^{.498}\). After maximizing over \(b\), majorize by summation over all possible divisors \(g\). At each fixed \(g,e',k\), a factorization \(k=(\delta/g)e\) gives at most two original \(d\)'s for that \(e\). Hence the total is bounded by
\[
 O(\sqrt L)\sum_{g\le2X^{.495}}\sum_{e'\le D_*}2\sum_{k\le U^{.498}}\tau(k)E(U,k)
     \ll_A X/L^A
\]
by (L) with surplus log powers and \(\sum_g1/g,\sum_{e'\le D_*}1/e'\ll L\). This proves (B) for the means. For any other fixed \(1/2-\varepsilon\) replace .498 by a strictly intermediate exponent.

The same unsigned two-residue inclusion-exclusion at \(d=1\), now applied to the absolute perturbation, yields
\[
 \sum_{m\in I}|B_1(m+2)-B_0(m+2)|\ll
 X\frac{\prod_{3\le\ell\le Z}(1-2/\ell)\prod_{Z<\ell\le Z_*}(1-1/\ell)}
 {\prod_{\ell\le Z}(1-1/\ell)}
 \ll X/L^{3/4}.
\]
All products here run over primes. With the coupled uniforms this is also an upper bound for the expected total absolute difference between the sampled weighted labels. This observation does not assert any stronger uniform correlation bound.

## 4. Booleanization and the first moments

For any fixed set of N distinct outputs, the absolute random error about its mean is \(O(L^2\sqrt N)\) with failure probability \(\le 2\exp(-cL^2)\). Indeed the centered summands are independent over n and bounded in absolute value by \(2L\); for \(|t|\le1/(2L)\) each moment generating function is \(\le\exp(4t^2L^2)\) by \(e^u\le1+u+u^2\) on \([-1,1]\). For \(N\ge L^2\) use \(t=1/(4\sqrt N)\) and a sufficiently large constant in the threshold; smaller N are trivial. This also applies to the coupled absolute differences. Union bound over the polynomial number of intervals of integers, congruence classes, rows, and shells gives a common realization simultaneously. The extra error in (B) is \(O(L^2\sum_{d\le X^{.495}}\sqrt{X/d})=o_A(X/L^A)\), and on each row it is \(O(L^2\sqrt Y)=o_A(Y/L^A)\).

In particular the [R3 sections 4 and 5](r3-kernel.md) apply verbatim with \(Y_i\) instead of von Mangoldt to the model cross terms. They need the maximal estimate (B) at \(hd\le X^{.495}\), deterministic variation of \(T\), and no contributions at even q (here exact). The models \(M_q\) and their square sums are unchanged. The diagonal bound uses just \(0\le Y_i\le2L\). No character sum weighted by the unknown prime predicate of q was used.

For clarity about the absolute orders, put
\[
 M_{q,Z}=\sum_{h\in{\cal H}(q)}\Lambda_Z(qh+2).
\]
The [R3 section 3](r3-kernel.md) argument gives \(M_{q,Z}=C_Z(q)T(q)+O_A(Y/L^A)\) uniformly, with w replaced by Z in the local product and \(J_0=\lceil(\log L)^2\rceil\) in Bonferroni. Indeed \(Z^{2J_0+1}=X^{o(1)}\ll Y^{.49}\), \(Z\ll X^{.175}\), and the sum of the excluded prime-class densities \(1/(\ell-1)\) is \(O(\log L)\). The same proof applies with h replaced by any final prime variable of height \(\gg X^{.175}\), at arbitrary subinterval endpoints. It uses genuine prime BV for the **input** primes only, as in [Wu (2.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3).

For all q we have \(A^i_q:=\sum_{h\in{\cal H}(q)}Y_i(qh+2)\le 2M_{q,Z}+O_A(Y/L^A)\). By the R3 section 4 divisor expansion with Z in place of w, \(\sum_{\cal Z} C_Z(q)^2 T(q)^2\ll D_Q+(Y/L)^2(\log Z)^2\). In the rough rows \(C_Z(q)=S_Z=S+O(1/Z)\), so (4) of R3 bounds \(\sum_{\cal R} T(q)^2\ll_\sigma QY^2/L^3\). Thus both labels obey \(K_i({\cal Z})\ll QY^2/L^2,\ K_i({\cal R})\ll_\sigma QY^2/L^3\). This verifies the orders without falsely using a prime-only upper sieve on counterfeit outputs.

## 5. Opposite kernel verdicts; shell-level consequence

On the rough rows all prime factors of \(qh\) exceed \(Z_*\) for large X. Since h is prime, \(\lambda(qh)=-\lambda(q)\), even for repeated factors. Consequently, uniformly for every fixed A,
\[
 A^i_q=(1-i\lambda(q))S T(q)+O_A(Y/L^A), \qquad
 M_q=S_w T(q)+O_A(Y/L^A).
\]
Write \(U_Q=QY^2/L^3\). As \(S_w-S=O(L^{-10})\), it follows that
\[
 V_Q^0=o(U_Q),\qquad
 V_Q^1=S^2\sum_{q\in{\cal R}}T(q)^2+o(U_Q).
\]
Thus the centered square sees an entire extra main term despite the identical mixed-term asymptotics. By [R3 (5)](r3-kernel.md), valid here by section 4 above, the error in \(V_Q^i-(K_i({\cal R})-S^2P_Q)\) is at most \((10^{-6}+o(1))U_Q\). This gives (K) for \(i=0\). For \(i=1\), take the dyadic block \(Q\le X^{.76}<2Q\). Its prime q alone number at least \(Q/(2L)\), and for each, no clipping occurs and \(T(q)\ge Y/(3L)\) by PNT. Thus \(V_Q^1\ge (1/18+o(1))U_Q\), contradicting the required kernel bound for these labels.

Finally for each fixed \(1\le k\le5\),
\[
 \#\{m\in E_k:P_1(m+2)=1\}
       =\big((1+(-1)^k)c_k+o(1)\big)H,\qquad
 c_k=\lim_{X\to\infty}|E_k|/(X/L).
\]
Indeed write the prime factors in sorted order, fix all but the largest and apply the final-prime estimate of section 4. The fixed product a' is odd with no prime factor below Z, and \(X/a'\gg X^{.175}\) whenever the sorted row is nonempty. The absolute error \(O_A((X/a')/L^A)\) sums harmlessly since \(\sum 1/a'=O_k(1)\) by the bounded prime harmonic sum on \((X^{.175},2X]\). The coefficient for \(\Lambda_Z\) is exactly \(S_Z\). Use the common concentration event and \(\log(m+2)=L+O(1)\). The odd shells in fact have zero labels exactly.

By [R2b](../../round02/sieve/r2-175.md), \(c_2=\log(33/7)>1.55,\ c_2+c_3\le2.155056,\ c_4\le.053213413\). Therefore the synthetic total on \(R_a\) exceeds \(3.10H\), the tail is \(<.107H\), and the two/three-factor hit rate exceeds \(1.43t\), even though the prime-input shell is empty of labels. These are **scalar** lower/tail checks, not a claim to satisfy the entire BFI distribution theorem beyond exponent \(1/2\).

**Limit of the separation.** Any argument requiring actual output primality, the von Mangoldt convolution identities, further distribution hypotheses, or new signed multi-input information is outside this nonimplication. The construction does not show (K) is false for primes; it shows why the stated paid inputs leave an undetected parity mode of precisely the offending size.
