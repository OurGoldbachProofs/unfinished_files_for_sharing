# R58 · Positive overlap in an exterior window of fixed logarithmic ratio

**Status.** Elementary paper argument using classical Bombieri–Vinogradov and upper sieves. No use of the Hughes preprint or any project modification is required in this file. The conclusion on total variation does **not** imply that the sign is unpredictable.

## 1. Scope

Use the two laws of [R56 exterior, §1](../../round56/lead/exterior.md), but put
\[
 L=\log X,\quad \ell=\log L,\quad U=\exp(L^\alpha),\quad Z=U^\rho,
 \qquad 0<\alpha<1,\quad 1<\rho<\infty
\]
with both exponents fixed. As there, \(h\ne0\) is a fixed integer; the initial prime p is uniform on \((X,X+H]\), \(p\equiv a\bmod m\), \((a,m)=1\), \(m\le L^\tau,\ XL^{-\beta}\le H\le X\), for fixed \(\tau,\beta\ge0\). Write \(\mathcal J=(X-h,X+H-h]\). Let \(\mu_X\) be the law of \((B(p-h),T(p-h),\lambda(p-h))\), where B is the entire \(\le U\) part and T the entire \(>Z\) part. The comparison \(\sigma_X\) is the product of the R56 small-part law \(\pi_b=\Pr(B_*=b)\), the law of the \(>Z\) part of a uniform integer in \(\mathcal J\), and the independent fair sign.

There is an absolute-in-\(\rho\) constant \(c_h>0\) such that, uniformly in the classes and intervals above,
\[
 \frac1\rho\ \le\ \liminf_X d_{\rm TV}(\mu_X,\sigma_X)
 \ \le\ \limsup_X d_{\rm TV}(\mu_X,\sigma_X)
 \ \le\ 1-c_h\frac{\min(1,\rho-1)^2}{\rho}.                         \tag{1}
\]
The same bounds hold after dropping the sign. The first inequality is [R57 sharp, §§2–3](../../round57/lead/sharp.md): those two arguments only need \(Z^{O(\ell)}=X^{o(1)}\), and the probability of no hidden primes tends to \(1/\rho\), by Mertens. For the last inequality we exhibit a true subprobability having enough mass and bounded second moment relative to the comparison law.

## 2. The thin piece is populated

Let \(\eta=\min(1,\rho-1)/4,\ B_0=U^\eta\), and \(\mathcal P\) the prime interval \(U<q\le U^{1+\eta}\). Use only records of the exact form
\[
                   p-h=bqt,\quad b\le B_0,\ q\in\mathcal P,\ P^-(t)>Z.         \tag{2}
\]
Here b is automatically U-smooth; there is exactly one middle prime to the first power, and \(bq\le U^{1+2\eta}<Z\). Write \(\nu\le\mu_X\) for the resulting submeasure and \(M=\nu(1)\) for its total mass. Then, writing \(\Pi=\sum_{b\le B_0}\pi_b\),
\[
 M=\Pi\prod_{U<l\le Z}\left(1-\frac1{l-1}\right)
                   \sum_{q\in\mathcal P}\frac{q-1}{q(q-2)}+o(1)
   =(1+o(1))\,\Pi\,\frac{\log(1+\eta)}{\rho},\qquad \Pi\gg\eta .       \tag{3}
\]
Products indexed by l run over primes. To see the lower bound for \(\Pi\), require all primes between \(U^{\eta/10}\) and U to be absent in \(B_*\), at probability \(\sim\eta/10\). Independence leaves the mean logarithm below \(U^{\eta/10}\) at most
\(\log m+\sum_{l\le U^{\eta/10}}l\log l/(l-1)^2\le(\eta/10+o(1))\log U\).
Apply Markov.

Here is the progression justification in (3). For a candidate b restrict to \((b,h)=1,\ (b,m)=g=(a-h,m)\); these necessary conditions hold both in the true event and on the model support. In addition any model-impossible b due to the factor 2 is truly impossible. For each \(b,q\), impose \(bq\mid p-h\) and exclude every \(l\le Z\) from \((p-h)/(bq)\) by adjacent Bonferroni orders at \(C\ell+O(1)\), C a sufficiently large fixed constant. Each term indexed by squarefree d requires one compatible class modulo \([bqd,m]\), or gives zero. All classes needed are reduced or impossible since their moduli are \(X^{o(1)}\). The multiplicity of a modulus r is at most \(\tau_4(r)\) by \(bqd\mid r\). For the maximum prime-count error \(E(r)\) on reduced residue classes at the two endpoints,
\[
 \sum_{r\le m B_0 U^{1+\eta} Z^{C\ell+2}}\tau_4(r)E(r)
 \le(\sum E(r))^{1/2}(\sum\tau_4(r)^2 E(r))^{1/2}\ll_A XL^{-A}
\]
for arbitrary fixed A by Bombieri–Vinogradov, \(E(r)\ll X/r\), and \(\tau_4^2\le\tau_{16}\). Thus the independent unit-lift probabilities conditional on \(p\equiv a\bmod m\) may be used. Conditional on \(bq\mid p-h\), each additional forbidden prime has probability at most \(2/l\), independently, using \((b,m)=g\); at primes dividing m where the valuation of \(p-h\) is forced below \(v_l(m)\) it is zero. The factorial remainder is smaller than every required fixed log power by choosing C large since the reciprocal sum is \(O(\ell)\). The sum of initial divisibility probabilities is \(O_h(m\log B_0)\) by \(1/\varphi([bq,m])\le1/\varphi(bq)\), \(\sum_{b\le u}1/\varphi(b)\ll\log(2u)\), and \(\sum_{\mathcal P}1/(q-1)\ll1\). The resulting exact local probabilities are \(\pi_b\) and, independently, exponent 1 at q of mass \(1/q\) and zero at the other middle primes. This proves (3).

## 3. A second moment over the observed large cofactor

For fixed b as above, put \(m'=m/g,\ G(s)=s/\varphi(s),\
 J_b=\prod_{l\mid b,\,l\nmid m'}(1-1/l)^{-1}\).
The local laws imply
\[
               \pi_b\asymp_h \frac{\varphi(m)}{m'b\log U}
                                      G(m')^2 J_b .                 \tag{4}
\]
For clarity, at \(l^e\Vert m\), the local mass times \(l^{v_l(b)}\) is the l-part of g if \(l\mid m'\), and that part times \(1-1/l\) otherwise. For \(l\nmid m\) it is 1 at positive allowed exponents, and effectively \(1-1/l\) at zero exponent up to a product bounded above and below in terms of h: the ratios outside \(2h\) are \(1-(l-1)^{-2}\). Multiplying and using Mertens gives (4), including cases \(l\mid g,m'\).

Let \(N_b(t)\) count actual q in (2) for this b,t, with all prime, class and interval tests imposed. The total number of initial primes is \(P\sim H/(\varphi(m)L)\), uniformly by the same classical theorem. We claim
\[
 \sum_{b\le B_0:\,\pi_b>0}\ \frac1{\pi_b P^2}
                   \sum_t t N_b(t)^2
       \ll_h \frac{\Pi\log(1+\eta)}{\rho}+o(1).                     \tag{5}
\]
Diagonal pairs of equal q contribute \(o(1)\). Indeed \(t\ll X/(bU),\ 1/\pi_b\ll_h b\log U\) by the same local calculation, and \(\sum_{b,t}N_b(t)\le P\), giving \(O_h(X\log U/(UP))\).

For distinct q and \(q'\), a shared t requires
\[
       q'\equiv q\bmod m',\qquad |q'-q|\ll qH/X .
\]
The first follows since \(b/g\) and t are units at \(m'\), the second by \(bqt\asymp X\). Count t in its prescribed reduced class modulo \(m'\) in the first interval of length \(H/(bq)\), using \(P^-(t)>Z\) and both prime constraints. The elementary upper-bound sieve gives
\[
 \#t\ \ll_h\ \frac{H\,G(m')^3J_b^2}{bq\,m'\log Z\,L^2}
              \prod_{\substack{l\mid(q-q')\\l>3,\ l\nmid m'}}
                              \left(1+\frac1{l-3}\right).           \tag{6}
\]
Indeed, in the progression parameter forbid a root on t up to Z and a root on each of \(bqt+h,bq't+h\) through \(X^{c}\) for a sufficiently small absolute c. Away from \(2\cdot3\,h\,m'bqq'(q-q')\) these form \(2+1_{l\le Z}\) distinct classes. The product differs from the corresponding independent survival factors by bounded ratios because the individual ratios are \(1+O(1/l^2)\). Primes in \(m'\) lose at most three exclusions, those in b outside \(m'\) lose two, and a remaining prime dividing \(q-q'\) loses at most one; the factors belonging to h, 2, 3 and the two isolated primes q and \(q'\) cost \(O_h(1)\). This proves the displayed product bound (a completely covered small modulus gives zero). The dimension-three version of [R53 §2, (4)](../../round53/lead/reverse.md) used here follows identically: the mean \(\sum_{l\le X^c}(\#\mathrm{roots})\log l/l\le(3c+o(1))L\) permits truncation of the Selberg denominator at \(X^{.1}\) by Markov, and the elementary remainder for a squared weight of level \(X^{.1}\) is \(O(X^{.2+o(1)})\) against length \(X^{1-o(1)}\).

For fixed q, the sum of the last product in (6) over eligible distinct prime \(q'\) is
\[
                         \ll\frac{qH}{X\varphi(m')\log U}.          \tag{7}
\]
Expand over squarefree \(s\mid q-q'\), \((s,m')=1\), supported on primes \(>3\), with coefficients \(a_s=\prod_{l\mid s}1/(l-3)\). For \(s\le q^{1/4}\) apply Brun–Titchmarsh on an interval of length \(O(qH/X)\) for the reduced class \(q\bmod sm'\). This length is \(q^{1-o(1)}\) and \(\sum_s a_s/\varphi(s)<\infty\). For larger s, each individual product tail costs at most \(q^{-1/4+o(1)}\) using \(a_s\le 3^{\omega(s)}/s\) and \(|q-q'|\ll q\). Even counting all integers in the interval gives the required saving.

Now multiply (6) by \(O(X/(bq))\) for t and sum using (7). The off-diagonal contribution to \(\sum_t t N_b(t)^2\) is
\[
 \ll_h \frac{H^2}{L^2}\,
       \frac{G(m')^4 J_b^2}{b^2 m'^2(\log U)^2}
                           \frac{\log(1+\eta)}{\rho}
\]
by \(\sum_{q\in\mathcal P}1/q\sim \log(1+\eta)\). Division by \(P^2\) now gives \(O_h(\pi_b^2\log(1+\eta)/\rho)\) by (4), proving (5).

## 4. Recovering the overlap

Whenever \(N_b(t)>0\), every positive integer in \(\mathcal J/t\) is \(\le 3bq<Z\) eventually. Since t is Z-rough, **all** these integers can serve as the small cofactor of t in the ordinary N model. Moreover \(H/t\gg U L^{-\beta}\to\infty\). Thus \(\Pr(T(N)=t)\ge1/(2t)\). The true piece \(\nu\) assigns the mass \(N_b(t)/P\) to the triple \((b,t,-\lambda(bt))\), whose independent mass is at least \(\pi_b/(4t)\). Consequently
\[
  \sum \nu^2/\sigma_X\ll_h M+o(1)
\]
by (3) and (5). Cauchy gives
\[
 1-d_{\rm TV}(\mu_X,\sigma_X)
 \ge\sum\min(\nu,\sigma_X)
 \ge\sum\frac{\nu\sigma_X}{\nu+\sigma_X}
 \ge \frac{M^2}{M+\sum \nu^2/\sigma_X}\gg_h M .
\]
Together with (3) this proves (1). The submeasure used here has a **determined** sign given the pair on its support. A proof of positive ambiguity for the true sign requires true overlap between opposite sign branches; it does not follow from (5).
