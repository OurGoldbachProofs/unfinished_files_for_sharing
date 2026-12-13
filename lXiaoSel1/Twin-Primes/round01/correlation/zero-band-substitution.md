# Fixed shift, R1: what BV divisor data and marked-band tests cannot see

Paper draft, not independently reviewed. The sole object of the construction below is the **information content of specified estimates**. No claim about a counterfeit prime predicate being a genuine prime predicate, or about a real twin lower bound, is made.

## 1. Exact arithmetic consumer

Use the lead's notation from ../lead/B1-contract.md: integer \(X\), \(I=(X,2X]\), \(L=\log X\), \(H=\mathfrak S_2 X/L^2\), \(R_u=\{m\in I:P^-(m)>X^u\}\), \(D_1=R_a\), \(C_1=R_a\setminus\mathbb P\), \(D_0=R_b\setminus R_c\), \(0<b<c\le a<1/2\). Let \(C=|C_1|,D=|D_0|,A(m)=1_{\mathbb P}(m+2)\), and \(N(S)=\sum_S A\). For a real \(k\ge0\) fixed or bounded, put
\[
 v_k(q)=1_{q>X^a}-k1_{X^b<q\le X^c},\qquad 
 J_k=N(C_1)-kN(D_0).
\]
Then
\[
 J_k=\sum_{q\le\sqrt{2X}\ {\rm prime}}v_k(q)
 \sum_{\substack{X<qh\le2X,\ h\ge q\\P^-(h)\ge q}} A(qh).
\]
Indeed the smallest prime factor of a composite is unique, including for a repeated prime. The inner equality allows \(h=q\). No prime m appears. The case \(k=C/D\) gives \(J_k=C\Delta\); \(k=1/4\) in the conservative \(a=c=1/8,b=1/32\) pack requires \(J_k\le.86H\) for an order-H margin. A different k must be used on both sides of the subtraction. For weights insert the weight of qh **inside** each sum and replace C,D by weighted masses; the error estimates below assume uniformly bounded weights.

Let \(\ell(y)=\Lambda(y)\). By the upper sieve on \(R_b\), \(N(R_b)=O_b(H)\). Therefore
\[
 \sum_q v_k(q)\sum_h(\ell(qh+2)-\mathfrak S_2)
 = L J_k-\mathfrak S_2(C-kD)+O_{b,k}(H+\sqrt X L^2). \tag{1}
\]
The logarithm of a prime in \((X+2,2X+2]\) differs from L by \(O(1)\); higher prime powers contribute \(O(\sqrt X L^2)\) by counting their possible bases and exponents. Changing an endpoint in I by O(1) is harmless asymptotically only, and in exact identities all endpoints stay as stated. For fixed \(a>0\), \(\Omega(m)\le\lfloor\log(2X)/(aL)\rfloor\) on \(R_a\) and eventually at most \(\lfloor1/a\rfloor\); the endpoint \(a=1/k\) does NOT rule out k factors. The part with a repeated prime is \(O(X^{1-a})\) since \(\sum_{j>X^a}2X/j^2\ll X^{1-a}\). Thus an independent one-sided estimate on the left of (1), of size \(<.86\mathfrak S_2 X/L-\mathfrak S_2(C-kD)\) with a fixed positive \(X/L\) margin for that pack, is enough. Neither this centering nor the exact conservation \(N(P)=N(R_a)-kN(D_0)-J_k\) estimates it.

## 2. Why the marked estimate vanishes on the actual support

Hughes, [arXiv:2612.15815v1, §§1–2 and 10](https://arxiv.org/html/2612.15815v1), Theorems 3, 12 and 36, Lemma 14 and (2.2), is a preprint; this is an applicability check, not verification of its proof. Here n=m+2 is the tested prime, so that the relevant outside argument in the paper is n−2, not n+2. Every band prime is at most \(\exp(L^\vartheta)\) for a fixed \(\vartheta<1/2\). For m in \(R_b\), there are zero marked bands: \(X^b>\exp(L^\vartheta)\) eventually. Thus every positive-number-of-bands summand from (2.2) vanishes there, even after varying all permitted coefficients. Inserting a growing marker d by replacing n−2 by dn−2d violates fixed-coefficient requirements and makes a band prime divide the coefficients. Fourier extraction using \(f(m)=1_{P^-(m)>X^b}z^{\Omega(m)}\) on \(|z|=1\) only transfers the coarse uniform error \(O(XL^{-1/2+\eta})\) of Theorem 3, not \(o(X/L)\). Corollary 10's presieve is subpower, not \(X^a\). The sign estimate in [Lü–Wang–Wu, arXiv:2610.20242v2, Thm 1](https://arxiv.org/html/2610.20242v2) is for \(\mu(p+2)\) on all primes, not the rough-weighted \(\mu(p-2)\), and qualitative cancellation relative to \(\pi(X)\) does not see the \(X/L^2\) scale at issue. Even when \(1/4<a<1/3\), with \(B_j\) the hits of multiplicity j and \(S=\sum_{R_a}A\lambda\), one has \(B_1=(N(R_a)-S)/2-B_3\); setting \(B_1=0,B_2=B_3>0\) shows \(S=0\) alone is no logical substitute for controlling \(B_3\).

## 3. A substitution lemma for the specified black-box data

There is a single Boolean function \(A^\circ\) on positive integers, with \(A^\circ(m)=0\) for every sufficiently large prime m, with the following properties. These conclusions hold for every sufficiently large dyadic-scale test interval \((X,2X]\), **not just powers of two**. For every fixed \(\theta<1/2\), all fixed \(B>0\), and every subinterval \(J\subseteq(X,2X]\):
1. The sums of \(A^\circ-A\) over \(m\in J,d\mid m\) are identically zero for \(2\le d\le X^\theta\). For d=1 the sum is \(O_B(X/L^B)\). The same holds with a factor \(\log(m+2)\). Thus the entire ordinary BV divisor-data pack in this **one** residue class survives. The d=1 error is identically zero for unweighted complete construction blocks.
2. In the changes from A to \(A^\circ\), every changed m has \(P^-(m)>X^\theta\); every new hit has \(P^-(m+2)>\exp(L^\beta)\) for each fixed \(\beta<1\), eventually. Consequently \(N(D_0)\) is unaltered and \(N(R_a)\) changes only by \(O_B(X/L^B)\). All fixed \((1,-2)\) marked sums in Hughes (2.2) are exactly unchanged on replacing \(\Lambda(n)\) by \(\Lambda(n)+(\log n)(A^\circ(n-2)-A(n-2))\): every changed n has n−2 indivisible by all band primes. The harmless endpoint translation between n and m is implicit here.
3. The change in any sum over \(n\in(X,2X]\) of this log-weighted prime detector against **any** uniformly 1-bounded function is \(O(X/L)\). This fits inside Theorem 3's uniform error and changes ordinary unweighted sign sums by only \(O(X/L^2)\). This is a stability statement, not an independent proof of an input theorem.
4. In contrast, \(J_k^\circ-J_k=N(P)+O_B(X/L^B)\). The replacement changes exactly the difficult component on the scale of the true twin count. For every fixed \(\delta>0\), even every individual least-factor sum at \(q\le X^{1/2-\delta}\) in §1 is preserved; all changes to those composite sums occur in a moving near-square-root tail. There is **no** claim that a genuine Type II estimate for the altered high q, the full arithmetic of von Mangoldt, or strong shifted tests for unrelated affine forms survive this change.

### Proof

First fix \(0<u<v<1/2\), \(0<\beta'<1\), and an integer \(R\ge1\). Work inside \((Y,2Y]\) with \(Y=2^j\), \(L_Y=\log Y\). Divide that interval into \(\lceil L_Y^R\rceil\) consecutive equal real-length blocks of length \(M\asymp Y/L_Y^R\), using left-open right-closed endpoints. In each block \(J'=(s,s+M]\) there are
\[
 \gg_{u,v,\beta',R} \frac{M}{L_Y^{1+\beta'}}
 \quad\text{numbers }m=qr,\ q,r\text{ primes},\quad
 Y^u<q\le Y^v,\quad P^-(qr+2)>w:=\exp(L_Y^{\beta'}). \tag{2}
\]
Indeed for each q, r is a prime in \((s/q,(s+M)/q]\), automatically \(r>q\). For each odd squarefree d with prime factors at most w, \(d\mid qr+2\) imposes the single reduced residue \(-2q^{-1}\bmod d\); the prime 2 is harmless since q,r are odd. On the prime r sequence apply the dimension-one lower linear sieve with \(z=\lfloor w\rfloor+1,\ D=z^3\), \(g(\ell)=1/(\ell-1)\) for odd primes, \(g(2)=0\). The local product is \(\asymp 1/\log w\) by Mertens, and \(f(3)>0\). The prime count in the r interval is \(\asymp M/(q L_Y)\) by PNT with a log-power error. The remainder sum is \(\ll_{A_0}(Y/q)L_Y^{-A_0}\) by ordinary Bombieri–Vinogradov at the two endpoints, **uniform in the reduced residue**, since \(D=(Y/q)^{o(1)}\). Take \(A_0>R+4\); the remainder is smaller than the lower main term. Summing over q proves (2), since \(\sum_{Y^u<q\le Y^v}1/q\to\log(v/u)>0\), and uniqueness of q prevents double counting.

Both the number of deleted prime hits in a block and the number of already occupied places in (2) are \(O_{u,R}(M/L_Y^2)\). In fact all these m are counted by the number of primes \(n=m+2\) in the translated block with \(P^-(n-2)>Y^{u'}\), for fixed \(0<u'<\min(u,1/10)\). The same ordinary upper sieve with \(z=\lfloor Y^{u'}\rfloor+1,D=z^3\) now on n, residue 2, has main term \(O_{u'}(M/L_Y^2)\) and total remainder \(\ll_{A_0}Y L_Y^{-A_0}\), by the same argument. As \(1+\beta'<2\), there are more than enough empty places in (2). In each block delete all true prime-m hits and insert exactly as many new m from those empty places (for example the first available ones in increasing order). This specifies a Boolean test; all deleted points had prime m, all inserted points have composite m.

For a single global test take successive fixed tuples indexed by integers \(j_0\ge5\),
\(u=1/2-1/j_0,\ v=1/2-1/(2j_0),\ \beta'=1-1/j_0,\ R=j_0\).
Choose increasing dyadic threshold scales large enough that each tuple works at every scale thereafter. On each dyadic interval above the first threshold use the largest index whose threshold has been reached; below the first threshold retain A. This non-effective diagonalization does not assert polynomial-time evaluation. The index tends to infinity. Any test interval at scale X meets at most two dyadic intervals in positive length. Thus all changed m eventually have \(P^-(m)>X^\theta\), and the asserted presieve at \(m+2\) holds eventually for each fixed \(\beta<1\) (allow a fixed exponent margin when comparing Y and X). Complete blocks have zero net change; only at most four incomplete boundary blocks remain. Their total length is \(O_B(X/L^B)\) for each fixed B, by taking \(R>B+2\) eventually. Partial summation with one more log power gives the weighted statement. For the bound on the **total absolute change**, use the original \(O(Y/L_Y^2)\) upper bound for twin hits in each full dyadic interval with a fixed exponent \(u'=1/12\), not a constant depending on the increasing tuple. Twice the number deleted bounds the altered support. This proves 1–3. Since all sufficiently large prime-m hits have been removed while \(R_a\) and \(D_0\) have the stated stability, 4 follows by subtraction. QED.

Source details for the two elementary sieve calls: [Motohashi, *Lectures on Sieve Methods and Prime Number Theory*, Ch. 3 Thm. 9](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90) with the dimension and sign conventions in ../sieve/r1-bv.md. The classical maximal-residue BV theorem is required for (2), not a fixed-residue dispersion upgrade; compare [Hughes §10, proof of Cor. 37](https://arxiv.org/html/2612.15815v1#S10) for the same uniformity used on a variable reduced residue.

## 4. Boundary and next decision

The lemma separates the specified marginal data from an actual prime identity. It changes values at **composite** n and is therefore not a counterexample to twin primes, to the conservation implication, or to all possible uses of the determinant method. In particular a two-linear-form upper sieve at fixed q sees two simultaneous primality constraints \(r,qr+2\) and can bound the near-square-root concentration; a fake satisfying only the data listed above need not pass this additional test. The next test is to bound this tail and then isolate the signed Type II estimate left in fixed positive-width q bands rather than recycle this obstruction.
