# The exact three-box support and a smooth Möbius endpoint

**Paper candidate for independent checking.** Fixed shifts and a single dyad. The analytic inputs are [LD4 §1](../../round86/long-divisors/factor-block.md) (comparison expansions and the uniform multiplicity truncation), [Pascadi v2, Definition 1.1 and Theorem 1.3(i)](https://arxiv.org/html/2505.00653v2#S1) and classical PNT including the Möbius remainder as in [LD1 §2](../../round86/long-divisors/ledger.md). This is an exact support criterion **for that factorization method** and an evaluation of a new family of genuine terms. It does not give a sign on the remaining tail. No Lean.

## 1. Necessary and sufficient support test, with a distribution application

Fix \(0<q<5/8,\ X\to\infty,\ L=\log X\), \(h=\pm2\), and \(I=(X,2X]\). List the prime factors of d, including multiplicities, in descending order \(p_1\ge\cdots\ge p_j\). Set
\[
 T(d)=\max_{1\le i\le j} p_i^3\prod_{s<i}p_s,\qquad T(1)=1.
\]
Then \(T(d)\le X^q\) iff **for all** real \(Q_1,Q_2,Q_3\ge1,\ Q_1Q_2Q_3=X^q\), one can write \(d=d_1d_2d_3,\ 1\le d_i\le Q_i\). For sufficiency place the primes successively into a bin with the largest residual logarithmic capacity. For necessity, if the test fails at i and \(p_i^3>X^q\), take equal capacities. Otherwise take \(Q_2=Q_3=p_i e^{-\epsilon}\) for sufficiently small \(\epsilon>0\); the first i primes all have to enter the first bin, but their product exceeds \(Q_1\).

Consequently no linear combination of triply well-factorable sequences of level at most \(X^q\) can be nonzero at a failing d. For smaller levels enlarge one bound to see monotonicity, or apply the test directly. A singleton at every passing d is possible, by taking singleton factors for each triple; this is **not** a uniform bound on the cost of summing singletons.

A useful stronger fact with a fixed margin to \(5/8\) is the following **aggregate**. For \(w_c(n,d)=c\log n-\log d\), fixed c, let
\[
 A_c(d)=\sum_{n\in I}P(n+h)w_c(n,d)\left(1_{d\mid n}-\frac1{\phi(d)}\right),
\]
where \(P\) indicates genuine primality. Uniformly for any one interval J of d, and any fixed A,
\[
 \sum_{\substack{d\in J,\ d\ {\rm odd}\\ T(d)\le X^q}}\mu(d) A_c(d)
          \ll_{A,c,q} X L^{-A}.                                      \tag{1}
\]
Only the sum is signed; there is no individual or absolute estimate. The interval may instead include the extra exclusion of the [LD1 §3](../../round86/long-divisors/ledger.md) family \(\mathcal M\), or the extra prime exclusions of \(\mathcal J\).

**Proof.** Work only with squarefree d. Fix \(q<q'<5/8\), and \(0<\rho<\min(.001,(q'-q)/10)\). Take each prime \(>X^\rho\) as a single slot, sorted. In the remaining descending list start a block and close it on first reaching \(X^\rho\); restart and allow one final nonempty short block if needed. There are at most \(\lfloor q/\rho\rfloor+1\) slots including that last block, since every other slot is at least \(X^\rho\); indeed \(T(d)\ge d\). Separate off d=1 if present.

All restrictions on these boundedly many slots have the form of LD4 §1. A closed block b is squarefree and satisfies \(P^+(b)\le X^\rho,\ b\ge X^\rho,\ b/P^-(b)<X^\rho\); the last short block has \(1<b<X^\rho\). Between every two successive slots require that the smaller prime of the earlier slot, meaning its minimum, strictly exceed the maximum of the next slot. These tests give **one tuple per d**, not a variable number of ordered representations. For each block b require the product of preceding slots times \(T(b)\) to be at most \(X^q\). This exactly tests the entire original sequence, including every prime inside a block. Both prime extrema and \(T(b)\) are integer-valued single-slot functions of polynomial height, so the comparisons are allowed; the signed coefficient is the product of the slot Möbius functions. The same applies to total endpoints and to the exclusion tests: d has a divisor in \([X^{.037},X^{.074}]\) iff some prime lies in \((X^{.037},X^{.074}]\) or the product of its primes \(\le X^{.037}\) reaches \(X^{.037}\). In the latter case stop the product at first crossing. The product of the small primes factors slot by slot. The d interval in the definition of \(\mathcal M\) is imposed separately.

For a singleton slot the preceding total exponent plus three times its exponent is \(\le q\). For a grouped small slot this cost is at most \(q+4\rho\), since its exponent is at most \(2\rho\) and the total is at most q. Cut all slot exponents into sufficiently small fixed-width boxes that their upper corners still pass every test at level \(q'\). LD4 §1 applies to each of the finitely many patterns, with the common shift h, and gives (1). In particular one may use (1) on the centered unpaid region **after** the old exclusions. It is not a new price on those previously excluded regions. The necessity at level q is purely about support; the aggregated estimate uses the margin to \(q'\). ∎

## 2. What the raw tail costs after a smoothness constraint

Set \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak SX/L^2\). Fix \(\beta,\eta>0\). The smooth tail need not be shorter than the marker cutoff. Put
\[
 g_\eta(v)=\frac{1_{v>\eta}}{v},\qquad
 r_\eta(v)=\sum_{j\ge1}\frac{g_\eta^{*j}(v)}{j!},                    \tag{2}
\]
with the functions zero on the nonpositive reals and convolution for Lebesgue measure. The sum at a fixed v is finite. In particular \(r_\eta(\eta)=0\) and \(r_\eta(v)=1/v\) for \(\eta<v\le2\eta\). For \(F\in C^1[0,\beta]\) one has
\[
 \frac{L}{\mathfrak S}
 \sum_{\substack{t\le X^\beta,\ 2\nmid t\\P^+(t)\le X^\eta}}
        \frac{\mu(t)}{\phi(t)} F(\log_X t)
 \longrightarrow F(\beta)r_\eta(\beta)-F'(0)
                 -\int_0^\beta F'(v)r_\eta(v)\,dv .                    \tag{3}
\]
Include \(t=1\). Unlike a free Möbius slot, **the endpoint matters** even for a height cutoff at a fixed power.

**Proof.** Write \(M(y)=\sum_{j\le y,\ 2\nmid j}\mu(j)/\phi(j)\) and \(M_\eta(y)\) for the restriction \(P^+(j)\le X^\eta\). We use \(|M(y)|\ll_A(1+\log y)^{-A}\) and
\[
 \int_0^\infty M(e^z)\,dz=\mathfrak S,
\]
the latter by partial summation of \(-\mu(j)\log j/\phi(j)\), restricted to odd j, as in LD1 (3). Invert the Euler factors above \(X^\eta\) as formal Dirichlet convolutions:
\[
 M_\eta(y)=M(y)+
  \sum_{\substack{p_1\le\cdots\le p_j,\ j\ge1\\p_1>X^\eta,\ \prod p_i\le y}}
   \frac{M(y/\prod p_i)}{\prod_i(p_i-1)} .                             \tag{4}
\]
Multiplicities in this **inverse** are allowed. With \(y=X^u,\ 0\le u\le\beta\), repetitions cost \(O_{\eta,\beta}(X^{-\eta})\) in absolute value by the reciprocal-square tail, since \(j\le\beta/\eta\) and each remaining harmonic prime sum is bounded. Replace by ordered prime sums divided by \(j!\), still allowing repetitions inside the ordered sums at the same negligible cost.

For each summation variable the measure \(\sum_{X^\eta<p\le X^\beta}\delta_{\log_Xp}/(p-1)\) differs on every subinterval by \(O_{\eta,\beta,A}(L^{-A})\) from \(dv/v\) on \((\eta,\beta]\), by PNT and partial summation (empty when \(\beta\le\eta\)). For fixed other variables the truncated function \(M(X^{u-\sum v_i})1_{\sum v_i\le u}\) has variation \(O(1+\sum_{j\le X^\beta}1/\phi(j))=O_\beta(L)\). Thus one may make the replacements successively to arbitrary log accuracy, uniformly in u; the other variables have bounded total masses. By (2),
\[
 M_\eta(X^u)=M(X^u)+\int_0^u M(e^{(u-v)L})r_\eta(v)\,dv+O_A(L^{-A}).
\]
The second term multiplied by L tends pointwise to \(\mathfrak S r_\eta(u)\), including at \(u=\eta\) by the left endpoint convention. It is uniformly bounded, since \(r_\eta\) is bounded on this fixed segment and \(M(e^z)\) integrable. Meanwhile \(L M(X^\beta)=o(1)\), and \(L M(X^u)\,du\) converges against continuous functions to \(\mathfrak S\delta_0\) on \([0,\beta]\), by the same change of variables. Partial summation proves (3). The argument is uniform on bounded finite-dimensional families of F by linearity. ∎

For \(F(v)=c-s-v\), denote the right side of (3) by \(\Psi_\eta(\beta;s,c)\). In particular
\[
 \Psi_\eta(\beta;s,c)=
 \begin{cases}
 1,&0<\beta\le\eta,\\
 \log(\beta/\eta)+(c-s)/\beta,&\eta<\beta\le2\eta .
 \end{cases}                                                         \tag{5}
\]
The jump as a function of the **fixed** exponent at \(\beta=\eta\) is consistent with a boundary layer of thickness \(1/L\); (3) is not asserted uniformly in moving \(\beta\).

## 3. A raw example outside the former strip

Use exactly the genuine prime prefixes of [LD3 §1](../../round86/long-divisors/prefix.md), except that \(p_k>X^{.005}\) and \(.524<s=\sum_i\log_Xp_i\le.603\). Keep the previous \(S_{j-1}+3v_j\le.622\), \(k\le16\), and denote these new prefix regions by \(\mathcal V_k\). Extend the original \(t\le X^{.004}\) to all odd t with \(P^+(t)<X^{.005},\ t\le X^{.010}\). In this paragraph discard the old interval \(t\le X^{.004}\) and retain only the **additional** terms. Equality at \(X^{.005}\) can be dropped at negligible cost: if it is a prime, only d divisible by that prime are affected, of total crude harmonic weight \(O(L X^{-.005})\). The extension and old LD3 are disjoint even if this equality could occur.

The signed sum over the new family is
\[
 \frac1{HL}\sum_{a=p_1\cdots p_k,\ t\ \mathrm{additional}}
   \mu(at)\sum_{atm\in I}\log m\,P(atm+h)
 =(-1)^k\int_{\mathcal V_k}\{\log2+100(1-s)-1\}\prod_i\frac{dv_i}{v_i}+o(1).
                                                                         \tag{6}
\]
Indeed \(d=at\) has \(T(d)\le X^{.623}\), since \(s+.010+2(.005)\le.623\) throughout the appended part. Use (1) with the extra comparisons on the large prime slots and the total t, which are valid for \(\rho<.001\); those primes above \(X^{.005}\) are singleton slots. In the resulting model use \(\phi(at)=\phi(a)\phi(t)\), and (3) with \(c=1,\ s\) as above, replacing \(c\) by \(\log_X n=1+O(1/L)\) for the varying endpoint. Uniformity here uses just the two fixed functions \(1,v\). Subtract the old free-tail price 1. Mertens for the bounded prime ranges, fixed boundaries of measure zero and \(\sum_{n\in I}P(n+h)\sim X/L\) now give (6), with exactly the LD1 normalization.

The integrand ranges between \(39.39\) and \(47.30\), while the sign alternates with k. The contribution describes **how much of a signed debit is moved**, not a gain. Subtracting even and odd parts with different orientations or windows would be invalid. This is a second, raw use of the same blocks, **not** a credit to add to (1). A remaining problem is to estimate the signed error on genuinely non-factorable prefixes rather than quote absolute mass or the large price (6). It is independent of the Fourier threshold ledger.
