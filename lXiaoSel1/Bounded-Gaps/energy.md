# Across-modulus rational energy: removing the full square-root Möbius side

**Internal proof for audit, not the prime distribution estimate.** This supersedes the cutoff .4867 in [kl1-mobius.md](kl1-mobius.md). The balanced terms now need neither a good intermediate modulus divisor nor squarefreeness. Outside that range we use the per-modulus estimates already proved there. No fixed-residue hypothesis is made, and no estimate on a selected positive model is used for a signed prime sum.

## 1. Across-modulus lemma

Let $\mathcal Q$ be any subset of the integers in $[R,2R]$. For each $Q\in\mathcal Q$, $a_Q$ is a unit modulo $Q$ and can vary independently. Suppose $1\le M,N,Z,R\le X^{O(1)}$, $N\ll R$ and all coefficients have size $X^{o(1)}$. Put
\[
 S_Q=\sum_{\substack{m\asymp M,\ n\asymp N\\ (mn,Q)=1}}
 \sum_{1\le h\le Z} A_Q(m,h)B_Q(n)e_Q(a_Q h\overline{mn}).
\]
The supports of $m,n$ are contained in fixed positive dyadic intervals. Coefficients may vanish within them. Then
\[
 \boxed{\displaystyle
 \sum_{Q\in\mathcal Q}|S_Q|
 \ll X^{o(1)} RMNZ\, N^{-1/4}(1+R/M^2)^{1/4}.}                              \tag{1}
\]

**Proof.** By Cauchy–Schwarz on $Q,n$, the square of the left side is bounded up to subpowers by $RN$ times
\[
 \sum_{Q\in\mathcal Q}\sum_{\substack{n\asymp N\\(n,Q)=1}}
 \left|\sum_{\substack{m\asymp M,\ h\le Z\\(m,Q)=1}}
 A_Q(m,h)e_Q(a_Q h\bar m\bar n)\right|^2.
\]
The $n$-sum is over the full dyadic interval after removing $B_Q$. On expansion, let $r_Q(u)$ count all ordered pairs of allowed $(m,h),(m',h')$ with $h\bar m-h'\bar m'\equiv u\bmod Q$, discarding coefficients. The expression is bounded up to subpowers by
\[
 \sum_{Q,u} r_Q(u)\left|K_Q(u)\right|,\qquad
 K_Q(u)=\sum_{\substack{n\asymp N\\(n,Q)=1}}e_Q(a_Q u\bar n).
\]
Parseval on residues gives $\sum_{Q,u}|K_Q(u)|^2\ll R^2 N$, since $a_Q$ is a unit and every residue has bounded multiplicity in the $n$-interval. To bound $\sum_{Q,u}r_Q(u)^2$, consider an ordered quadruple with nonzero integer
\[
 \mathcal D=(m_1m_2m_3m_4)
 \left(\frac{h_1}{m_1}-\frac{h_2}{m_2}-\frac{h_3}{m_3}+\frac{h_4}{m_4}\right).
\]
Every contributing $Q$ divides $\mathcal D$, so there are at most $X^{o(1)}$ possibilities. The total nonzero contribution is $\ll (MZ)^4 X^{o(1)}$.

If $\mathcal D=0$, fix $h_1,\ldots,h_4$. Write $d_j=m_j/(m_j,h_j)$ and $L=\operatorname{lcm}(d_1,d_2,d_3,d_4)$. The maximum positive exponent of each prime in these denominators must be attained at least twice: after multiplying the rational identity by $L$ and reducing modulo the prime, a unique maximum would give exactly one nonzero term. Hence $L^2\mid\prod d_j$ and $L\ll M^2$. Given $L$ and each $h_j$, $m_j\mid Lh_j$, so there are at most $X^{o(1)}$ possibilities for the four $m_j$. This also includes proportional and repeated fractions. The zero contribution is $\ll RM^2 Z^4 X^{o(1)}$. Thus
\[
 \sum_{Q,u} r_Q(u)^2\ll X^{o(1)}(MZ)^4(1+R/M^2).
\]
Cauchy–Schwarz in $Q,u$ and the preceding Parseval bound complete (1). There is no assumption that each individual modulus has the average number of collisions. $\square$

## 2. Application to the actual trial

Use the notation of kl1-mobius.md and put $z=\sqrt{2X}$ and $\mu_z(d)=\mu(d)\mathbf1_{d\le z}$. For every fixed $C,J>0$, on the very same mixed moduli,
\[
 \sum_Q\tau(Q)^C\max_{(a,Q)=1}|\Delta_Q(\mu_z*\log;a)|
   \ll_{w,C,J} X(\log X)^{-J}.                                              \tag{2}
\]
To prove this, select a maximizing primitive residue at each modulus. Use §§2–3 of kl1-mobius.md, with $A=.5+O(1/\log X)$ and $U=X^{.05}$. Keep its endpoint argument; in particular the logarithmic powers from smoothing and the order kernels are harmless against a fixed saving. The range $D\le.459$ and the coprime-mean frequencies are unchanged. For the term with two short Möbius variables, the remaining interval can have length $O(X^{.5})$ which may exceed $Q$; split into $O(1+X^{.5}/Q)$ pieces of length at most $Q$. This gives exponent at most $.1+1.5(.53992)+.0001<1$.

For the Type II term let the two factors have dyadic exponents $v\le D-v$ with $.049\le v\le D/2+o(1)$. Write $Q\asymp R=X^s$; dyadic endpoint shifts in exponents are $o(1)$ and are absorbed by the strict margins below.

* For $s\le.535$ and $v\le.16$, or $s\ge.535$ and $v\le.15$, apply kl1-mobius.md (5) with $f=1$ and the shorter factor on the $m$ side.
* For $s\ge.535$ and $.15\le v\le.16$, choose a divisor $f$ of exponent in $[.020,.109]$. Indeed each of $D_0,E_0$ has at most two prime factors of exponent $>.109$, because each side has mass $\le.29$. Their total mass above $.109$ is thus at most $2(.13)+.2499=.5099$. The remaining mass of $Q$ is at least $.535-.5099>.020$ up to dyadic rounding; the wheel contains no large primes. Take a single atom in the desired interval if possible, otherwise sum small atoms to first crossing $.020$. Apply the same bound with this $f$.
* For $v\ge.16$ **swap the two variables**: take $M=X^{D-v}$ and $N=X^v$ up to constant factors. Use (1), with $Z$ a common upper bound $O((R/T)X^\varepsilon)$ for the Poisson ranges in the modulus block, absorbing their individual cutoffs into $A_Q$. Here $T\asymp X^{1-D}$ denotes the original smooth variable, not the companion support exponent. The coefficients remain separated after the outer Mellin inversion and the exact factor-product order test; negative $h$ is handled by changing the unit. The ratio $Z/H$, with $H=Q/T$, is $\ll X^\varepsilon$ uniformly, and $N\ll R$. After the $H^{-1}$ prefactor the two resulting powers are
\[
    s+D-v/4,\qquad s+D+(s-2(D-v)-v)/4 .
\]
Their respective maxima are $.99992$ and $.98740$ up to vanishing errors. The two per-modulus powers in the first two cases are (6) of kl1-mobius.md with $D=.5$ and the stated $\alpha=\log_X f$ bounds. Their maxima are at most $.9999$; the longer factor there has $D-v<s-\alpha$, as needed.

Choose $\varepsilon$ sufficiently small. All estimates precede restoration of the sharp interval, where arbitrarily large log savings suffice. This proves (2).

## 3. Exact surviving term

For $t\in(X,2X]$ two factors both above $z$ are impossible. Therefore the exact replacement of $\Lambda$ in trial37.md (9) can now be taken to be only
\[
 \boxed{\displaystyle
   -\sum_{\substack{d e u v=t\\d,e\le\sqrt{2X},\ de>X^{.235}}}
       \mu(d)\mu(e)\log u.}                                                 \tag{3}
\]
The justification is (2) and kl2-hb.md (2) with the truncated two-variable coefficient. In particular the sign in front of (3) is **minus**, and no central pair with both Möbius arguments above the new cutoff remains. This removes the real five-colour barrier for the single-variable term by a different argument, not by disproving the barrier for (6).

This is still a signed sum of actual arithmetic errors. Even on the fiber $u=v=1$ the logarithm is zero, but very short nontrivial free factors and arbitrary Möbius signs remain outside all estimates above. Nothing here proves (9), $H_1\le168$, or a fixed gap. Run **py -3 -B energy_check.py** for the rational power inequalities and collision checks and **py -3 -B kl2_check.py** for coefficientwise logarithm identities. The numerical regressions are not a verification of the analytic argument.
