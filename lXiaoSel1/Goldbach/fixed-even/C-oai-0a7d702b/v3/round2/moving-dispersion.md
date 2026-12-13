# Centered double dispersion at a moving residue

12 December 2026. dioph, batch 41, second assignment. All five frozen input hashes matched. This proves the elementary reduction in [the proposal §§1–2](../scout/three-sevenths-proposal.md), SHA-256 90733BDF9C55972ED874BCA8A8DE4238948DBF6826AF844C28D058779E8E7109, including the wider parameter range requested for the actual application. The mixed-cusp estimate and its terminal budget are separate inputs to a full bilinear estimate.

The starting references are [Runbo Li, arXiv:2611.29075v2, Lemma 3.2 and §11, (77)–(84)](https://arxiv.org/pdf/2611.29075v2#page=25), local extraction lines 678–703 and 3472–3990, SHA-256 9E4E455B86AB8AE1F57436FC1577B7B0DF23F4B773F56EAB6AFFEA6AB0583DA3, and the warning on growing residues in [Karalis–Cleveland §7, p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18). Li's fixed-residue theorem is not applied. In particular his small-phase replacement at lines 3618–3638 is unavailable here. Section 5 gives a uniform separation without this replacement.

## 1. Precise output and parameters

Write $\mathrm e(y)=\exp(2\pi i y)$, $\mathrm e_d(y)=\mathrm e(y/d)$, $L=\log x$. Use $A=N=2x$ or more generally any positive integer $A\asymp x$. Take dyads $q\asymp Q$, $s\asymp T$ prime, $n\asymp P$, $m\asymp M$, $PM\asymp x$. For definiteness each ordinary dyad is $(Y,2Y]$. We allow fixed constant adjustments in the scales. Use lower-case $p,\lambda,t,\epsilon_e$ for the exponents of $P,Q,T,E$, respectively. The main range is
\[
 \begin{split}
 .14868\le t\le .151,\qquad &.500001\le\lambda+t\le .547,\\
 .5-t/2-.00002\le p\le .435,\qquad
 &\epsilon_e=.026,\qquad \rho=.0676 .
 \end{split}                                                         \tag{1}
\]
A later check in §7 includes the original proposal with $p=3/7$ and $\epsilon_e=.010$.

Use independent complex weights $\gamma_q,\nu_s,\alpha_n,\beta_m$, with
\[
 |\gamma_q|\le\tau(q)^{C_0},\qquad |\nu_s|,|\alpha_n|,|\beta_m|\le1,\qquad
 (qs,A)=1,\qquad P^-(n)\ge x^\rho\ \text{on the support of }\alpha .
\]
We allow arbitrary $q$ including an extra short factor already incorporated in $\gamma_q$. A fixed log power in a weight is harmless by scaling. For $\alpha$ assume the following weak form of Siegel–Walfisz. For any $B,D>0$, each nonprincipal primitive character $\chi$ of conductor $d\le L^B$ satisfies $\sum_n\alpha_n\chi(n)\ll_{B,D} P L^{-D}$ uniformly. The reduced-class hypothesis of K5, lines 1633–1654 implies this by summing at most $L^B$ classes and increasing the saving. A bounded convolution of fixed many labelled prime intervals of scales at least a fixed positive power of $x$ satisfies it by fixing all but one prime, with the remaining upper and lower product cuts giving an interval. A fixed tuple carrying a nonunit factor gives zero. This assumption will be used only in the $q$ center.

The sum of interest is
\[
 \mathcal D=\sum_{q,s,n,m}\gamma_q\nu_s\alpha_n\beta_m
    \left(1_{qs\mid mn-A}-\frac{1_{(mn,qs)=1}}{\varphi(qs)}\right).         \tag{2}
\]
The restrictions on $A$ are absorbed into the two separate modulus arrays. An additional condition $(q,s)=1$ can be included as explained below. General joint coefficients in $(q,s)$ are outside the proof.

Fix a prime $e\in(E,2E]$ with $(e,A)=1$. Such a prime exists for large $x$ by PNT and the bounded number of prime divisors of $A$ above $E$. This prime is an auxiliary congruence for Cauchy's inequality. It is unrelated to any small divisor already in $q$. Define
\[
 F=4P/(QE),\quad H_0=QT^2/M,\quad H=H_0 x^{o(1)},\quad
 X_1=\frac{MP^2}{QE},\qquad X_2=\frac{P^2T^3}{E}.
\]
The subpower enlargement of $H$ is chosen at (7). The numerical checks needed here are
\[
\begin{array}{c|c}
 \text{quantity} &\text{exponent in (1), up to }O(1/L)\\ \hline
 F & [.00132,.059999]\\
 H_0 & [ .074321,t-.018]\\
 M/(QT) &\ge .018\\
 QET/P &\ge .091001\\
 FH_0/T &2p+t-1-\epsilon_e\le -.005 .
\end{array}                                                           \tag{3}
\]
In particular $F<x^\rho$ with fixed room, $H=o(T)$ and $e$ is smaller than every prime in $n$ and every $s$.

The output is a reduction of (2) to the explicit squares $Z$ in (9) and then to the signed Kloosterman sums (12)–(13). If those squares satisfy $Z\ll X_2 x^{-\eta}$ for some fixed $\eta>0$ uniformly in the allowed separated weights, then $\mathcal D\ll_D x L^{-D}$ for every fixed $D$. For the main application one only needs a power saving on the total off-diagonal Kloosterman expression, since the $\Delta=0$ terms already save a power. The proof below leaves repeated primes with nonzero difference and the mixed-cusp estimate to the spectral calculation.

## 2. Center at the outer modulus

First truncate $\gamma_q$ at $L^B$ with $B$ sufficiently large in terms of $C_0$ and the desired final power. For fixed $q,s$ coprime to $A$, the absolute cost of the bracket summed over $n,m$ is
\[
 \ll P(M/(qs)+1)+PM/\varphi(qs)\ll x\,\tau(qs)/(qs).
\]
For incidence, a nonunit $n$ contributes zero. The last bound uses $QT\ll M$. Thus the discarded contribution is $\ll x L^{-B+O_{C_0}(1)}$ by the harmonic divisor moments, for instance $\tau(q)^j\le\tau_{2^j}(q)$ for fixed positive integer $j$. Divide the remaining array by $L^B$ and increase all subsequent requested logarithmic savings. We now use one-bounded arrays. The same bound discards $e\mid q$ at cost $O(x^{1-\epsilon_e+o(1)})$. If initially restricted to $(q,s)=1$, extend to all pairs at cost $O(x^{1-t+o(1)})$ by summing $s\mid q$. The proof will not assume coprimality of $q,s$.

Let $\Delta_q$ denote the inner discrepancy in (2) with modulus $q$ alone and the arrays $\alpha,\beta$. Put
\[
 B_s(q,n,m)=1_{(n,s)=1}\left(1_{qs\mid mn-A}-\frac1s1_{q\mid mn-A}\right).
\]
Then, writing $\mathcal D_0$ for the sum after normalization and deletion of $e\mid q$,
\[
 \mathcal D_0=\sum_{q,s,n,m}\gamma_q\nu_s\alpha_n\beta_m B_s(q,n,m)
          +\left(\sum_s\nu_s/s\right)\sum_q\gamma_q\Delta_q
          +O(x^{1-t+o(1)}).                                           \tag{4}
\]
Indeed $s\mid q$ gives exact agreement, since $\varphi(qs)=s\varphi(q)$ and the $q$ incidence already forces $(n,s)=1$. For $s\nmid q$, the error from $s\mid n$ in the $q$ incidence is bounded for each pair by $O((P/s)(M/q+1)/s)$. The two principal densities differ by $1/(s(s-1)\varphi(q))$ on units at $s$ and by $1/(s\varphi(q))$ on nonunits at $s$, with the common unit restriction at $q$. The number of the latter pairs $n,m$ is $O(PM/s)$. Summing these bounds gives (4). The restriction $(n,s)=1$ is inside the $s$ sum. It enforces cancellation of the zero frequency later.

Here is a proof of the required large-sieve estimate on the second term. Character orthogonality at $q$ deletes the principal character. Each other character is induced by a primitive character $\chi$ of conductor $d>1$, with $q=bd$. Its two sequence sums are
\[
 U_b(\chi)=\sum_{(n,b)=1}\alpha_n\chi(n),\qquad
 V_b(\chi)=\sum_{(m,b)=1}\beta_m\chi(m).
\]
This decomposition allows $(b,d)>1$. The factor $\overline{\chi(A)}$ has modulus one, and $1/\varphi(bd)\le1/(\varphi(b)\varphi(d))$. For $d\le L^J$, the difference between $U_b(\chi)$ and the unrestricted sum is $O(P x^{-\rho}L)$ since all primes of a shared factor are at least $x^\rho$. Use the stated Siegel–Walfisz bound with $D$ enlarged by $J+4$, $|V_b|\ll M$, and $\sum_{b\le 2Q}1/\varphi(b)\ll L^2$. This gives any desired log saving.

On a dyadic conductor range $d\asymp D_1$, Cauchy and the multiplicative large sieve give, for each $b$,
\[
 \sum_{d\asymp D_1}\frac1{\varphi(d)}
       \sum_{\chi\bmod d}^{*}|U_b(\chi)V_b(\chi)|
 \ll \frac{\sqrt{PM(P+D_1^2)(M+D_1^2)}}{D_1}.                         \tag{5}
\]
One can also allow an extra log on the right. Indeed the primitive Gauss sum identity and orthogonality bound the character square sum with weights $d/\varphi(d)$ by the additive square sum over reduced $a/d$ for these $d$. Those fractions are separated on the circle by $\gg D_1^{-2}$. The geometric sum bound on each entry of the dual Gram matrix gives row sums $O(Y+D_1^2 L)$ for a sequence interval of length $O(Y)$, proving the needed version for $Y=P,M$ directly. In particular the masks $(n,b)=(m,b)=1$ cause no loss.

The right side of (5) is $O(x/D_1+\sqrt x(\sqrt P+\sqrt M+D_1))$ up to logs. Since $D_1\ll Q\ll x^{.39832}$, the last three terms save a power. For $D_1\gg L^J$ take $J$ large enough before fixing the Siegel–Walfisz saving. Summation over $b$ with $1/\varphi(b)$ and over dyads loses only logarithms. This proves the required bound uniformly including the moving $A$. If $q$ is a product solely of primes above $x^\kappa$ for a fixed $\kappa>0$, every nonprincipal conductor already exceeds that floor. Then (5) alone gives a power saving without Siegel–Walfisz.

## 3. First Cauchy and elementary diagonals

Before enlarging $m$, delete all $n\mid A$ from the first sum of (4). There are $x^{o(1)}$ such $n$ and the cost per $n$ is $O((M+QT)x^{o(1)})$ by counting the $m$ progressions. This deletion ensures $mn-A\ne0$ even after smoothing. Write $\alpha'_n=\alpha_n1_{n\nmid A}$. Choose fixed nonnegative smooth functions $W,U$ supported in $(1/2,5/2)$ and at least one on $[1,2]$. Split $n$ into residue classes modulo $e$ and apply Cauchy to $q,m$ and the class, paying $O(QME)$ in the square. We obtain
\[
 \left|\sum_{q,s,n,m}\gamma_q\nu_s\alpha'_n\beta_m B_s\right|^2
  \ll QME\,\mathcal X ,
\quad
 \mathcal X=\sum_{\substack{q\ge1\\(q,Ae)=1}} W(q/Q)
          \sum_m U(m/M)\sum_{a\bmod e}
 \left|\sum_{n\equiv a\bmod e}\alpha'_n\sum_s\nu_s B_s(q,n,m)\right|^2 .   \tag{6}
\]
The extension by positivity drops the original $q$ support and the $m$ array. Retain $(q,Ae)=1$. There is no sum over auxiliary primes $e$.

In the expansion each nonzero term requires $(n_i,q)=1$, $n_1\equiv n_2\bmod q$ since $m$ is then invertible modulo $q$, and $n_1\equiv n_2\bmod e$. Hence $n_1\equiv n_2\bmod qe$. The individual unit conditions $(n_i,s_i)=1$ are also retained.

* For $n_1=n_2=n$, the inner $s$ sum in absolute value is at most $1_{q\mid mn-A}(\tau(|mn-A|)+O(1))$. For each $q$ there are $O(P(M/Q+1))$ choices of $n,m$. This part is $O(PM x^{o(1)})$, of relative size $O((QE/P)x^{o(1)})$ against $X_1$.
* Otherwise write $n_1-n_2=qef$, $1\le |f|\le F$. Both $n_i$ are units at $qe$. Any common prime factor divides $f$, impossible by (3). In particular $(n_1,n_2)=1$. For a fixed $q$ the number of pairs is $O(P^2/(QE))$.
* If $s_1=s_2=s$ and $n_1\ne n_2$, the double incidence would force $qs\mid n_1-n_2$, hence $qse\mid n_1-n_2$, since $(e,qs)=1$. This is impossible by (3), including when $s\mid q$. For each $q,n_1,n_2,s$ the other three terms cost in total $O((M/(Qs)+1)/s+(M/Q+1)/s^2)$. Summed over $s$ this is $O(M/(QT))$. Their total is $O(X_1/T)$.

Thus these parts have a fixed power saving against $X_1$. The remaining terms use distinct $s_1,s_2$ and distinct $n_1,n_2$.

## 4. Poisson in the first smooth variable

Use $\widehat U(y)=\int U(v)\mathrm e(-yv)\,dv$. For fixed remaining indices the two conditions modulo $qs_1,qs_2$ have exactly one common class $\mu$ modulo $q s_1s_2$. Their gcd is $q$ and their classes agree there. This works even if one $s_i$ divides $q$. Each single incidence in the centered product already implies the common $q$ condition. Poisson on the four progression terms has respective zero contributions in units $M\widehat U(0)/(q s_1s_2)$ equal to $1,-1,-1,1$, so these cancel exactly. All nonzero frequencies except those of the double incidence are negligible to any power of $x$ since $M/(QT)\gg x^{.018}$ and $\widehat U$ is Schwartz. In the double incidence retain
\[
 \frac{M}{q s_1s_2}
 \sum_{1\le |h|\le H}\widehat U\left(\frac{hM}{q s_1s_2}\right)
                   \mathrm e\left(\frac{h\mu}{q s_1s_2}\right).
                                                                         \tag{7}
\]
One may take $H=20 H_0 Y$ where $Y\ge1$ is the least integer satisfying $\sup_{|z|>Y}|z^2\widehat U(z)|\le x^{-30}$. Schwartz decay gives $Y=x^{o(1)}$ by using a sufficiently high fixed derivative for each desired exponent. The tail is negligible even after all outer sums. This construction needs no derivative estimate with order depending on $x$.

For the phase choose $X$ with
\[
            X n_2s_1\equiv Aef\pmod{n_1s_2}.
\]
The inverse exists since $(n_1,n_2)=(n_1,s_1)=(n_2,s_2)=(s_1,s_2)=1$. Multiplication by $q$ gives $qXn_2s_1+A n_2\equiv A n_1\bmod q n_1s_2$. Therefore $(qXs_1+A)/n_1$ is an integer in the required class. In Li's Lemma 3.2 the common modulus is $q$ and the difference quotient is $ef$. Consequently the exact phase is
\[
 \mathrm e_{n_1s_2}\!\left(Ahef\,\overline{n_2s_1}\right)
        \mathrm e\!\left(\frac{Ah}{q s_1s_2 n_1}\right).                  \tag{8}
\]
The second factor can have order-one variation for $|h|\asymp H_0$. We keep it.

## 5. Uniform separation and the second Cauchy step

Factor $M/(QT^2)$ from (7). Set
\[
      z=q/Q,\quad b=n_1/P,\quad u=s_1/T,\quad v=s_2/T,\quad y=h/H_0,
      \qquad \kappa=A/(MP).
\]
Apart from fixed smooth cutoffs equal to one on the $b,u,v$ supports and supported away from zero, the multiplier that remains beside the first factor of (8) is
\[
       \mathcal W(z,b,u,v,y)
       =\frac{W(z)}{zuv}\widehat U(y/(zuv))
                     \mathrm e\!\left(\frac{\kappa y}{zuvb}\right).
\]
All its Schwartz seminorms are bounded uniformly for $A\asymp x$, $PM\asymp x$. The four positive variables are in fixed compact sets, each differentiation of the phase costs at most a polynomial in $|y|$, and the transformed smooth weight absorbs every such polynomial. Hence $\|\widehat{\mathcal W}\|_1=O(1)$ in five real variables. Fourier inversion separates the five factors with a bounded total integral. The sharp condition $1\le |h|\le H$ remains inside the $h$ sum. The proof never discards the second factor of (8) or differentiates $q=(n_1-n_2)/(ef)$ at a small difference.

Fix the Fourier parameters. The phases in $q/Q,n_1/P,s_2/T$ have modulus one and are outer weights. Write $s=s_2$, $b_1=s_1$ from now on. The inner array $\xi(h,b_1)$ is the product of $\nu_{b_1}$ and the separated unit factors in $h/H_0,b_1/T$, independent of $q,n_1,n_2,f$. We can allow any bounded array here. The external factor includes $\alpha'_{n_1}\overline{\alpha'_{n_2}}\,\overline{\nu_s}$ and the three outer phases. The indicator $q=(n_1-n_2)/(ef)$ integral and positive on the specified smooth support, the condition $(q,Ae)=1$ and the $q$ unit conditions on $n_i$ are entirely external. In particular no condition $(q,b_1)=1$ has to be removed from this inner sum.

Before Cauchy there are $\ll P^2T x^{o(1)}/E$ choices of $n_1,n_2,f,s$. Indeed $n_1\equiv n_2\bmod e$ gives $O(P^2/E)$ pairs, $f$ is a signed divisor of $(n_1-n_2)/e\ne0$ and there are $O(T)$ choices for $s$. After Cauchy, enlarge the nonnegative square by dropping all $q$-dependent conditions, the restriction $n_i\nmid A$, and the original $n_i$ supports, keeping exactly the displayed restrictions below. For fixed nonnegative smooth $\Psi_1,\Psi_2$ supported in $(1/2,5/2)$ and at least one on $[1,2]$, put
\[
 \begin{split}
 Z={}&\sum_{\substack{s\asymp T\ {\rm prime}\\(s,Ae)=1}}
 \sum_{1\le |f|\le F}
 \sum_{\substack{n_1\equiv n_2\bmod e,\ (n_1,e)=1\\
                 (n_1,n_2)=1,\ (n_2,s)=1}}
 \Psi_1(n_1/P)\Psi_2(n_2/P)\\
 &\hspace{3mm}\cdot
 \left|\sum_{\substack{b_1\asymp T\ {\rm prime}\\(b_1,Ae s n_1)=1}}
           \sum_{1\le |h|\le H}\xi(h,b_1)
         \mathrm e_{n_1s}\!\left(Ahef\,\overline{n_2 b_1}\right)\right|^2 .
 \end{split}                                                           \tag{9}
\]
The congruence already ensures $(n_2,e)=1$. There is no need for $(n_1,s)=1$ or $(n_2,b_1)=1$. Such extra conditions would affect the second Poisson calculation. Since $n_i\asymp P>1$, their coprimality still ensures $n_1\ne n_2$.

Taking the supremum over the separated arrays after the integral, the estimates are
\[
 \mathcal X\ll PM x^{o(1)}+X_1/T+
       \frac{M}{QT^2}x^{o(1)}
       \left(\frac{P^2T}{E}\right)^{1/2}\sup Z^{1/2}
       +O(x^{-10}).
                                                                         \tag{10}
\]
Here $(M/(QT^2))\sqrt{(P^2T/E) X_2}=X_1$ and $QME X_1=(PM)^2$. This proves the reduction asserted in §1 through (6). No factor $F$ is paid before the second square root. Inside the enlarged $Z$, $f$ has become an independent variable, a fact used in the next step.

## 6. The exact Kloosterman expression

Expand (9), denoting the second copy by $b'_1,h'$. Put
\[
      r=b_1 b'_1,\qquad \Delta=h b'_1-h'b_1,\qquad c=n_1s .
\]
The complex coefficient is $\xi(h,b_1)\overline{\xi(h',b'_1)}$. The difference phase is $\mathrm e_c(Aef\Delta\,\overline{r n_2})$ and its unit restriction is exactly $(r n_2,c)=1$ in addition to $(n_1,e)=1$, $n_2\equiv n_1\bmod e$ and the prime exclusions against $Ae$. For $\Delta=0$, since $H=o(T)$, necessarily $b_1=b'_1,\ h=h'$. Thus the contribution to $Z$ is
\[
            \ll T^2 H F P^2/E=X_2\cdot HF/T\ll X_2 x^{-.005+o(1)}.       \tag{11}
\]

Take $\Delta\ne0$ and define $S(a,b;c)=\sum_{v\bmod c}^{*}\mathrm e_c(a\bar v+bv)$. This is symmetric by inversion. The condition $(e,c)=1$ follows from $(e,n_1s)=1$. For each unit $v\bmod c$ the conditions $n_2\equiv v\bmod c$, $n_2\equiv n_1\bmod e$ give the CRT phase $\mathrm e_c(k\bar e v)\mathrm e_e(k\bar c n_1)$. The latter factor equals $\mathrm e_e(k\bar s)$, independent of $c$ on this support. Poisson gives exactly
\[
 \begin{split}
 &\sum_{\substack{n_2\equiv n_1\bmod e\\(n_2,c)=1}}
      \Psi_2(n_2/P)\mathrm e_c(Aef\Delta\,\bar r\bar n_2)\\
 &\qquad=\frac{P}{ec}\sum_{k\in\mathbb Z}
        \widehat{\Psi_2}\left(\frac{kP}{ec}\right)
        \mathrm e_e(k\bar s)\, S(A f\Delta\bar r,k;c).
 \end{split}                                                           \tag{12}
\]
Indeed the initial complete sum has entries $(Aef\Delta\bar r,k\bar e)$ and the change $v=e v'$ gives the displayed entries without any factor of $e$. This also shows the sign of the additive phase with our Fourier convention. No assumption that $A$ or $f\Delta$ be a unit modulo $c$ is made.

Now $s\mid c$, $(r,c)=1$. The remaining restriction $e\nmid c$ can be subtracted by taking the difference of the conditions $s\mid c$ and $se\mid c$. This is an identity **after** obtaining (12) on the unit support. Its right side, written in terms of $c$, has no $\bar e\bmod c$ and defines the same extension in both sums, even at $e\mid c$. In particular the right side need not equal the original Poisson formula at a nonunit $c$. The two extensions cancel there.

For clarity set $C=PT$. For each $s,f,b_1,b'_1,h,h'$ as above satisfying $(b_1 b'_1,sAe)=1$ and $\Delta\ne0$, the contribution to $Z$ is the complex coefficient times
\[
 \frac{P}{eC}\sum_{k\in\mathbb Z}\mathrm e_e(k\bar s)
 \left(\sum_{\substack{s\mid c\\(c,r)=1}}
           -\sum_{\substack{se\mid c\\(c,r)=1}}\right)
       \frac{C}{c}\,\Psi_1(c/(sP))\,
       \widehat{\Psi_2}\!\left(\frac{kP}{ec}\right)
       S(Af\Delta\bar r,k;c).                                           \tag{13}
\]
The $k$ sum can be restricted to $|k|\le ET x^{o(1)}$ with negligible error, by the same tail choice as in (7), using even the trivial bound by $c$ for the complete sum. On dyads $|k|\asymp K$, $c\asymp C$ the normalized derivatives in $k/K,c/C$ are uniformly bounded, since $\widehat{\Psi_2}$ is Schwartz. For fixed $r,s$, the factor $\mathrm e_e(k\bar s)$ belongs in the $k$ sequence. It has no dependence on $f,\Delta$ or $c$. The coefficients from $f,h,h',b_1,b'_1$ are independent of $c,k$. Splitting signs and grouping by $|f\Delta|$ therefore gives precisely the separated dependence required by the proposed mixed-cusp estimate. For equal primes and nonzero difference the cancellation of $b_1$ in $\Delta/r$ is legal on $(b_1,c)=1$. The treatment of those coefficients and both spectral budgets is separate.

An elementary reserve for $k=0$ already follows from $|S(a,0;c)|\le(a,c)$. For $z=Af\Delta\ne0$,
\[
 \sum_{n_1\asymp P}(z,s n_1)\le s\sum_{n_1\asymp P}(z,n_1)
                      \ll sP\,\tau(|z|).
\]
Together with $P/(ec)\asymp1/(ET)$ this gives $O(T^3 H^2 F P x^{o(1)}/E)$ for all such terms, of relative size $O((H^2 F/P)x^{o(1)})$ against $X_2$. The exponent is $2p+(\lambda+t)+3t-2-\epsilon_e\le-.156$ on (1). This crude check suffices without exploiting $(A,s)=1$.

## 7. Original narrow box and scope

For the initial proposal take $p=3/7,\ \lambda\in[.35120,.35122],\ t\in[.149,.14901],\ \epsilon_e=.010,\ \rho=.085$. The upper exponent for $F$ is below $.067372$, the lower is above $.06735$, $H_0$ has exponent below $.077812$ and $M/(QT)$ has exponent above $.07119$. The exponent of $FH_0/T$ is at most $-.00384714$. Thus all steps apply there as well. With $q$ a product of the two other large primes, even the small-conductor alternative of §2 is unnecessary.

This argument removes the moving-residue issue through Poisson for the stated bilinear family. A bound on (13) for nonzero frequencies needs a separate spectral estimate. Passing from this family to a sum over actual prime-product configurations also requires a decomposition that gives the independent arrays, the roughness and, in the general $q$ case, the necessary Siegel–Walfisz condition. No conclusion for a Goldbach exception follows here.

## 8. Full asymmetric layer using a dyad-dependent auxiliary prime

The same proof works throughout
\[
 \boxed{\ .14868\le t\le .156,\quad .500001\le d=\lambda+t\le .547,\quad
      .5-t/2-.00002\le p\le .438,\quad
      \epsilon_e=p-.401,\quad \rho=.0676 .\ }
\]
Choose $E=P x^{-.401}$ and one prime $e\asymp E$ coprime to $A$ once the $P$ dyad is fixed. In particular the auxiliary choice is independent of $n_1,n_2,q,s,m$. The value $\epsilon_e$ controls only the auxiliary congruence scale. Any extra divisor in $q$ remains inside $\gamma_q$.

Indeed $.02098\le\epsilon_e\le.037<\rho$, and $.344001\le\lambda\le.39832$. The $q$-center proof including the $e\mid q$ deletion therefore retains fixed power room where required. The replacements for (3) are
\[
\begin{array}{c|l}
 F & .401-\lambda\in[.00268,.056999]\\
 H_0 & p+d+t-1\in[.074321,t-.015]\\
 M/(QT) &1-p-d\ge.015\\
 QET/P &d-.401\ge.099001\\
 FH_0/T &p+t-.599\le-.005\\
 H_0^2F/P &p+d+3t-1.599\le-.146 .
\end{array}
\]
Thus (6)–(13) and the power savings for both elementary diagonals and the zero Poisson frequency persist uniformly. The usual $O(1/L)$ exponent changes for bounded dyadic factors are harmless. As before the nonzero spectral estimates are a separate step.
