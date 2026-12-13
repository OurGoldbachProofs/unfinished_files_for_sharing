# Audit 49b — K5, Proposition 7.1

**Verdict.** I find the proof of Proposition 7.1 valid on paper, using the stated external theorems. In particular the allowed shift reaches \(x(\log x)^B\). No extra power of the shift is needed in §7.5. The hypothesis \((rs,a)=1\) that occurs *inside* the spectral source holds in the application even after extending two summation variables by positivity. There is a harmless small-exponent convention to spell out in Lemma 7.14. I have not reviewed §8 or a downstream bound here.

## Sources and scope

* [Karalis and Cleveland, *A prime plus a product of two or three large primes*](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf), §7, pp. 17–31. The PDF checked has SHA-256 `c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55`. The audit input `scout/tmp/public-K5.txt` has SHA-256 `cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4`. Line numbers below refer to that extraction. The PDF supplies the inverse bars and conjugates lost in the text.
* Assing, Blomer and Li (ABL), [*Uniform Titchmarsh divisor problems*, arXiv:2005.13915v1](https://arxiv.org/pdf/2005.13915v1), 28 May 2020, Theorem 2.3, pp. 4–5 and the proof interface on pp. 10–13. The retrieved PDF has SHA-256 `a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357`. K5 [1] lists both this arXiv record, which shows just v1, and [Advances in Mathematics 393 (2021), 108076](https://doi.org/10.1016/j.aim.2021.108076). The comparison here is to the arXiv formula. I verified the journal metadata only. A focused erratum search returned no correction to this input.
* Maynard, [*Primes in arithmetic progressions to large moduli I*, arXiv:2006.06572v2](https://arxiv.org/pdf/2006.06572v2), Definition 1, (6.1) on p. 12 and Lemma 13.8 on pp. 39–40. The variable for its Siegel–Walfisz condition is the dyadic scale \(P\) here.
* I take standard results including the multiplicative large sieve and Kim–Sarnak \(\theta=7/64\) as inputs. I did not reprove the spectral theorems, compare typeset journal proofs, or run Lean. For [Shiu, 1980](https://doi.org/10.1515/crll.1980.313.161) I checked the bibliographic identity and the applicability of the stated theorem. The elementary alternative below suffices for the uses in this proposition independently of the original wording.

## 1. Spectral input and its actual support

K5 lines 1715–1763 match ABL Theorem 2.3 with \(q=c_0=d_0=1\). This \(q\) has no relation to the \(q\sim Q\) in K5. In the language of ABL the summand uses \(e(an\overline{rd}/(sc))\), \((rd,sc)=1\), with scales \(C,D,N,R,S\ge1\), \(0<n\le N,\ R<r\le2R,\ S<s\le2S\). There is no cap on the positive integer \(a\). The factor \(a^{2\theta}\) multiplies the first group of terms of the **squared** bound, as does the weight \(u^{2\theta}\) on each contracted norm, \(u=n''\mid a^\infty\). The last term is \(D^2NR\|b\|_2^2\), with no division by \(S\). The correction discussed on ABL pp. 5 and 13 to an older formula is incorporated. The shift restriction on ABL's prime-distribution corollary is irrelevant here.

The reduction in K5 Lemma 7.13 (2560–2695) uses the two smallest primes \(p_0<p_1\) outside the prime divisors of \(a\). Chebyshev bounds \(p_1\ll\log(2+|a|)\) since all smaller primes save one divide \(|a|\). For \(z\in(Z,2Z]\) and \(1\le y\le W\), take
\[
(n,r,s,d)=(p_0p_1y,p_1z,p_0,b),\qquad
(C',D',N',R',S')=(\kappa_i C,\kappa_j B,p_0p_1W,p_1Z,p_0/2).
\]
Here \(B,C\) are the dyadic scales of \(b,c\). With \(Z\ge1/2\), \(B,C\ge3\), \(W\ge1\), every scale is at least 1, including \(S'=1\) when \(p_0=2\). The fixed open intervals \((\kappa_i,2\kappa_i)\) for \(\kappa_i=0.45,0.8,1.5\) cover \([1/2,5/2]\). The two cutoffs in \(n\) equal 1 on the indicated integers, and the product of all five cutoffs has the required compact support and inverse-scale derivative bounds. All variables on the support are at least \(1/2\), so the weaker exponents \(1-\epsilon_0\) are allowed. The small \(\epsilon,\epsilon_0\) in ABL are chosen after fixing the desired loss in Lemma 7.13. Fixed powers of \(p_0p_1\) are harmless.

Since \((z,p_0)=1\), the ABL coprimality condition is exactly \((b,p_0)=(c,p_1zb)=1\). An inverse \(v\) of \(p_1zb\) modulo \(p_0c\) makes \(p_1v\) an inverse of \(zb\) modulo \(c\). Consequently the phase is \(e(ay\overline{zb}/c)\). Negative shifts follow by complex conjugation, which also conjugates the coefficients. For every \(u\mid a^\infty\), \((u,p_0p_1)=1\), so the squared contracted norm is exactly \(\sum_{z,y}|\beta_{z,yu}|^2\), zero for \(u>W\). Substitution into ABL gives the two braces of Lemma 7.13 up to factors \(O(p_0^2p_1^2)\) before taking roots.

There is a useful distinction between the general statement and the support actually needed. ABL Lemmas 3.3–3.4 use \((rs,a)=1\), which is absent in the printed Theorem 2.3. I make no inference about eliminating it in ABL's proof. In K5 lines 2996–3019, \(z=ss'\) is built from the support of \(\lambda_\delta\), so \((p_0p_1z,a)=1\). This restriction persists throughout. If one imposes \((z,a)=1\) in Lemma 7.13, all calls to it are still covered. No coprimality with \(a\) is needed for the enlarged variables \(b,c\).

## 2. Shift, smooth factors and variance

Write \(L=\log x\). Lines 1957–2071 give
\[
 x^\epsilon/2\le P\le 3x^{1/2-4\epsilon},\qquad
 Q_1Q_2Q_3\le 2 M x^{-9\epsilon}.
\]
For any \(n\mid a\), the single possible equality \(nm=a\) costs \(O(Q_1Q_2Q_3)\). For every other \(m\) count triples by \(\tau_4(|nm-a|)\), and use the elementary reciprocal-totient bound for the comparator. Removing all \(n\mid a\) costs \(x^{1-\epsilon+o(1)}\), changing a Siegel–Walfisz discrepancy by at most \(2\tau(|a|)\). This is absorbed in the data uniformly since \(P\gg x^\epsilon\). It prevents using a divisor bound at zero even after extending the range of \(m\).

In Lemma 7.3 (1765–1817), the short piece with \(Y'<vk x^{\epsilon'/2}\) costs \(O(x^{3\epsilon'/4})\). Otherwise divide the residue and modulus by \(g=(vc-a,vk)\). The new length is at least \((vk/g)x^{\epsilon'/2}\) and at most \(x^2\), while the upper endpoint is at most \(2x^4\). These give both inequalities for (7.2) with \(\beta=\epsilon'/9\). A possible closed endpoint costs one divisor bound. Cauchy gives (7.3) and (7.13).

The following elementary substitute allows the exponent of \(L\) to depend on the fixed \(\epsilon'\), sufficient here. For \(j=|vm-a|>0\) split its primes with multiplicity at \(x^{\epsilon'/4}\). There are \(O_{\epsilon'}(1)\) larger primes. Pack the smaller ones greedily into products at most \(x^{\epsilon'/2}\), so all finished groups except possibly the last exceed \(x^{\epsilon'/4}\). There are \(O_{\epsilon'}(1)\) groups since \(j\le2x^4\). By submultiplicativity, choosing a group of largest divisor count gives
\[
 \tau(j)^C\ll_{C,\epsilon'}\sum_{e\mid j,\ e\le x^{\epsilon'/2}}\tau(e)^D
\]
for some fixed \(D\), including \(e=1\). On \(m\equiv c\bmod k\) divisibility by \(e\) costs at most \((Y_0/k)(e,vk)/e+1\), and the first term exceeds 1. Sum by \(d\mid(e,vk)\), \(e=dt\). The cost is
\[
 \ll (Y_0/k)\sum_{d\mid vk}\tau(d)^D
                  \sum_{t\le x^{\epsilon'/2}}\tau(t)^D/t
 \ll (Y_0/k)\tau(vk)^{D+1}L^{O_D(1)}.
\]
This substitution does not claim the \(\epsilon'\)-independent exponent in the original Lemma 7.3.

The Rankin factor in Lemma 7.6 is \(y_x^{-1/\log z_x}=\exp(-(\log\log x)^2)\), enough to pay all fixed log powers from bounding \(\Delta(q)\) and the other factors. The assignment after dyadic splitting is
\[
 Q=Q_1,\quad R=Q_3/(2Y_3),\quad S=Q_2/(2Y_2),\quad Y=Y_2Y_3,\qquad
 QYRS=Q_1Q_2Q_3/4.
\]
Thus (7.6)–(7.9) hold. The upper cutoffs \(d_i\le y_x\) stay in the weights. The \(O(L^2)\) pairs of blocks are covered by the stated extra log powers.

Maynard's variance lemma applies with \(B_0=\max(C_\flat,2)\) and \(8QY\le P x^{-\epsilon/2}\), which also gives strict inequality at its cutoff for large \(x\). To verify uniformity even for data specified at a single scale, use character orthogonality to write \(V(\ell)\) as the nonprincipal square sum divided by \(\phi(\ell)\). With \(\ell=ru\) and conductor \(r>1\), the primitive sums have coefficients \(\alpha_n1_{(n,u)=1}\). For \(r\le T=(\log P)^D\) the stated assumption bounds each by \(O_A(rP\tau(u)^{C_\flat}(\log P)^{-A})\), since the primitive character annihilates the mean. Summing costs at most \(P^2 T^3(\log P)^{O_{C_\flat}(1)-2A}\). For \(r>T\) use the multiplicative large sieve at fixed \(u\) in dyadic blocks, using \(\phi(ru)\ge\phi(r)\phi(u)\). The total for \(\ell\le U\) is
\[
 \ll P\sum_{u\le U}\frac1{\phi(u)}(U/u+P/T)
 \ll PU+P^2(\log P)^2/T.
\]
Take \(D\) large, then \(A\) large. To restore \(\tau(\ell)^2\), apply Cauchy to the unweighted sum and the sum weighted by \(\tau(\ell)^4\), bounding the latter by \(P^2(\log P)^{O(1)}\) via \(V(\ell)\ll P^2/\ell\) for \(\ell\le P\). This proves the needed strength with constants depending only on the prescribed data and fixed exponents.

## 3. Dispersion and the phase

Use \(d=d_2d_3,\ \ell=qd,\ \rho_i=r_i s_i\) and \(z_x=x^{1/(\log\log x)^3}\). Cauchy costs \(54QYM\) in (7.10). The target scale for the three expanded terms is \(MP^2/(QY)\). The coefficients on the second copy of the expansion are conjugated.

* In \(\mathcal X_1\), Möbius inversion in \(m\) contributes total endpoint error \(x^{o(1)}P^2/(QY)\). Replacing the rough factors in the totients and the \(n\)-sums costs a relative \(L^{O(1)}/z_x\) on the target scale. In \(\mathcal X_2\) dropping \((m,\rho_2)=1\) costs two reciprocal powers of each \(p>z_x\), one from \(\sum_{p\mid\rho_2}1/\rho_2\) and the other from (7.3) on \(u=mn_1\) divisible by \(p\). Here \(p\le16RS\le x^{1-\epsilon}\) and \(u\ne a\). With this condition removed, \(\ell\rho_1 x^\epsilon < M\) permits only the zero frequency up to the Poisson tail. Thus both terms have the same main term at the error in Lemma 7.8.
* In \(\mathcal X_3\) the exact diagonal costs \(MP L^{O(1)}\) by (7.3). For \(n_1\ne n_2\), the congruences force \(\ell\mid n_1-n_2\). The interval in (7.13) admits \(t\ell\) with \(t=1\) or \(p\le16RS\) by (7.9). The three exclusions of Lemma 7.9(c) each give a factor \(p^{-2}\). For \(p\mid(n_1,n_2)\), one gains on \(n_1\) and on the nonzero difference. For \(p\mid(\rho_1,\rho_2)\), \(p\nmid\ell\), one gains on \(m\) modulo \(p\ell\) and on the difference since \(p\nmid a\). For \(p\mid(\rho_2,\ell)\), the congruence is modulo a multiple of \(p\ell\) even if \(\ell\) contains a power of \(p\). This gains on \(m\) and on summing \(\ell\) over multiples of \(p\). The short nonzero differences cost \(L^{-C_0}\) times the usual log loss by counting nonzero multiples of \(\ell\).
* On the surviving tuples the CRT modulus is \(\ell\rho_1\rho_2\). The congruence modulo \(\ell\) is already common to the two rows, and \((\rho_2,\ell\rho_1)=1\). No coprimality of \(\rho_1\) and \(\ell\) is used. The cutoff \(H=2^{11}QYR^2S^2 x^{\epsilon_1}/M\), \(\epsilon_1=\epsilon/100\), dominates the necessary Poisson cutoff. Restoring pairs in the zero frequency uses the weight \(1/(\ell\rho_1\rho_2)\). The relative cost is \(O(QY/P+L/z_x+L^{-C_0})\) by the counts in lines 2440–2449. The remaining sum of squared class sums is \(|A(\ell)|^2/\phi(\ell)+V(\ell)\). Multiplicity at fixed \(\ell\) is at most \(\tau_3(\ell)\le\tau(\ell)^2\), and \(\sum_\rho 1/\rho\le16\), giving precisely the variance bound of Lemma 7.10.

For (7.16) put \(f=(n_1-n_2)/\ell\) and let \(w\) invert \(n_2\ell\rho_1\) modulo \(n_1\rho_2\). Reciprocity on the first CRT term and reduction of the second yield
\[
 \Theta\equiv \frac{a}{\ell\rho_1\rho_2 n_1}
       +\frac{a(n_1-n_2)w}{n_1\rho_2}
 \equiv \frac{a}{\ell\rho_1\rho_2 n_1}
       +\frac{af\overline{n_2\rho_1}}{n_1\rho_2}\pmod 1.
\]
In particular the second sign is positive. For a positive frequency the continuous factor from the first term has argument \(t a/(Mn_1)\) with \(t=hM/(\ell\rho_1\rho_2)\le2^{11}x^{\epsilon_1}\). Every mixed Euler derivative in the seven variables costs at most seven factors of \(O((1+x^{\epsilon_1})(1+L^B))\) in total. This gives \(x^{8\epsilon_1}/(QR^2S^2)\) for the weight in (7.18), times \(O(L)\) after partial summation. The arithmetic restrictions stay inside the partial sums. This is where the cap \(xL^B\) on \(|a|\) matters.

## 4. The last Cauchy step and losses

Assume \(H\ge1\), since otherwise the error vanishes. Write \(F=P/(QY)\). By (7.6),
\[
 H/S\le 2^{11}Yx^{\epsilon_1-9\epsilon},\qquad
 4FH/S\le 2^{13}x^{\epsilon_1-8\epsilon}.
\]
Thus \(1\le H\le S,\ F\ge1,\ W=4FHS\le S^2\). Here \(W\) is the range in Lemma 7.13.

At fixed \(\delta\) the sextuple of lines 2916–2929 determines \(q\), and leaves precisely \((s_1,c)=1\) within the truncated support of \(\lambda_\delta\), where \(b=n_2 r_1,\ c=n_1r_2s_2\). The listed conditions give \((b,c)=1\). The number of sextuples is at most \(x^{o(1)}P^2R^2S/Y\) by \(d\mid n_1-n_2\ne0\) and the divisor bound for \(f\). Their multiplicity at \((f,b,c)\) is at most \(\tau(b)\tau_3(c)\). This justifies (7.20) because both smooth majorants are nonnegative and both \(b,c\) are rough initially. In particular \((b,p_0)=(c,p_1)=1\) can be retained. The coefficient of \(s_1\) is independent of the sextuple once \(\delta\) is fixed. A general joint weight on all three modulus variables would not permit that step.

Opening the square gives \(y=f(hs'-h's)\), \(z=ss'\), with denominator \(c\) and inverse of \(zb\). The zero determinant has \(x^{o(1)}HS\) representations by counting divisors of the common product \(hs'=h's\), giving \(x^{o(1)}FHP^2R^2S^2\) before the sextuple factor. The two signs of \(y\) are handled separately. The support \(S^2<z\le16S^2\) requires only constantly many dyadic ranges.

For Lemma 7.14, fixed \(z,w\ne0\) admits \(O(\tau(z)\tau(w))\) choices of \(s,s',f,k\) with \(|fk|=w\). Given \(k\), at most \(2F(u,k)/u\) choices of \(f\) satisfy \(u\mid fk\). At fixed \(s,s'\) a representation of \(k\) has at most \(1+2H(s,s')/S\) companions. For \(j\mid u\), nonzero \(k\) divisible by \(j\) gives \(O((HS)^{2+\eta}/j)\) quadruples by choosing \(k,h,s'\) and factoring \(hs'-k\). For the term with gcd \(g\), divide \(s,s'\) by \(g\) and replace \(j\) by \(j/(j,g)\), gaining \((j,g)/g^2\) in this count. Thus the additional term is
\[
 \ll_\eta H^3 S (HS)^\eta j^{-1}\tau(j)(1+\log(4S)).
\]
To read (7.14) and Lemma 7.14 literally, start all divisor bounds with a smaller \(\eta\), for example \(\delta'/10\). Absorb the logarithm, the first Cauchy multiplicity, and \(\sum_{j\mid u}\tau(j)=\tau_3(u)\ll_\eta u^\eta\) in the final exponent \(\delta'\). This removes the apparent repeated use of the same exponent on pp. 28–29.

Now \(\delta'=\epsilon_1/8\) suffices since \(FHSu\le S^4\le x^4\) for \(u\le W\) and large \(x\). The contracted norm is at most \(x^{\epsilon_1} F(HS)^2/u\), with
\[
 F(HS)^2=2^{22}P QY R^4 S^6 M^{-2}x^{2\epsilon_1}.
\]
The sum over \(u\mid a^\infty\) costs \(\prod_{p\mid a}(1-p^{-25/32})^{-1}=x^{o(1)}\), since its logarithm is \(O((1+\log |a|)^{7/32})\) by ordering the primes. The loss of Lemma 7.13 with \(\epsilon_2=\epsilon/1000\) is at most \(x^{\epsilon/100}\), using \(B\ll PR,\ C\ll PRS,\ Z\ll S^2,\ W\le S^2,\ PRS\ll x,\ S\le x\).

In the four factors of its squared bound substitute \(W=2^{13}PR^2S^3 x^{\epsilon_1}/M\). In order they are
\[
 \ll P^2R^2S^5,\qquad
 \ll (|a|/x)P^2R^2S^5x^{\epsilon_1},\qquad
 \ll P^3R^3S^4,\qquad
 \ll P^3R^4S^5x^{\epsilon_1}/M .
\]
This reproduces (7.21) including \(x^{4\epsilon_1+o(1)}\). A direct normalization checks the margin. Divide \(|E'|^2\) by \(P^4R^4S^4\). The diagonal is at most
\[
 x^{o(1)} FH/(YS)\ll x^{-8\epsilon+\epsilon_1+o(1)}.
\]
The square of the normalized off-diagonal upper bound is at most
\[
 \frac{x^{6\epsilon_1+o(1)}}{x^2Y}
 \left[ |a|^{7/32}(1+|a|/x)PQR^2S^5
       +P^2QR^3S^4(1+RS/M)\right]
 \ll x^{-15\epsilon+6\epsilon_1+o(1)}
\]
by (7.6), \(Y\ge1/4\) and \(RS/M\le8x^{-9\epsilon}\). Hence (7.19) has spare power. Using only its stated saving, (7.18) leaves \(x^{-\epsilon/2+8\epsilon_1}O(L)\le x^{-\epsilon/3}\). Conjugation covers negative frequencies. The sum over \(\delta\) costs \(\sum 1/d\le9\), and \(Y\le y_x^2=x^{o(1)}\) allows the claimed \(P^2x^{-\epsilon/4}/(QY)\) for \(|\mathcal E|\).

Finally K5 lines 2493–2505 choose \(C_0=C+2A+3,\ A_1=2A+4\). Multiplication by \(54QYM\) and the square root restore \(x/L^A\). This is a uniform signed estimate for the specified product weights and a single shift at a time. It does not assert a sum of absolute discrepancies over arbitrary moduli or a two-prime representation theorem.
