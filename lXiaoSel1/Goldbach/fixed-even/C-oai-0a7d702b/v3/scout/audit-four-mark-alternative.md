# Independent check of the four-mark dispersion replacement

Audit 93, first assignment, dioph. All five frozen digests matched. Reviewed [four-mark-alternative.md](four-mark-alternative.md) SHA-256 2e8f6791747d33a2e75f1e54a113524e78bf42d97ebf79d0d2c3edf3a328fb85. This is a local paper review, with small independent integer checks.

**Verdict.** The restricted estimate (2), its application to (12) with coefficient $3.391153$, and the fixed-parameter pair upper bound pass at paper level using the ABL theorem in the authors' original text and the classical inputs listed below. The replacement removes the need for Karalis–Cleveland and Wang–Zhu–Song preprint theorems in this upper bound. Only the prime-interval first array, independent modulus weights and rough second and third modulus slots have been proved here. Treating the whole modulus with an arbitrary weight would be a stronger assertion. No result at coefficient one, no proof of Goldbach and no formal verification follow from this check.

## 1. Identification and boundary of the spectral input

I checked [Assing, Blomer and Li, *Uniform Titchmarsh divisor problems*, Advances in Mathematics 393 (2021), 108076](https://www.sciencedirect.com/science/article/pii/S0001870821005156) against the [DOI record](https://doi.org/10.1016/j.aim.2021.108076) and [Li's list of publications](https://jligit.github.io/research.html). I read the mathematical formula directly in the [authors' public PDF, Theorem 2.3, pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4), SHA-256 a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357. Its local extraction has SHA-256 0e494f9e69db5063943c812bf44ca226780c15526509ca2222921a381734c669. I checked the inverse bar, exponents and dilation in the typeset PDF. **Source limitation.** The journal metadata were accessible, but direct ScienceDirect article and PDF requests returned 403, and the full-text requests to Elsevier and OpenAlex required authenticated access. I did not obtain the journal typesetting for a line-by-line comparison. The precise input ratified below is the statement in the authors' version linked from their publication record. I take this theorem as an input rather than checking its entire spectral proof.

Use $\theta=7/64$ in ABL's convention on p. 3, so $2\theta=7/32$ in the squared bound. Write the spectral scales as $(C_A,D_A,N_A,R_A,S_A)$ to distinguish them from the even target and the other dyadic variables. At auxiliary modulus $q_A=1$ and $c_0=d_0=1$, the sum has phase
\[
      e_{s_A c_A}(a n_A\overline{r_A d_A}),\qquad
                  (r_A d_A,s_A c_A)=1 .
\]
It permits any positive integer $a$. The squared estimate, up to the small powers of the product of all scales and $a$, is
\[
 \begin{split}
 a^{2\theta}\!\sum_{\substack{v\mid a^\infty\\v\le 2N_A}}\!
  v^{2\theta}
   \{C_A S_A(R_A S_A+N_A/v)(C_A+R_A D_A)+a S_A N_A R_A\}
                       \|\widetilde b(v)\|_2^2\\
 +\{C_A^2 D_A S_A\sqrt{R_A(R_A S_A+N_A)}+D_A^2 N_A R_A\}
                       \|b\|_2^2 ,
 \qquad \widetilde b(v)_{n,r,s}=b_{nv,r,s}.
 \end{split}                                                     \tag{A}
\]
There is no $1/S_A$ improvement on the last term. The local text lines 263–318 and 1266–1309 make the correction explicit. The dependence of the implied constant on the shift is accounted for through the displayed powers and the small exponent factor $(a C_A D_A N_A R_A S_A)^{\epsilon+O(\epsilon_0)}$ before squaring. For any desired fixed loss $X^\sigma$ one may choose the two small exponents sufficiently small since all these scales are polynomial. This gives the author's use of $X^{o(1)}$ with fixed strict margins. It makes no effective claim on the first valid $N$.

In the proof of ABL §3 the reduction starting at local lines 439–442, then the spectral assumptions at 542–548 and Lemmas 3.3–3.4 at 1086–1093 and 1221–1232, use $(r_A s_A,a)=1$ and $(s_A,r_Aq_A)=1$. These hold for the application without any extra extension of their theorem. I check this explicitly in §4. The use of the theorem on sums of Kloosterman fractions is distinct from their theorem on distribution of primes in progressions, whose restrictions on a shift need not be transferred here.

## 2. Centering and repeated moduli

Put $X=PM\asymp x$, $a=N=2x$ and $L=\log X$. Thus $a/X$ stays in fixed positive bounds. The first dyad has $P\ge X^\eta$ and $P\le X^{1/3+o(1)}$ and the second has $M=X/P$. Use $\rho=rs$ for the two rough modulus slots and $\alpha_n$ the indicator of a prime interval on $P$. All arrays are bounded in modulus by one. Products $qrs$ need not be squarefree for this estimate. I use the five strict hypotheses in (1) of the reviewed proof.

For each $n\mid a$ on this support, $(n,qrs)=1$. Counting $m$ in the progression and bounding the principal term costs $O((M+QRS)X^{o(1)})$ after summation, even with singleton slots. There are $O_\eta(1)$ such primes. Deleting them saves a power by $QRS\le MX^{-\delta}$ and $P\ge X^\eta$. This deletion ensures $mn\ne a$ even on the enlarged $m$ interval. Also every remaining prime exceeds every supported $q$ eventually by $Q\le PX^{-\delta}$.

For the independent base estimate (3) expand the nonprincipal characters modulo $q$. The principal character gives exactly the displayed coprime numerator of $\Delta(q)$. Conductors $\le L^B$ cost $O(L^{2B})$ characters per modulus. The prime sums at their two endpoints have arbitrary inverse-log savings by Siegel–Walfisz, including the removal of primes of $qa$ since there are only $O_\eta(1)$ in the prime dyad. One can use $B+1$ in the small-modulus range relative to $\log P$. For a larger primitive conductor $d\sim D$, write $q=hd$. Fix $h$, insert $(n,h)=(m,h)=1$ into the two arrays, and use Cauchy and the multiplicative large sieve on primitive characters. There are $O(Q/D)$ values of $h$, and $1/\varphi(q)\ll L/Q$. After dividing by $X$ the cost is at most
\[
 \frac{L}{D\sqrt X}\sqrt{(P+D^2)(M+D^2)}
 \ll L(D^{-1}+P^{-1/2}+M^{-1/2}+D/\sqrt X).
\]
There is no need for the arbitrary second array to have Siegel–Walfisz cancellation. The fixed gap to $X^{1/2}$ and a sufficiently large $B$ give (3) after summing dyads, uniformly in the reduced residue. This also works for the unmarked level below half even when $q>P$.

Let $I_d=1_{d\mid mn-a}$ and $C_d=1_{(mn,d)=1}$. The exact remainder on replacing $I_{q\rho}-C_{q\rho}/\varphi(q\rho)$ by $U_{q,\rho}+\rho^{-1}(I_q-C_q/\varphi(q))$ is
\[
 \frac{C_q}{\rho\varphi(q)}
 \left[1-C_\rho\prod_{\ell\mid\rho,\ \ell\nmid q}
                         (1-1/\ell)^{-1}\right].
\]
All factors of $\rho$ exceed $X^\xi$, so the finite product is $1+O_\xi(X^{-\xi})$ uniformly. Each excluded prime $\ell$ hits $O(P/\ell)$ or $O(M/\ell)$ entries of the corresponding dyad, also if one count is zero. Thus the total residual cost is $O(X^{1-\xi+o(1)})$. The second term with $\Delta(q)$ is paid by (3) since $\sum_{r,s}1/(rs)=O(1)$. Restricting $U_{q,\rho}$ further to $(n,\rho)=1$ costs the same power by counting $M/q+1\ll M/q$ points in the center. This computation retains the correct principal term even when $q$ and $\rho$ share prime powers.

Cauchy over $q,m$ costs $QM$, with the square target $MP^2/Q$. Only the $m$ sum needs a smooth positive enlargement. A common progression forces $n_1\equiv n_2\bmod q$ and $m$ a unit at $q$. Equality of the two primes costs $MP X^{o(1)}$ by counting divisors of the nonzero $mn-a$ for $q$ and any genuine $\rho_i$, and harmonic sums on the centers. This buys $Q/P\le X^{-\delta}$.

For distinct primes and a common prime $\ell\mid(\rho_1,\rho_2)$, two genuine congruences force $q\ell\mid n_1-n_2$ and $q\ell\mid mn_1-a$ even if $\ell\mid q$. Now $q\ell\le P$ and $M\gg P$. The remaining factorizations are divisor bounded, so this part costs
\[
 X^{o(1)} MP^2\sum_{q\sim Q}q^{-2}\sum_{\ell>X^\xi}\ell^{-2}
     \ll (MP^2/Q)X^{-\xi+o(1)} .
\]
With one or two centers it suffices to count $O(P^2/q)$ prime pairs, ignore primality in the count, and bound the weighted $m$ count by $O(M/(q\rho_1\rho_2))$. Here $q\rho_i\ll M$ is essential for a genuine condition. A shared prime costs $O(1/\ell)$ in each pair of modulus slots since $\sum_{\ell\mid rs}1/(rs)\ll1/\ell$ on the dyads. This proves the same saving for all mixed terms.

## 3. The moving phase and the contracted coefficients

Take $f=(n_1-n_2)/q\ne0$, $\rho_i=r_i s_i$, $(\rho_1,\rho_2)=1$, $D=q\rho_1\rho_2$. The class in $m$ is unique modulo $D$, because the two periods have gcd $q$. The inverse in
\[
 l\equiv af\,\overline{n_2\rho_1}\pmod{n_1\rho_2}
\]
exists by distinct primality and the individual unit conditions. Multiplying by $q$ gives $n_2(a+q\rho_1 l)\equiv a n_1\bmod qn_1\rho_2$. Therefore $m_0=(a+q\rho_1l)/n_1$ is integral and solves both original congruences. This proves (5) even with $n_2\mid\rho_1$ or $n_1\mid\rho_2$ and with repeated factors in $D$. The full phase contains $e(ha/(D n_1))$.

In Poisson summation the zero-frequency constants are $1,-1,-1,1$ in units $M\widehat\Psi(0)/D$. All nonzero modes having a center are negligible to every fixed power because $M/(q\rho_i)\gg X^\delta$. For the double incidence the dyadic constants in $D\asymp QR^2S^2$ are absorbed by the truncation
\[
 F=P/Q,\qquad H=X^{\delta/10} QR^2 S^2/M .
\]
Even when $H<1$ the normalized argument at frequency 1 is $\gg X^{\delta/10}$. Otherwise $FH/S\le X^{-9\delta/10}$ by the second inequality in (1). Since $F\ge X^\delta$, the branch with frequencies implies $S$ is large by a power. In particular there is no use of a small spectral label range when the corresponding modulus slot is the singleton 1.

All scaled derivatives of the retained phase cost at most polynomials in $|h|M/D$ because $|a|/(Mn_1)=O(1)$. The transformed smooth weight absorbs these, leaving the prefactor $M/(QR^2S^2)$ after partial summation on dyads. One can do this on the ambient coordinate rectangle before imposing the original coupled equations by putting those equations in the sum being tested. Thus $h$ and $s_1$ keep independent interval restrictions. No differentiation of $q=(n_1-n_2)/f$ is necessary. The desired bound for (7) is $P^2R^2S^2$ with a power saving.

Write $b=n_2r_1,\ c=n_1r_2s_2$, $B=PR,\ C=PRS$. The relation $(b,c)=1$ follows from $(n_1,n_2)=(n_i,\rho_i)=(\rho_1,\rho_2)=1$. The remaining condition on the inner $s=s_1$ is exactly $(s,c)=1$ together with the single-array support including $(s,a)=1$. The weights in the inner sum do not depend on how $b,c$ were factored. Before Cauchy, the count of outer tuples is at most $X^{o(1)}P^2R^2S$ since $f$ divides $n_1-n_2\ne0$. After Cauchy, the multiplicity per $(f,b,c)$ costs at most $\tau(b)\tau_3(c)$. It is then legitimate to free $f,b,c$ in the nonnegative square, retaining the displayed coprimalities and smooth majorants. This gives exactly (8) and the target $P^2R^2S^3$ for $\mathcal W$.

The equality $hs'=h's$ has at most $X^{o(1)}HS$ ordered representations by counting the signed nonzero product first. The resulting $X^{o(1)}FHSBC$ cost divided by the target is $X^{o(1)}FH/S$. Elsewhere collect $z=ss'$ and $w=|f(hs'-h's)|$ separately by sign, conjugating a negative-phase sum including its coefficients before bounding it. We have $1\le w\le W=4FHS\le S^2$ for large $X$. For fixed $z$ and signed $fk$ the choices of $s,s',f,k$ are divisor bounded. Therefore it remains to estimate the multiplicity of the $h,h'$ equation, allowing $s=s'$ and all common factors of $s,s'$.

For $k\ne0$ write $R_0(s,s',k)$ for that multiplicity. To have $v\mid fk$ costs at most $2F(v,k)/v$ choices of nonzero $f$. For each divisor $t\mid v$ impose $t\mid k$ and set $g=(s,s')$, $s=g\sigma,\ s'=g\sigma'$. There are $O(HS(t,g)/(gt))$ possible nonzero multiples $k/g$ and $O(HS/g)$ pairs $h,\sigma'$. The remaining product $h'\sigma$ is determined, and a zero product is discarded. For a given solution there are $O(1+Hg/S)$ choices of a second solution because the two step sizes are $\sigma,\sigma'$. Summing over $g\le2S$ gives
\[
 \sum_{s,s',\,k\ne0,\ t\mid k}R_0(s,s',k)^2
 \ll \frac{X^{o(1)}(HS)^2}t
       \sum_{g\le2S}\frac{(t,g)}{g^2}(1+Hg/S)
 \ll \frac{X^{o(1)}(HS)^2}t.
\]
The last step uses $H\le S$ and $\sum_{g\le2S}(t,g)/g\ll\tau(t)\log(2S)$. With $(v,k)\le\sum_{t\mid(v,k)}t$, this gives
\[
                 \sum_{z,w}|\beta_{z,vw}|^2
              \ll X^{o(1)} F(HS)^2/v.                              \tag{B}
\]
Only $v\le W$ can have nonempty support, so all divisor losses are uniform in this argument.

## 4. Exact substitution in ABL

Choose distinct $p_0,p_1\ll\log X$ outside the prime divisors of $a$. Indeed the product of all primes through a sufficiently large constant times $\log X$ still exceeds $a$ after deleting any one factor, by Chebyshev's bound. They avoid all original $b,c,s$ by the fixed power lower cutoffs. Retain $(b,p_0)=(c,p_1)=1$ on enlargement. Split $z$ into a bounded number of dyads $Z<z\le2Z$, $Z\asymp S^2$. In ABL use
\[
 \begin{array}{c|ccccc}
  &c_A&d_A&n_A&r_A&s_A\\\hline
 \text{variable}&c&b&p_0p_1 w&p_1 z&p_0\\
 \text{scale}&\asymp C&\asymp B&p_0p_1 W&p_1 Z&p_0/2 .
 \end{array}
\]
All scales are at least 1. The singleton $s_A=p_0$ is at the allowed closed endpoint and the $n_A$ support is $(0,N_A]$. Smooth compact partitions in $b,c$ use only fixed proportional dyads contained in the positive half-line. The other coordinates can have smooth plateaus with a fixed lower cutoff below 1 for $n_A$ and an upper cutoff proportional to $N_A$, so scaled derivatives satisfy the bounds of Theorem 2.3, also at the smallest positive label.

The precise unit test is
\[
     (p_1zb,p_0 c)=1
      \ \Longleftrightarrow\
      (p_0,b)=(p_1,c)=(zb,c)=1 .
\]
Here $p_0\nmid z$, and $(zb,c)=1$ combines the remaining inner and outer restrictions. Moreover $(p_0p_1 z,a)=1$ even after enlargement, since $z$ comes from two supported $s$ coordinates and both are kept coprime to $a$. Thus $(r_A s_A,a)=1$ and $(s_A,r_Aq_A)=1$ hold. There is no resulting restriction on $(b,a)$ or $(c,a)$. This matters since either could acquire a common factor during the smooth enlargement.

An inverse of $p_1zb$ modulo $p_0c$, multiplied by $p_1$ and reduced modulo $c$, gives an inverse of $zb$ there. Hence the ABL phase equals $e_c(aw\overline{zb})$. For every $v\mid a^\infty$, $(v,p_0p_1)=1$, so the squared norm of $\widetilde b(v)$ on this exact embedding is the left side of (B) restricted to the dyad. There is no extra multiplicity or divisor of $p_0p_1$ in that norm.

Suppressing powers of $\log X$ from these two auxiliary primes, (A) gives exactly (11). The divisor sum after (B) costs at most
\[
 \sum_{v\mid a^\infty}v^{-25/32}
 =\prod_{\ell\mid a}(1-\ell^{-25/32})^{-1}
 \le (1-2^{-25/32})^{-\omega(a)}=X^{o(1)}.
\]
With $Z\asymp S^2$ and $W=4X^{\delta/10}PR^2S^3/M$, the four geometric terms have upper bounds
\[
 \begin{array}{c|l}
 C(Z+W/v)(C+ZB) & O(P^2R^2S^5)\\
 aWZ & O(X^{\delta/10}P^2R^2S^5)\\
 C^2 B\sqrt{Z(Z+W)} & O(P^3R^3S^4)\\
 B^2 WZ & O(X^{\delta/10}P^3R^4S^5/M)=O(P^3R^3S^4).
 \end{array}
\]
The second uses $a/M\asymp P$ and the fourth $RS/M\ll X^{-\delta}$ since $Q\ge1/2$. The common norm numerator is $F(HS)^2=X^{\delta/5}PQR^4S^6/M^2$. On dividing the squared bound by $(P^2R^2S^3)^2$, the resulting relative cost is
\[
 \ll X^{3\delta/10+o(1)} X^{-2}
       (a^{7/32}PQR^2S^5+P^2 QR^3 S^4)
 \ll X^{-7\delta/10+o(1)}.
\]
Thus $\mathcal W$ itself saves at least $7\delta/20$ before subpower losses on this part, the bound for $\mathcal T$ saves $7\delta/40$, and the first Cauchy leaves $7\delta/80$. The other savings include $\delta/2$ and $\xi/2$ for the first-square diagonal and the common-prime deletion. The centered dispersion has a fixed positive saving, while (3) gives the required arbitrary logarithmic savings for the full statement. None of the constants here requires an average over $N$.

## 5. Application with the actual rectangle and sieve support

I use the geometric, pointwise and arithmetic checks of [audit 90, §§2–6](audit-four-mark-row.md) with the distribution step replaced by §§2–4 above. The source files [four-mark-row.md](four-mark-row.md), SHA-256 3ee6bf893cc338bf6d5e7d0654d0161370681e69cfff41d23c9a1e46e48a5148, and [four-mark-check.py](four-mark-check.py), SHA-256 54055809aba6103f659d0842fe606610ff48e6981ab2dc176d836c0d01c246f7, are unchanged. The cap allocation and switch in that review were proved directly. The needed classical sieve input is Iwaniec's printed p. 313, Lemma 3, (12) and (13), on the odd/even cubic support with fixed positive lower exponents and a strict level. No theorem on other prime arrays or larger classes of modulus weights is used in this substitution.

Let $p=\log_x P$ and order the slots by $i=\log_x Q,\ j=\log_x S,\ k=\log_x R$. Interchanging the last two would change the admissible region. Then the four tests, before strict margins, read
\[
 i\le p,\qquad 2p+j+2k\le1,\qquad
 p+i+5j+2k\le57/32,\qquad 2p+i+4j+3k\le2 .
\]
The total $i+j+k\le153/256$ gives a margin of at least $2/3-153/256-o(1)>.069-o(1)$ for the new condition $QRS\le M X^{-\delta}$. This uses $p\le 1/3+o(1)$.

More explicitly, for a fixed cap $T$ in the compact part between $1/2$ and $153/256$, let $D_0=T-4\delta_g$ and $\delta_g>0$ sufficiently small. The first capacity is $p-\delta_g$. The other capacities are $j$ and $D_0-p+\delta_g-j$ with $2T-1\le j\le(57/32-2T)/3$. At these capacities the last three tests have margins at least $6\delta_g,7\delta_g,10\delta_g$. Here $3T+(57/32-2T)/3\le509/256$. When the last capacity would be negative, replace $j$ by $D_0-p+\delta_g$ and set the last capacity to zero. The second test then has left side $p+D_0+\delta_g<.94$, and the other two bounds persist. In the moving-middle case $T=153/256-3c/8$ the extra width for that middle load is precisely $c$ and the final fixed capacities satisfy the same tests. The endpoint of the two lines in $v(t)$ is $t=25/128$, $v(t)=153/256$. These are suprema on the factorable supports, with strict losses, as in the compact packing in audit 90.

Attach **the entire restoring divisor** $e\le x^{\epsilon_0}$ to the first slot, including when that slot was initially empty. Take $\epsilon_0\ll\delta_g$, $\xi_0\ll\epsilon_0,h$ for the coarse cutoff $w=x^{\xi_0}$ at fixed marking cutoff $h>0$, then take mesh $\omega$ so that
\[
              8R_0\omega+\epsilon_0+O(1/L)<\delta_g/2
\]
where $R_0=\lceil .61/\xi_0\rceil+1$ bounds the number of coarse prime labels. The second test is unchanged by $e$. All others lose at most its exponent. Thus a fixed $\delta>0$ works in (1) and both $r,s$ have all prime factors $\ge w>X^{\xi_0/2}$. An empty slot at 1 uses dyadic scale $1/2$. Every slot is coprime to $N$ by the prime exclusions. The smaller primes below $w$ in $q$ determine $e$ uniquely. The restoring sign is fixed in a signed box, and summing over the factorizations of each coarse group costs at most a fixed factorial in each coefficient. After normalization these are three independent bounded coefficients. Repeated coarse primes resulting from separation cost $O(X^{1-\xi_0+o(1)})$ by counting multiples of $\ell^2$ among the nonzero differences and in the reciprocal main sums. For the unmarked term at $.49$ apply (3) to the whole restored modulus below half. A fixed number of exponent boxes and at most a fixed power of $\log x$ dyadic pieces preserve arbitrary inverse-log errors by increasing the initial exponent.

In the rectangle the right array is $1_E$ and $C_*=|E|\#(J\cap\mathbb P)$ with $N-nm\asymp x$ positive. Its roughness cutoff is only $y=\exp((\log x)^{1/10})$. This suffices for changing the coprime main count to $C_*$. Each prime factor of $nm$ is $\ge y$, and summing $1/\varphi(d)$ over multiples of each such factor costs $\ll L^2/y$ per point in total. Fixed factorials are harmless, as are extra fixed powers of $L$. This roughness condition on the right array is separate from the stronger one on the modulus slots. The sieve density is $g(\ell)=1/(\ell-1)$ for $\ell\nmid N$, zero otherwise. Mertens gives
\[
 V_N(x^t)=(1+o(1))\mathfrak S(N)e^{-\gamma}/(t\log x)
\]
uniformly on compact positive exponents. The omitted primes of $N$ above the cutoff contribute $1+o(1)$ uniformly. The first-excluded-prefix sign in the cubic sieve justifies applying the density after restoring primes below $w$. The fixed-cutoff restoration and box boundary losses are relative to $C_*\mathfrak S(N)/\log x$. The terms $O_h(\xi_0^{-2}e^{-\epsilon_0/\xi_0})+O_{h,\xi_0}(\omega)+o(1)$ are absorbed in the fixed slack by the stated order of parameters. Since a prime complement passes the cutoff, $\log(N-nm)\le \log x+O(1)$ supplies the required upper weight.

The earlier independent arithmetic gave the bounds
\[
 K_3\le\frac{311003488071784562174371}{91316809150000000000000},
 \qquad G_4\ge\frac{11689417657}{800000000000}.
\]
Subtracting leaves
\[
 K_c=\frac{619338375340421851444867}{182633618300000000000000},
 \qquad 3.391153-K_c=\frac{167258478048555133}{182633618300000000000000}>0 .
\]
This proves (12) for **each fixed** $K>K_c$ with $O_A(xL^{-A})$ additive error. Its constants can depend on the fixed slack, comparative rectangle bounds and the fixed lower exponent of the prime variable. The same argument with (3) alone and the classical linear sieve at $D=x^{1/2-\epsilon}$, $z=D^{1/3}$ has limiting coefficient $2/(1/2-\epsilon)$ and infimum 4.

## 6. From postselected rows to distinct pairs

For the notation of [jordan-tail](../round2/jordan-tail.md), fix $0<\eta<\nu\le.1663$, and take $\eta<u=\log_x(x/r)\le\nu$. Split the rows into $O(L^4)$ multiplicative intervals with endpoints $l,h$, $h/l\le1+L^{-3}$. The union of the relevant prime sets is contained in $(x/(2h),x/l]$, which can be cut into at most two dyadic prime intervals by placing the first dyad at its lower endpoint. All resulting prime scales exceed $x^{\eta/2}$ eventually and have exponent $\le .1663+o(1)$. Every enlarged product satisfies $N-pr\asymp x$. On such an interval take $E$ to be precisely the rows with $P^-(r)\ge y$ and $F_r>K'm_r$, for fixed $K'>K>K_c$. Even this postselection gives an independent right array on the whole enlarged rectangle. Positivity and the uniform prime number theorem bound the prime count in the enlarged interval by $(1+o_\eta(1))m_r$ for every selected row. The gap $K'-K$ absorbs this change. Increasing $A$ in (12) proves
\[
                 \sum_{r:\,P^-(r)\ge y}(F_r-K'm_r)_+
                          \ll_{A,\eta,K'} xL^{-A}
\]
on the fixed interval. This is an aggregate positive-part bound. It does not preclude isolated large rows.

For each fixed $s\ge1$, $0\le A_s(r)=(1-e^{-su})\prod_{\ell\mid r}(1-\ell^{-s/\log x})\le1$. For a nonempty row divide by $m_r$ and use
\[
 \sum_{p\ne q\in\mathcal P_r}a_{pr}a_{qr}/m_r
 \le K'F_r+(F_r/m_r)(F_r-K'm_r)_+ .
\]
On the retained rows $F_r/m_r\ll L$ suffices. On omitted rows use the two-root sieve $F_r/m_r\ll_\eta \log L$ and [jordan-tail (9)](../round2/jordan-tail.md). Their mass is $o(x/L)$ even after multiplication by $(\log L)^2$. Thus on any fixed subinterval $I$ one gets $T_s(I)\le K' V_s(I)+o(\Pi)$ and $Q_s(I)\le K'T_s(I)+o(\Pi)$ with $\Pi=x/(2\log x)$. The short part $0<u\le\eta$ costs $O(s^2\eta)\Pi$ by the separate distinct-pair tail there. Adding its diagonal before estimating this tail would require a different bound.

For an interval ending at $c$ the classical first-moment estimate in [jordan-tail (7)](../round2/jordan-tail.md) uses $\vartheta<1/4-c/2$ so $c+2\vartheta<1/2$, permitting classical Bombieri–Vinogradov with maximal endpoint and residue. That estimate gives the second choice $(1-e^{-s\vartheta})^{-1}$ for the first moment. Using the fixed-interval mass limit, taking $x\to\infty$ first, then the upper limits in $\vartheta$, refining the partition and sending $\eta\downarrow0$, $K'\downarrow K_c$, yields
\[
 \limsup_{2\mid N,\ N\to\infty} Q_s/V_s
 \le
 \frac{K_c s}{M_s(\nu)}
 \int_0^\nu
       \min\{K_c,(1-e^{-s(1/4-t/2)})^{-1}\}
       (1-e^{-st})\,\frac{dt}{t},\qquad
 M_s(\nu)=s\int_0^\nu(1-e^{-st})\,\frac{dt}{t}>0.
\]
This estimate is for fixed $s$. No moving lower endpoint uniformity is obtained. A single boundary row at $\nu$ costs $O(x^\nu L^2)=o(\Pi)$, so either endpoint convention is harmless. For the **separate** Selberg-weight statistic in [scale-tail §§4–5](../round2/scale-tail.md), the classical first-moment asymptotic on fixed scale pieces and its summable distinct-pair tail give $\limsup Q_N/V_N\le K_c$ by the same substitution in [audit 90 §6](audit-four-mark-row.md).

In the Jordan normalization the upper excess allowed by this argument is still of order $(K_c-1)s\log s$ after taking those limits. [The criterion in jordan-first-pairs §1](../round2/jordan-first-pairs.md) asks for an excess below $4\cdot10^{-11}/s$, or $8\cdot10^{-11}/s$ with separate full-layer hypotheses. The present verification does not supply these extra hypotheses or the required cancellation.

## 7. Independent small-integer checks

I ran this Python code in memory through the local Windows Python launcher. The first count was [24004, 2332, 2332, 2380, 2380], for all tested CRT cases, shared factors of the base with either rough modulus, and the two allowed cross-divisibilities, respectively. The second was [19467, 12294, 11046], for all admissible embeddings and the cases where $c$ or $b$ shares a factor with $a$. These checks exercise the arithmetic identities only.

~~~python
from math import gcd
from itertools import product
prime=(5,7,11,13,17,19,23,29,31)
tot=[0]*5
for a,n,y,q,r,s in product([2*41,2*43],prime,prime,range(1,10),range(1,24),range(1,24)):
 if n==y or (n-y)%q or gcd(a,q*r*s)>1 or gcd(n,q*r)>1 or gcd(y,q*s)>1 or gcd(r,s)>1: continue
 f=(n-y)//q
 ell=a*f*pow(y*r,-1,n*s)%(n*s)
 value=a+q*r*ell
 assert value%n==0
 m=value//n
 assert (n*m-a)%(q*r)==(y*m-a)%(q*s)==0
 m0=a*pow(n,-1,q*r)%(q*r)
 lifted=[w for w in range(m0,q*r*s,q*r) if (w*y-a)%(q*s)==0]
 assert len(lifted)==1 and (m-lifted[0])%(q*r*s)==0
 for i,ok in enumerate([True,gcd(q,r)>1,gcd(q,s)>1,r%y==0,s%n==0]):tot[i]+=ok
print(tot)
assert min(tot)>0
tot=[0]*3
a,p0,p1=2*3*5,7,11
for z,b,c,w in product(range(1,70),range(1,30),range(2,32),[1,5,12]):
 if gcd(z,a*p0*p1)>1:continue
 lhs=gcd(p1*z*b,p0*c)==1
 rhs=gcd(c,z*b*p1)==1 and gcd(b,p0)==1
 assert lhs==rhs
 if lhs:
  e=a*p0*p1*w*pow(p1*z*b,-1,p0*c)
  assert (e-p0*a*w*pow(z*b,-1,c))%(p0*c)==0
  for i,ok in enumerate([True,gcd(a,c)>1,gcd(a,b)>1]):tot[i]+=ok
print(tot)
assert min(tot)>0
~~~
