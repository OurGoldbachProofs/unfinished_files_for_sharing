# R97v · Stopping at a revealed small factor, before taking a signed square-root sum

Use the natural dyad, **one fixed** \(h=2\) or \(-2\), and the notation of [R97s](hyperbola.md), [R97t](beyond.md), [R97u](nested-transfer.md). Inputs are those of R97u, in particular [LD57](../long-divisors/nested.md) only in its allowed direction. All assertions below are analytic deductions, not formal verifications of those inputs.

## 1. Actual integer statements

Write \(P=1_{\mathbb P},\ L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\). Let
\[
 [f]_P=H^{-1}\sum_{X<n\le2X,\ n\ {\rm odd}}P(n+h)f(n),\quad
 A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d),\qquad S(n)=\prod_{p\le X^c}p^{v_p(n)} .
\]
Here \(v_p(n)\) denotes the integer valuation. List the prime factors as \(p_1(n)\le p_2(n)\le\cdots\) **with multiplicities**. Write \(T_j(n)=(p_1(n),\ldots,p_j(n))\) only when this list exists. Fix \(0<r_*<1/2\). Uniformly for \(0\le r\le r_*\) and sufficiently small \(c>0\), with \(0^0=1\),
\[
 \boxed{\displaystyle
 \limsup_X\sum_s r^{\Omega(s)}
        \left|[1_{S(n)=s}A(n)]_P\right|\ll_{r_*} c^{\,2-6r}.}         \tag{1}
\]
The sum is over **all** possible identities, not model averages. In particular 3 or any other individual odd prime can occur, and a record here includes its exact powers. A weight on \(\Omega(s)\) may be replaced by one on \(\omega(s)\), counting distinct primes, throughout (1). The power is useful for \(r<1/3\). There is also a different test allowing any subsequent factors, including other small ones: for \(r_*<1/3\) and every fixed \(0<d<c\),
\[
 \boxed{\displaystyle
 \limsup_X \sum_{j\ge1} r^{j-1}
    \sum_{\mathbf p:\ X^d<p_j\le X^c}
       \left|[1_{T_j(n)=\mathbf p}A(n)]_P\right|
       \ll_{r_*} c^{\,2-6r}.}                                       \tag{2}
\]
The constant is independent of d. For a single band \(d=c/2\) we can allow \(r_*<1/2\). The cut at \(X^d\) is on the **last** specified factor; there is no such cut on earlier ones. This does not allow a limit \(d=d(X)\downarrow0\) in (2). The signed sum is taken before each absolute value, and the two estimates are alternatives, not two credits against one error.

For instance, let \(R=\log(1/c)\) and \(1\le J\le R/2\). On dropping the weights in (1) for all \(\Omega(s)\le J\) (or \(\omega(s)\le J\)), or in (2) for all \(j\le J+1\), the resulting limsup is
\[
                 \ll c^2 (6e R/J)^J \ \le\ c^{(3-\log12)/2}
                       \quad\hbox{up to an absolute constant}.         \tag{3}
\]
Indeed use \(r=J/(6R)\) and take \(r_*=1/4\). For any fixed J this costs \(O_J(c^2 R^J)\). One may choose signs depending on the actual list and the sample at X. The remaining factors are not being conditioned to have fixed order.

The identity in the empty record is the same as in R97t (7): \(B_X+J_c(X)+o_{X;c}(1)\), with \(B_X\) the genuine prime-pair count divided by H, and \(J_c\) the signed sum on rough odd composites of order at least three. In particular (1) does not give the sign of \(J_c\). Moving the sign outside the sum over orders within an identity, or replacing A by its absolute value, would change the problem.

## 2. A stopped record with a divisor already visible

First keep only \(P^-(n)>X^\sigma\), where throughout §§2–3 we take
\[
                     \sigma=c^4,\qquad K_0=\lfloor1/(24c)\rfloor .
\]
For large X at fixed c we may discard every non-squarefree such n, even with any fixed divisor-power cost, by summing \(O(X/p^2)\) over \(p>X^\sigma\). Use only squarefree records and divisors for now. Let \(C_K(n)\), \(1\le K\le K_0\), be the complete list of primes up to \(X^c\) stopped as soon as K primes have been observed. Identify this list with its product s. Its endpoint Z is \(X^c\) if \(\omega(s)<K\), and \(P^+(s)\) if \(\omega(s)=K\). Thus \(C_K(n)=s\) means that the entire prime support through Z is s. Set
\[
                    \beta_K=(1-r)r^{K-1}.
\]
Equivalently draw a geometric stopping time, independently of the integer, and retain the outcomes through \(K_0\). The missing tail is handled below.

A row in the transfer is an **entire** odd squarefree divisor \(d'\le\sqrt X\) with \(P^-(d')>X^\sigma\). For any proposed record s in this row factor
\[
          d'=ut,\quad P^+(u)\le Z<P^-(t).
\]
Unless \(u\mid s\), both actual and model values are zero. Otherwise write
\[
 \begin{split}
 M_{K,s,d'}&=\frac{\widehat\pi_Z(s)}{\phi(t)},\\
 \widehat\pi_Z(s)&=\prod_{p\mid s}\frac1{p-1}\!
                  \prod_{\substack{2<p\le Z\\p\nmid s}}
                           (1-1/(p-1)),\\
 N_{K,s,d'}&=\frac L X\sum_{X<n\le2X,\ n\ {\rm odd}}
     P(n+h)1_{\mu^2(n)=1,\ P^-(n)>X^\sigma,\ C_K(n)=s,\ d'\mid n}.
 \end{split}
\]
Only \(P^-(s)>X^\sigma\) is admitted. By independence **in the product model only**, for every such \(d'\)
\[
 \sum_s M_{K,s,d'}=V(X^\sigma)/\phi(d'),\qquad
 V(Z)=\prod_{2<p\le Z}(1-1/(p-1)).
\]
To see this, sample the primes through \(X^c\) with probabilities \(1/(p-1)\), require all primes of \(d'\) in this range, forbid those through \(X^\sigma\), and stop reading at K. Include the independent cost of all prescribed larger primes. Beyond the stopping point **even primes not yet read but required by \(d'\)** have to be included in the factor \(1/\phi(t)\). The actual sum over s is likewise the corresponding undivided event.

We claim the joint absolute estimate
\[
 \limsup_X\frac L{\mathfrak S}\sum_{K\le K_0}\beta_K
           \sum_{s,d'} |N_{K,s,d'}-M_{K,s,d'}|
          \ll c^2(c/\sigma)^{2r}.                                   \tag{4}
\]
Indeed, recover both signs by paying twice the positive parts and once the absolute discrepancy of the undivided event at each \(d'\). The latter, summed with the normalization on the left, is \(O(\sigma^2)\) by R97u (1) at the **smaller** scale \(\sigma\) and \(\lambda=0,R_{\rm there}=1\). This works because the whole anchor is \(d'\), not t, so the complement argument doesn't assign a variable price to unobserved records.

**Positive parts.** For an admissible cell the actual count is bounded above by \(a_{s,t}\) of R97s at cutoff Z, since here \(s\) is squarefree and on the restricted sample all the readings are exact. In this comparison we restore any repetitions above Z to the upper count. The corresponding model \(\pi_Z(s)/\phi(t)\) for exact powers is no larger than \(M_{K,s,d'}\), since \(\pi_Z(s)=\widehat\pi_Z(s)\prod_{p\mid s}(1-1/p)\). For fixed \(s,t\) the number of possible \(d'\) is at most \(2^{\omega(s)}\). Restoring a divisor choice costs this factor once, **only on the positive side**.

Here is the moving-endpoint estimate used for these cells. Work in bands \(D/2<\log_XZ\le D\), \(D=c,c/2,\ldots,\ D\ge\sigma\), and put \(b=\log_Xs\). In each band, after normalization by \(L/\mathfrak S\), the positive parts cost at most
\[
     \ll D^2\sum_s \frac{2^{\omega(s)}(1+b/D)^4}{\phi(s)}
                        +o_{X;c}(1) .                               \tag{5}
\]
The s sum uses exactly the eligible records of that band, once per s at fixed K. For clarity, the positive-part proof of R97u §§2,5 yields (5) **before** forgetting the s restriction:
* Write \(y=\log_Xt\le1/2\), \(v=\max(\{0\}\cup\{\log_Xp:p\mid t,\ p\le X^{.002}\})\), \(d_*=.5-y+v/2-b/2\), \(l=\lfloor(d_*)_+/D\rfloor\). At each s the t harmonic mass on this band l is \(\ll D(1+l+b/D)^2\), by R97t (3) for the empty record at scale \(D/2\) (the t in use are a subset).
* For \(b\le a\), with a the small absolute constant in R97u, the widths \((\lfloor b/D\rfloor+1)D+(4m+6)D\), the cap \(N=\lfloor a/(16D)\rfloor\), the base \(m_0=1\) at \(l<32\) and \(m_0=\min(N,\lfloor l/16\rfloor)\) otherwise are valid. Use the actual Z in all prime blocks. At \(l\ge32\) use the first difference in the table of R97u §2 for a lower estimate or the second for an upper estimate; the base has the three strict Maynard bounds there, since \(y\le.5\) and \(d_*\ge lD\). The largest block modulus exponent is only decreased by replacing \(X^D\) by Z. Combined modulus \(stj\) has at most a divisor-power multiplicity: choose s as a divisor, read Z from s and K, and recover t as the part above Z. The selection of positive discrepancies and the \(2^{\omega(s)}\) factor are allowed. The model error per \(1/\phi(t)\), in the aggregate sense of R97u (3), is
\[
  \ll \pi_Z(s)\big\{ D^2(1+b/D)^2 B_l^* + O_A(D^A)\big\},
\]
where \(B_l^*\) has all polynomial moments: take an absolute bound for \(l<32\) and a polynomial times the factorial tail from \(\lfloor l/16\rfloor\) for larger l. The capped term has arbitrary power saving as \(D\downarrow0\); the little-oh in X is used at fixed c after summation. All classes are finite in number then.
* For \(b>a\) one need only use \(1\ll_a D^2(1+b/D)^2\) and R97s (2) when \(l<32\), with \(st\le X^{1/2+1/24}\). Otherwise the Maynard base and its factorial localization alone suffice as in R97u §5. Multiply by \(L/\mathfrak S\), use \(\pi_Z(s)\le\widehat\pi_Z(s)\ll 1/(DL\phi(s))\) (the extra Euler factors at \(p\mid s\) are bounded at fixed c as X grows), and sum over l. This gives (5), with constants independent of c and K in the displayed limsup budget.

Now put \((1+b/D)^4\ll e^{b/D}\). The \(\beta_K\)-sum over K for a nonterminal, i.e. incomplete-length record with \(j=\omega(s)<K\), is bounded by \(r^j\); this case occurs only for \(D=c\). The Euler product with these weights is
\[
    \prod_{X^\sigma<p\le X^D}
          \left(1+\frac{2r p^{1/(DL)}}{p-1}\right)
          \ll (D/\sigma)^{2r},
\]
by Mertens and the bounded integral of \((e^x-1)/x\) on \([0,1]\). For a record stopped **at** its \(K\)-th mark, designate the last prime, which is in \((X^{D/2},X^D]\). The sum of \(2 p^{1/(DL)}/(p-1)\) over that band is bounded, and the remaining \(K-1\) primes carry \(r^{K-1}\), exactly what is needed for the same product. This works also at \(r=0\). Thus (5) summed over K and the bands proves (4).

## 3. Using the signs

Still on the rough-through-\(\sigma\) sample, sum (4) with coefficients \(\mu(d')\). Changing \(d'\le\sqrt X\) to \(d'<\sqrt n\) costs \(o_{X;c}(1)\) on the normalized scale: on the real side use R97s (2) for the empty record at \(\sigma\) and the vanishing harmonic width of the rough strip \([\sqrt X,\sqrt{2X}]\); at fixed \(\sigma\) one prime may be left free in the Mertens sum. No number of records multiplies this bound, since at each K the cells are disjoint. Restoring the repeated-factor samples here is negligible for the same reason as at the start of §2.

For \(x=\log_X Z\) the model for a single cell before normalization is
\[
 \widehat\pi_Z(s)
  \sum_{u\mid s}\mu(u)
    \left\{
       J_{-1}\!\left(\frac{1/2-\log_Xu}{x}\right)+o_{X;c}(1)
    \right\}.                                                       \tag{6}
\]
Indeed \(d'=ut\); leave \(P^-(t)>Z\) free through \(\sqrt X/u\) in the model. The finite product integrals of R97t §4 apply uniformly for \(x\in[\sigma,c]\): at fixed c the orders are bounded, repeated labels cost \(o(1)\), and the simplex cutoffs admit upper and lower finite grids since their boundaries have zero measure. For each K the errors sum to \(o_{X;c}(1)\) after normalization, using \(\sum_s\widehat\pi_Z(s)=V(X^\sigma)\) with Z read from that stopped list. The argument in (6) is at least \( (1/2-1/24)/x\). Dickman's function \(J_{-1}\) is \(O_N(x^N)\) for arbitrary fixed N there by R97t (6). Summing with the same product bound as for (5) makes (6) negligible: \(L\widehat\pi_Z(s)\ll 1/(D\phi(s))\), and one can take \(N=5\).

Consequently
\[
 \limsup_X\sum_{K\le K_0}\beta_K\sum_s
  \left|[1_{P^-(n)>X^\sigma,\ C_K(n)=s}A(n)]_P\right|
           \ll c^{2-6r}.                                            \tag{7}
\]
The two types of outcomes give separate bounds:
* For a complete record with \(j<K_0\) marks its coefficient from \(K>j\) is \(r^j-r^{K_0}\). All the missing terms, including the records with \(\omega(s)\ge K_0\), cost \(O(r_*^{K_0}\sigma^{-2})=O_N(c^N)\) for every fixed N. Indeed \([1_{P^-(n)>X^\sigma}\tau(n)]_P\ll\sigma^{-2}\) in limsup by R97u §4, and \(|A|\le\tau\). This proves the part of (1) under the restriction at \(\sigma\).
* In a stopped length-K record, retain the last mark in \((X^{c/2},X^c]\). The coefficient \((1-r)r^{K-1}\) pays the term \(j=K\) in (2) on this band. The geometric sum for larger j costs \(O_{r_*}(r_*^{K_0}\sigma^{-2})\). Repetitions were already allowed back at negligible cost for this restricted sample.

## 4. An unconditional small-end estimate for the lost records

For \(C=c\) or \(c/2\), write \(S_C\) for the small part through \(X^C\). We prove
\[
 \limsup_X [1_{P^-(n)\le X^\sigma} r^{\omega(S_C(n))}|A(n)|]_P
   \ll_{r_*} C^{-1}(\sigma/C)^{1-2r}.                              \tag{8}
\]
Here even the absolute value **inside** the sample is allowed. This estimate is also valid at fixed \(0<\sigma<C\) with C sufficiently small, and uses neither Maynard nor the nested transfer.

Let \(p=P^-(n)\). Pair the squarefree divisors in the definition of A according to whether they contain p. The only surviving terms have
\[
        n=pab,\quad p\nmid a,\quad P^-(ab)\ge p,\qquad
        \sqrt n/p\le a<\sqrt n.
\]
This is valid even when p divides b. For the **upper bound** we may include all a in \([\sqrt X/p,\sqrt{2X}]\), with \(X/(pa)<b\le2X/(pa)\). Set \(x=\log_Xp\). Start with two independent random exclusion sets on the legs a,b: in each forbid every odd prime below p, and forbid each odd prime of \([p,X^C]\) independently with probability \(1-r\). The corresponding survival weights are \(r^{\omega(S_C(a))}\) and \(r^{\omega(S_C(b))}\) on the rough legs. When \((a,b)=1\), their product is an upper bound for the desired weight. For the general case we describe the shared-prime correction explicitly.

Let \(\mathcal D\) be the set of primes forbidden on a, and \(G(\mathcal D)=\prod_{\ell\in\mathcal D}(1-1/\ell)\). For a fixed surviving a, on b **do not** impose random exclusions at primes of \([p,X^C]\) dividing a. This cannot decrease the desired survival probability: precisely the union of distinct primes in a and b is counted rather than their sum, and the distinguished p in n, if not otherwise present, is harmless for this upper estimate. Thus the use of two legs is conditional on a, with this deletion. Put \(x_0=\log p=xL\). A one-leg upper sieve, averaged over the choices on a, gives
\[
      \mathbb E G(\mathcal D)\ll \frac1{x_0}
                          (x/C)^{1-r}=:G_0
\]
where the colon denotes the scale on the right, by Mertens including its bounded errors at small p. On b the same upper estimate holds with an extra \(a/\phi(a)\) accounting for the deleted primes. For fixed a the additional requirement that \(pab+h\) be prime gives the upper bound
\[
      \ll \frac{X}{pa L}\frac{pa}{\phi(pa)}
                        \frac{a}{\phi(a)}\,G_0
\]
for the b count, after averaging its random restrictions. To verify this, for fixed forbidden primes use the product of the two block uppers in R97s (2) with \(m=1\), one at \(X^C\) on b (restricted to the forbidden primes), the other at \(X^{.01}\) on the output. At an odd prime surviving both tests the local factor is at most the product of the two survival factors since the two forbidden residues are distinct when present; if \(\ell\mid pa\), the output contributes no forbidden residue. The same binomial expansion as in R97s (2) costs an absolute multiple of full survival. CRT errors \(O(X^{.1+10C})\) are negligible since \(X/(pa)\gg X^{.5-C}\). This verification allows p fixed as small as 3.

For each fixed \(\mathcal D\), the remaining a sum with weight \((a/\phi(a))^2/a\) on survivors is \(\ll x_0 G(\mathcal D)\). Indeed
\[
 (a/\phi(a))^2=\sum_{e\mid a} w(e),\quad
  w(e)=\mu^2(e)\prod_{\ell\mid e}\big((1-1/\ell)^{-2}-1\big).
\]
For \(e\le X^{.05}\) discard the condition on e and require survival on \(a/e\), applying the single block upper on dyads of this variable. Their number is \(O(x_0)\) and the smallest full dyad has length \(\gg X^{.45-C}\). The sum of \(w(e)/e\) is bounded. For \(e>X^{.05}\), ignore the sieve completely and use \(\sum w(e)/\sqrt e<\infty\) to bound the remainder by \(O(LX^{-.025})\). Thus the claimed bound follows; \(p/\phi(p)\) is harmless throughout. Averaging over \(\mathcal D\) now gives a total after H normalization
\[
 \ll \sum_{2<p\le X^\sigma}\frac Lp(\log p)G_0^2
 \ll \frac1C\sum_{2<p\le X^\sigma}\frac1p(x/C)^{1-2r}
 \ll_{r_*}\frac1C(\sigma/C)^{1-2r}.
\]
For the last inequality split \(\log p\) into halving bands and use the uniformly bounded reciprocal mass on each. This proves (8).

For (1), use \(C=c\) in (8) and \(r^{\Omega(s)}\le r^{\omega(s)}\). For (2) on \(X^{c/2}<p_j\le X^c\), every n satisfies
\[
 \sum_{j:\ X^{c/2}<p_j(n)\le X^c} r^{j-1}
        \le \frac{r^{\Omega(S_{c/2}(n))}}{1-r}
        \le \frac{r^{\omega(S_{c/2}(n))}}{1-r}.
\]
Thus \(C=c/2\) works on the lost sample even when there are equal adjacent factors. In both cases \(\sigma=c^4\) gives the same \(O_{r_*}(c^{2-6r})\) budget as (7).

This proves (2) on a single band. For arbitrary d and \(r_*<1/3\), sum the finite progression of bounds at \(c,c/2,\ldots\) down to d, restricting the last one if necessary. The sum is geometric with a uniformly bounded constant. The order of limits matters: the number of bands can depend on c and d but **not X** in this passage.

A separate [finite audit](records97.py) checks the stopped partition, omitted-tail prices, the pairing and shared-prime correction, and small cases on each of the two actual shifts. It does not test any distribution theorem or certify a limiting sign.
