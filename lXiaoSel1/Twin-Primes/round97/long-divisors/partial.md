# LD42 · Reprice only the nonsingleton residual of a two-prime divisor

**Scope.** This is a change to the paid majorant, not a smaller bound on the entire positive part in LD41 (1). We retain the two shifted signs separately, the genuine prime output, and the low 2/3-factor observable. The only new estimate concerns an unused part of the quotient with **three** prime factors. In particular, one cannot use the old undivided four-prime slack as well as this change.

## 1. Retained payments

As in [LD41](child.md), put \(W=X/p,\ x=\log_Xp,\ i=\lfloor1000x\rfloor,\ H=\mathfrak S_2 X/\log^2 X,\ \sigma_p=1/((p-1)(1-x))\), with p prime. Write
\[
 [f]_p=H^{-1}\sum_{W<m\le2W}1_{\mathbb P}(pm+h) f(m),\quad
 F(m)=\sum_{d\mid m}\mu(d)G(\log_m d),\qquad G(u)=(1-2u)_+^2,\quad F_\pm=(\pm F)_+ .
\]
For \(52\le i\le142\), let \(V=\max(7,\lceil1000/i\rceil-1), Y=W^{1/V}\), so \(7\le V\le19\). If \(m=qrs\) for primes \(q<r<s,\ s>\sqrt m\), write \(y=\log_m q,\ z=\log_m r\), and set
\[
 R_i(y,z)=.19(1-y)\,1_{\{i<132,\ y\le.154,\ z\ge.17(1-y)\}},\qquad
 Z_i(m)=\min\{ G(y+z),\ 8y(z-R_i(y,z))_+\}.
 \tag{1}
\]
Elsewhere, including other i, set \(Z_i=0\). The retained test is \(F_i^\flat=F_+-Z_i\ge0\), since \(F(m)=8yz\) in (1). Both prime and semiprime quotients are **unchanged**. With \(C_i\) as given in millionths by [partial42.py](partial42.py) --prices, the claim is
\[
 \sum_{.013\le x\le1/7}
 \left([1_{P^-(m)>p}F_i^\flat(m)]_p-C_i\sigma_p\right)_+=o(1).
 \tag{2}
\]
Again the sum is over p and it is the positive part of the **aggregate** excess at that p. On the new branch the proved support is actually \(P^-(m)>Y\), not just \(P^-(m)>p\). All previous price options remain available by nonnegativity and domination by the old test.

Here is the reason for the reserve in (1). In [R97-L2](../literature/hinge.md) and [R97-L3](../literature/reverse.md), a mark followed by a **forced semiprime** has a quotient \(qk\), now writing q for the singleton and k for that semiprime in either order of the two marks. On all such receipts the row exponent x is below .132 (for a forward-only mark \(x<.125\)), the standalone q is the least factor of the quotient, \(y\le.153+o(1)\), and \(z\ge a(1-y)+o(1)\) with \(.17\le a\le.19\). Whenever (1) applies, ignoring null faces, \(F_i^\flat\ge8ya(1-y)\); otherwise use the unchanged estimate of L3 §2. This is the full **required** lower amount, not necessarily the old \(F_+\). The outward or reverse price on a forced prime cofactor uses a semiprime quotient and is unchanged. Thus L2–3 may be recomputed from (2) on their original supports provided the minima and multipliers are recomputed too. This argument does not license an arbitrary use of (2) on a positive quotient term that has been removed.

## 2. Subtract at the level of the test, before applying any upper costs

Only change the terms \(d=qr,\ q<r\) in the signed expansion. In a fixed box of the two exponents below \(y+z<1/2\), let \(0\le\theta\le1\) be a constant with
\[
                  \theta G(y+z)\le 8y(z-R_i(y,z))_+ .
 \tag{3}
\]
In all estimates for composite m, take \(y=\log_m q,\ z=\log_m r\); the limiting mesh uses \(\log_W\) instead, at a uniform \(O(1/\log X)\) displacement. On \(P^-(m)>Y\), decompose \(F_+=F+F_-\) and retain the full previous negative-part cost. In the sum for F replace the positive term \(G(y+z)\), when \(m=qrk\), by
\[
               (1-\theta)G(y+z)+\theta G(y+z)\,1_{\Omega(k)\ge2}.
 \tag{4}
\]
Leave \(\theta=0\) outside chosen boxes. This gives a pointwise **upper** function for \(F_i^\flat\) on squarefree rows: a loss occurs only if k is prime, then \(k>\sqrt m\) and the pair is unique. Its loss is at most (1). When multiple pairs are possible on an m with at least four factors, the sum in (4) has not lost anything. Repeated factors on the fixed rough ranges are negligible by direct square counting, as in LD41. In particular this operation is not the subtraction of a prime upper estimate from another upper estimate.

Use the same units \(\sigma_p V/\phi(qr)\) as in LD41 §2, with all statements summed over the fixed boxes against \(0\le b_p\le1\). The first term of (4) uses the former choices, reduced by \(1-\theta\). For the second use the nonnegative ordinary product only over \(k\) with at least two prime factors, all above Y. Its upper multiplier without the factor \(\theta G\) is
\[
 K\big\{\omega(T)-1/T\big\}\ \le\ 1.836-\frac{K}{T},\qquad
 T=V(1-y-z)\ge 7/2,\quad K=3.24331.
 \tag{5}
\]
To see this, use the same compact true-product transfer as [R96-L5](../../round96/literature/directional.md) for a two-prime d. The smaller of q and r is a genuine rough SW prime with X-exponent between \(.857/19-o(1)\) and \(1/4+o(1)\); the selector remains on p in the complementary bounded-multiplicity product. Split k into its finitely many compact prime-product shapes, using increasing order within k, without any ordering relative to q and r. Thus a row having several nominated pairs is legitimately counted with every such pair. PNT and Mertens give the ordinary density of \(P^-(k)>Y\) as \(\omega(T)/\log Y\), and the **ordinary** prime component is \(1/(T\log Y)\). Transfer only the nonnegative difference by K, giving (5) after using \(1/\log Y=V/((1-x)\log X)\) and replacing prime denominators by their totients. As before, \(\omega(T)\le.566\) at \(T\ge3\). This also explains why the primitive B32 observation of a fixed **true** prime count in the p row is not being spent twice. Fixed cut faces and ties in (1)–(5) can be exhausted by their vanishing ordinary neighborhoods with this same positive product transfer. In particular at \(z=.17(1-y)\) the limiting discontinuity causes no difficulty. This verifies (2) using the integrated weights of LD40 and the unchanged atom and singleton terms of LD41.

## 3. Directed cells and new comparison

In [Partial42.cs](Partial42.cs) take precisely the LD40 grid for \(j=2,\ R=200,\ S=10000,\ A=10^{12}\). Put \(g=VR,\ b_1\le b_0,\ k=b_1+b_0,\ h'=g-2k\ge4\) on the cell
\[
       gy\in[b_1,b_1+1],\qquad gz\in[b_0,b_0+1],\qquad R\le b_1.
\]
Declare \(e=100b_0\) if \(i\ge132\), or \(1000b_1\ge154g\), or \(100(b_0+1)<17(g-b_1-1)\). In these cases the reserve vanishes except possibly on a null face. Otherwise set \(e=(100b_0-19(g-b_1))_+\). Then
\[
 \theta=\frac1S\min\left(S,\left\lfloor\frac{8Sb_1e}{100(h')^2}\right\rfloor\right)
\]
satisfies (3), since \(G(y+z)\le(h'/g)^2\). A lower numerator for 2 minus the new upper price in (5) is
\[
              w=.164A+\left\lfloor\frac{3.24331 A R}{g-k}\right\rfloor .
\]
Here \(T\le(g-k)/R\); this uses the lower corner of both exponents for the right-hand bound on T.

Let \(L\) be the LD40 **lower** numerator for the packed \(2-\mathcal C\), and \(P\) the former **upper** numerator of the fallback score. Write \(M=\max(L,P)\). Use the following improvement numerator over the fallback:
\[
                    M-P+\left\lfloor\theta(w-M)_+\right\rfloor .
 \tag{6}
\]
Indeed, if the actual fallback score is \(s\le P\), this is a lower bound on
\[
        (1-\theta)\max(L,s)+\theta\max(L,s,w)-s,
\]
which is nonincreasing in s. The fallback still applies to the composite-only term by positivity, as does the packed upper price. This permits the maxima **before** integrating on the cell and does not let \(P\) itself stand for an attained lower estimate. The further multipliers are unchanged: the LD40 harmonic lower mass \(4/((2b_0+1)(2b_1+1))\), halved for a tie, and the minimum quadratic factor \((h'-4)^2/g^2\). The resulting numerator, rounded downward before applying the quadratic factor, is divided by \(V R^2 A\).

Here \(g\le3800,\ b_0\le1900,\ e\le190000\); both new ratios and the numerator products with S are within signed 64 bits. The checked x64 computation retains the LD40 decimal accumulator. The 91 rows in [partial42.txt](partial42.txt) replace **only** those of order \(j=2\); all other rows are taken from LD40 then LD41. The earlier alternative prices in LD39 and before still cover our retained nonnegative test. Run python -B partial42.py --replay (on the same Windows setup) to rebuild the C# stage and repeat the B32 calculation; omit --replay to use the stored integers. There were 12,675,000 pair cells, with 5,016,769 strict improvements of (6) before the harmonic rounding in M. The preliminary trial surplus42.py used the entire replacement only at \(y>.154\); it is not a separate deduction.

## 4. Output with the four B32 multipliers

In the notation of [B32 (6)](../../community/batch32/descent.md), keep the same two pair-only addenda \(E_X,Q_X\) and the same four choices \(0,.54,.55,.56\). U counts the **original** normalized F on squarefree n with \(1/V_0<x=\log_X P^-(n)\le1/7,\ \Omega(n)=2,3\), and true prime \(n+h\). On these rows \(m=n/p\) has one or two prime factors and (1) never takes anything. Thus one may replace the quotient charge by the bound on \(F_i^\flat\); no other change is made to the Abel comparison. The limsup upper receipts for \(U+E_X+Q_X\) in units \(10^{-10}\) are:

| \(V_0\) | M | I | II |
|---:|---:|---:|---:|
|75|19193014380|19178909086|19137735456|
|60|18670736037|18656968487|18616207400|
|55|18436382888|18422888959|18382545699|
|50|18150292338|18137210755|18097632106|
|45|17805165190|17792688055|17754364463|
|40|17371240337|17359657050|17323248605|

At \(V_0=75\) M therefore changes from 1.9228190668 to 1.9193014380. M uses the same paper inputs as LD41; I,II additionally require the respective Li preprint inputs. This is a true low-band upper estimate, not an estimate for the separate signed gates on all remaining rows. It is still insufficient for a positive twin-prime lower bound.
