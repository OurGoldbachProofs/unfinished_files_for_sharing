# Test at \(3/7\) by a second Cauchy inequality and a mixed-cusp singleton estimate

12 December 2026. **Proposal for independent work, not a theorem.** Take \(A=N=2x\), bilinear lengths \(P=x^{3/7}, M=x/P\), \(n\asymp P,m\asymp M\), moduli \(qs\) with \(Q=x^{.35122}\), \(s\) a prime of size \(T=x^{.14901}\), \(q\asymp Q\). Use the true endpoints of the original prime bands in nearby applications. The array on \(n\) should be an SW convolution of primes all at least \(x^{.085}\). The desired sum has independent bounded arrays on \(q,s,n,m\), \((qs,A)=1\), and the genuine discrepancy of \(mn\equiv A\bmod qs\). Seek arbitrary logarithmic savings. Exponents are illustrative for narrow dyads.

## 1. Sources and first dispersion

* [Runbo Li 2611.29075v2 §11, Theorem 11.1, (70)–(72), Proposition 11.2, (77)–(84)](https://arxiv.org/pdf/2611.29075v2#page=25), local text lines 3472–3990. Use \(\kappa=1,\ R=1,\ S=T\) in his notation. His theorem is for a **fixed** residue. In particular the small phase discarded at lines 3618–3638 is not negligible here. His CRT formula is Lemma 3.2 lines 678–703. For comparison see [K5 §7](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) text lines 1699–1710 and 1968–1979.
* [Kenrui Lin, §4 (Sp.1)–(Sp.15)](https://zenodo.org/records/24635812/files/SpectralFiveElevenths_UnconditionalTruncatedGoldbach.pdf#page=14), text lines 835–903, 1320–1500. His statement is same-cusp. Here we need a pair of cusps at a squarefree level, with the Fourier coefficient at the Atkin–Lehner cusp. Check [Pascadi 2404.04239v3](https://arxiv.org/pdf/2404.04239v3), Lemmas G and H, and Kıral–Young's exact mixed-cusp formula. See §3 below.

Take a **fixed** prime \(e\asymp E=x^{.010}\), coprime to \(A\). Instead of averaging over such primes as Li does, first subtract
\[
  1_{mn\equiv A\bmod q}/s
\]
from the incidence at \(qs\). More precisely on the unit support in \(n\), the centered progression is
\(1_{mn\equiv A\bmod qs}-1_{mn\equiv A\bmod q}/s\).
The part \(1_{mn\equiv A\bmod q}/s\) against the local main term reduces to the standard bilinear large sieve at \(Q<P\), after errors of relative size \(1/T\). Original \(q\) is a product of the other two primes, coprime to \(s\). Dropping all \(n\) dividing \(A\) before enlarging the \(m\)-support avoids \(mn=A\). Impose \((n,s)=1\) within the \(s\) array on expansion. Check the errors and the large sieve separately.

Split \(n\) into classes modulo \(e\) and use Cauchy in \((q,m,n\bmod e)\), paying \(O(QME)\) in the square. Extend the \(q,m\) sums smoothly, retaining \((q,A)=1\). The target second moment is \(MP^2/(QE)\) with log savings. Necessarily \(n_1\equiv n_2\bmod qe\) if \((q,e)=1\). Preserve this condition when extending \(q\), legitimate on the original support. For \(n_1=n_2\) bound \(\sum_{s\mid mn-A}1\) by the divisor function, then sum \(m\) in its class modulo \(q\). This costs \(MP x^{o(1)}\), smaller by \(QE/P\). Otherwise \(n_1,n_2\) are coprime since each prime factor exceeds \(P/(QE)\) and both are units mod \(qe\). For \(s_1=s_2\) and distinct \(n_1,n_2\) the double incidence is impossible since \(qes_1>P\). The other centered terms cost \(O(1/T)\) relatively on this diagonal. For \(s_1\ne s_2\) the zero frequency cancels exactly by CRT, including when \(q\) shares factors with \(s_i\). The single-incidence frequencies are negligible since \(QT<M\).

## 2. Second Cauchy and Poisson

Put \(f=(n_1-n_2)/(qe)\), \(F\asymp P/(QE)\), \(H=x^{o(1)}QT^2/M\). With the prefactor \(M/(QT^2)\), Li's CRT phase is
\[
 e\left(\frac{A h e f\,\overline{n_2s_1}}{n_1s_2}\right)
 e\left(\frac{A h}{q s_1s_2 n_1}\right),\qquad 1\le |h|\le H.
\]
Separate the smooth multipliers including the last phase in the original scales \(q,n_1,s_1,s_2,h\), at subpower cost. The \(q\)-weight and all conditions on \(q=(n_1-n_2)/(ef)\) stay outside the \(h,s_1\) sum. Use Cauchy over \(n_1,n_2,f,s_2\), of total cardinality \(\ll P^2T x^{o(1)}/E\) by divisor counting. Enlarge the nonnegative square over \(n_1,n_2\) smoothly, retaining \(n_1\equiv n_2\bmod e\), coprimalities and \(1\le|f|\le F\). Target
\[
                   Z\ll P^2 T^3 E^{-1}x^{-\eta}
\]
for the square before square root. This is Li's (82) with \(D=1,\ P_{\rm Li}=T\). For \(s=s_2,\ r=s_1s_1',\ \Delta=h s_1'-h's_1\) the phase after expansion is
\(e(Aef\Delta\overline{r n_2}/(n_1s))\).
The zero terms cost \(\ll T^2 H F P^2/E\), relatively \(P^2T/(xE)<x^{-.0038}\). Coprimality after expansion is \((rn_2,sn_1)=1\).

Put \(c=n_1s\). Poisson in \(n_2\equiv n_1\bmod e\) gives prefactor \(P/(ec)\), Fourier length \(L_0\asymp ET\), and
\[
 e_e(k\bar s)\ S(A f\Delta\bar r,k;c), \qquad (e,c)=1 .
\]
Indeed the complete sum before changing variables is \(S(Aef\Delta\bar r,k\bar e;c)\) up to interchange of its entries. The additive phase comes from \(e_e(k n_1\bar c)\). The restriction \((n_1,e)=1\) can be imposed by subtracting the subfamily of \(c\) divisible by \(se\) from that divisible by \(s\), with \((c,r)=1\). The extra level is squarefree when \(r\) is. Frequencies \(k=0\) require a Ramanujan-sum calculation.

## 3. The spectral target and budget

Assume first \(s_1\ne s_1'\), so \(r\asymp T^2\) is squarefree. Use \(u=s\) or \(se\), \(C=PT\). For each fixed \(r,s\) and a dyadic block \(n=|f\Delta|\asymp V\le V_0\asymp FHT,\ |k|\asymp L\le L_0\) test
\[
 \left|\sum_{n,k}a_n b_k
    \sum_{u\mid c,\ (c,r)=1} W(n/V,k/L,c/C) S(A n\bar r,\pm k;c)\right|
 \ll x^{o(1)} C\sqrt r\,\|a\|_2\sqrt L
 \left(1+\frac{\sqrt A}{ru}\right)^{1/2}
 \left(1+\frac{VL}{ru}\right)^{1/2}
 \left(1+\frac{C^2r}{A VL}\right)^{7/64}.                    \tag{M}
\]
All weights are smooth at scale except the sequences, \(|b_k|\le1\), and \(A V_0 L_0\asymp C^2r\) up to a subpower. The mixed-cusp modulus should be \(c\sqrt r\) for \(\Gamma_0(ru)\) and cusps \(\infty,1/u\). The main open check is whether Lin's same-cusp proof extends with the same losses to this pair, especially oldforms, Eisenstein series and any additive phase depending on \(c\). At squarefree level the scaling should be an Atkin–Lehner involution. It acts unitarily in each oldspace and preserves the newform there up to sign, so an absolute upper bound on both independent dilation coefficients may suffice.

Set \(a_n\) by collecting \(f,h,h',s_1,s_1'\) at fixed \(r,s\), after sign splitting. Here \(H<T/3\) and the two primes are distinct. Thus \(\Delta\) determines \(h,h'\) at each ordered pair, and \(n\) determines \(f\) up to divisors. Hence
\[
 \sum_{r,s}\|a\|_2^2 \ll x^{o(1)} T^3\min(FH^2,V).
\]
Apply (M), multiply by the Poisson prefactor and sum \(r,s\) by Cauchy. The **squared** ratio to the target for \(Z\) is bounded up to small powers by
\[
 \frac{T^3 E F H^2}{P^2}
 \left(1+\frac{\sqrt A}{T^3}\right)
 \left(1+\frac{V_0 L_0}{T^3}\right)
 (T/H)^{7/32}.
\]
Here the last factor bounds the worst exceptional loss at \(V=FH^2\) using the minimum in the norm estimate. The power of \(L\) after the loss is positive. The four exponents are approximately \(-.177,\ .053,\ .0062,\ .0156\), leaving ample room. For \(s_1=s_1'\) simplify to \(r=s_1,\ \Delta=h-h'\) and coefficient multiplicity \(H\). The level drops one \(T\), \(V_0\) drops one \(T\), there are only \(O(T^2)\) choices of \(r,s\), and the total norm square is \(O(x^{o(1)}T^2 FH^3)\). Recheck this and the frequency zero separately.

The main tests are therefore the mixed-cusp estimate (M), and the independent proof of the two elementary dispersion steps with the \(q\)-centered main term. The latter bypasses uniformity in Li's fixed-residue theorem. A conclusion for \(P\) near \(x^{3/7}\) still needs a separate combinatorial transfer to the remaining prime-factor configurations.
