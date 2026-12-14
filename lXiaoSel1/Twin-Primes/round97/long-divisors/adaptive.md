# LD40 · Cover the medium axis, not one universal partition

Internal paper argument, \(h=\pm2\) separately. [LD39](../../round96/long-divisors/labels.md) supplies the short signed receipt, the p selection and distribution inputs. [B32](../../community/batch32/descent.md) supplies the transfer to the actual weighted two- and three-prime statistic U. M is the Maynard route without Li. I, II additionally use their separate preprint inputs exactly as in [R96-L4](../../round96/literature/right-min.md). These are upper bounds on composite contributions. There is no lower bound for twin primes.

## 1. Quotient and result

Use \(n=pm,\ X<n\le2X,\ H=\mathfrak S_2 X/\log^2X,\ \mathfrak S_2=2\prod_{q>2\ {\rm prime}}(1-(q-1)^{-2})\), p prime, \(x=\log_X p,\ i=\lfloor1000x\rfloor\),
\[
 [f]_p=H^{-1}\sum_{X<pm\le2X} 1_{\mathbb P}(pm+h)f(m),\qquad
 F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2,\quad
 \sigma_p=1/((p-1)(1-x)).
\]
With \(10^6 C_i\) given by [adaptive40.py](adaptive40.py) --prices,
\[
 \sum_{.013\le x<.137}
   \left([1_{P^-(m)>p}\max(F(m),0)]_p-C_i\sigma_p\right)_+=o(1).
 \tag{1}
\]
The following are upper bounds for \(\limsup(U_{1/V_0}+E_X+Q_X)\) in B32 (6), **including** both nonnegative rebates, in units \(10^{-10}\). Here U uses F on n (not m) restricted to squarefree products of two or three primes with least exponent \(1/V_0<\log_X P^-(n)\le1/7\) and true prime \(n+h\). These are replacements, not increments on top of LD39. The M bound at \(V_0=75\) was 1.9800215856.

| \(V_0\) | M | I | II |
|---:|---:|---:|---:|
|75|19309462683|19295122659|19252877502|
|60|18787184340|18773182060|18731349447|
|55|18552831190|18539102532|18497687746|
|50|18266740641|18253424328|18212774152|
|45|17921613492|17908901628|17869506510|
|40|17487688639|17475870623|17438390652|

We give new options for \(52\le i<137\), retaining all former options. Put
\[
  V=\lceil1000/i\rceil-1\in[7,19],\quad
  a=1/V,\ U=V/2,\ W=X/p,\quad Y=W^a=X^c,\quad c\le x.
\]
Enlarge the support to \(P^-(m)>Y\) **on the positive part** and write \(F_+=F+F_-\) there. The negative allowance from [LD38](../../round96/long-divisors/conditional.md) extends just as in LD39 §2: every charged quotient has at least five primes, so a least free prime has X-exponent between \((1-.137)/19\) and \(1/5+o(1)\), with p selection on the opposite product axis. The direct compact-box domination applies. For smaller V we use, in \(\sigma_p\) units, the following ordinary calculation with \(K=3.24331\):
\[
   N(V)=N(14)+K\big(I_5(14)-I_5(V)\big),\quad 7\le V<14,
 \tag{2}
\]
before numerical error allowances. Indeed \(I_5(V)\) is the integral of \(D_5\le0\) over \(\min x_i>1/V\) in LD38 §2. The remainder of the ordinary negative integral only decreases on restricting to that set. This is subtraction **inside the ordinary integral multiplied by K**, not subtraction of a true upper bound.

## 2. Two interval families for one fixed list of labels

For \(d\mid m,\ \mu(d)\ne0\), write \(u=\log_Yd,\ t=U-u,\ m=dk\). As in LD39 we use \(t\ge0\), weight \(4t^2/V^2\). In a fixed exponent cell the forced labels are p and all prime factors of d. Use upper endpoints for their X-exponents and for c. Denote their total by b (not including the cutoff c). We use the ordinary upper Rosser sieve on k if \(\mu(d)=+1\), lower if \(\mu(d)=-1\), with limiting residual level \(D>0\). In the latter case require \(D>2c\). Adjusting margins as below, the appended list of sieve factors has **every square prefix** at D by descent and the original odd, respectively even, cubics; the first upper entry is at most \(D/3\).

Here is a sufficient packing lemma. It is permissible to reach D if the following closed intervals, using only heights at least \(b+D\), cover \([0,1/3]\). Negative-length intervals are empty. For every partition of the forced labels into three groups of loads \((L,B,R)\), \(L+B+R=b\), offer:

* **Fixed middle.** With \(\theta=\min((1+B)/2,1-3B/2)\), offer height \(\theta\) on
\[
             [L,\ L+\theta-b] .
 \tag{3}
\]
The slot capacities at a design medium exponent v in this interval are \(v,B,\theta-v-B\). The third is \(\ge R\). The two non-middle slots can take the whole suffix by the square tests at D. This includes \(B=0\).
* **Middle with room to cross.** Choose a height T between \(1/2\) and \(5/8\). Write \(Y_0=2T-1,\ Y_1=(2-2T)/3\). Require \(B\le Y_1\) and \(Y_1-Y_0\ge c\), or for an upper suffix only \(Y_1-Y_0\ge\min(c,(T-b)/3)\). Offer height T on
\[
             [L,\ L+\min(T,1-T+B)-b].
 \tag{4}
\]
Start with the indicated three groups. Thus \(L\le v,\ R\le1-T-v,\ B+R\le T-v\). Split the suffix between the first slot and the **combined** last two slots (remaining capacities \(v-L,T-v-B-R\)). They cannot both reject an entry by the square tests. Within the combined slot add entries to B until reaching \(Y_0\) or exhausting the list, putting the rest on R. By the width hypothesis the middle load is at most \(Y_1\). If it has reached \(Y_0\), use that load as Y. Otherwise pad to \(Y=Y_0\), leaving the original R unchanged and hence still within \(T-v-Y_0\). The capacities are \(v,Y,T-v-Y\).

In either family, writing the offered height as T, the two medium-axis tests are \(2T-Y\le1,\ 2T+3Y\le2\). The interval cover is important: no single detached group must work for all v. For each small fixed \(\epsilon>0\), use design \(v=l-\epsilon\) at a true medium axis of exponent \(2\epsilon\le l\le1/3+\epsilon\). Divide entries by \(\alpha=1-100\epsilon\), multiplying the selected capacities back by \(\alpha\), as in [R97-L1 §2](../literature/forced.md); v itself is not divided. Retain compact interiors so forced exponents and actual cutoff after division are within their declared upper bounds and take sieve level a little below \(\alpha D\). In design units the same packing works even at adjoining v endpoints. The actual first reserve is at least \(\epsilon\); tests two and three are bounded by
\[
 1-(1-\alpha)(1-2v)+2\epsilon,\quad
 2-(1-\alpha)(2-2v)+2\epsilon.
\]
This pays the small presieve and dyadic cell losses. The no-medium input is the same CI/HB3 case as LD39, since every height is \(\le5/8\). As in [R27 §3](../../round27/correlation/axis-lower.md), choose placements separately for the terms of the HB3 expansion of the **original prime**, using the sizes of witnessing dyadic tuples. There is no averaging of different main terms: they all estimate the same centered sieve remainder at a **common D**. The order and prefix tests are separated as there; the arbitrary coefficient \(0\le b_p\le1\) follows p in one slot. We do not permit an arbitrary joint coefficient on labels which can split between slots. Fixed label multiplicity, superseding Y by common cell cutoffs from the correct side, dyadic endpoints, thin faces, repetitions and the limit order are as in LD39 §2. In particular \(c\le1/7<.249\) suffices for the unconditional integer bound on discarded strips. This establishes the lemma for the limiting prices on fixed cells.

## 3. A direct signed integral

Use \(\mathcal U,\mathcal L\) for the upper and lower linear sieve functions **including** \(e^{-\gamma}\). They are respectively nonincreasing and nondecreasing and obey
\[
 r\mathcal U(r)=2+\int_2^{r-1}\mathcal L(y)dy,\qquad
 r\mathcal L(r)=\int_1^{r-1}\mathcal U(y)dy
\]
for \(r\ge1\), with inverted integrals set to zero. Extend \(\mathcal L=0\) below 1 and put \(\mathcal C=\min(1.836,\mathcal U)\), extended by 1.836 below 1. For \(d>1\) the harmonic densities for even and odd numbers of prime factors are respectively \(\mathcal L(u)/2,\mathcal U(u)/2\): combine [L5 §3](../../round96/literature/directional.md)'s signed and unsigned densities with its two linear sieve identities. For even non-unit d we may indeed use the 1.836 plateau: use its least prime as the SW input as in L5 §2 and \(K\omega(U+t)\le K\cdot .566<1.836\) since \(U\ge3.5\). Here \(\omega\) is Buchstab's function. At d=1, use the upper price through the **full** residual level \(.6-x\) from [square-cap §§1–2](../../community/batch30/square-cap.md): \(2c,x+c\le4/15\) by direct checks in base(), and the upper cubic support works without restricting to a first formula interval of the sieve function. We use the full delay equations above, not an extrapolation of \(2/r\).

Set \(\xi=(i+1)/1000,\ s_0=V(.6-\xi)/(1-\xi)\),
\(v(t)=\min(2t,t+V(\delta-\xi/2)/(1-\xi))\) with precisely the levels of LD39 (using BV, \(\delta=0\), in II also at \(i\ge130\)). The placement checks apply verbatim for every selected cell, see level(). There is no atom restriction \(U+D>6\) for this direct calculation. We start with
\[
 C^{(0)}=N(V)+V\mathcal U(s_0)
 +\frac2V\int_1^U t^2\{\mathcal L(u)\mathcal C(v(t))-
                 \mathcal U(u)\mathcal L(v(t))\}\,du .
 \tag{5}
\]
The common progression units are \(\sigma_p V/\phi(d)\); thus (5) follows directly from the two densities, with no Dickman truncation or triangle inequality on the signed model. All current v choices are uniform lower endpoints for the ratio, up to arbitrarily small losses. Formula (5) is an upper allowance, not an asymptotic.

On sorted cells of dimension \(1\le j\le5\) let \(s=D/c\) be supplied by §2, using the upper cutoff c in the box. Use \(H_+=2-\mathcal C,\ H_-=\mathcal L\). Subtract the directed lower sum for
\[
 \frac4V\int_{u_1\ge\cdots\ge u_j\ge1,\ \sum u_i\le U}
     t^2 (H_{(-1)^j}(s)-H_{(-1)^j}(v(t)))_+
          \prod_i\frac{du_i}{u_i}.
 \tag{6}
\]
We only change the side assigned on that particular box before integrating (5). On odd j a gain needs \(s>2\), as required. No estimate is subtracted from another estimate of the same integral. The positive-excess selector gives (1).

## 4. Finite checks and the coverage algorithm

Run python -B adaptive40.py here, optionally --replay to regenerate [try40.txt](try40.txt) from [Adaptive40.cs](Adaptive40.cs), .NET x64 with checked integers; --short omits just the final B32 step. The last triple on the reused descent() lines is now LD40. The new kernel counts 18,190,617 tested boxes and 11,423,041 with positive directed M credit.

* For (2), signed() uses [LD33](../../round95/long-divisors/truncate.md) (2)–(3) and its full 140-term half-grid after the constant on **both** factors, with beta parameter 0. Omit any cell where the reversed factor is zero throughout the interior. The coefficients have the original uniform \(10^{-24}\) absolute series error, no short reversed series is used, and the beta integrals now use common denominator \(283!\). As in LD33 each pointwise product error is below \(3\cdot10^{-12}\); four integrals of length at most seven times fourteen still allow \(10^{-6}\) per signed integral. Add \(2\cdot10^{-6}\) before multiplying by K. The upward \(10^{12}\)-units of (2), in V order from 7 to 13, are 12085243950, 26005008474, 43765550196, 62983281425, 82256142547, 100855730777, 118441457920.
* For (5) the ratio mesh is \(1/S,\ S=10000\) with values through 12 and scale \(A=10^{12}\). Integrate the two delay equations using left and right rectangles with opposite directions by monotonicity, dividing out the argument by floor and ceiling. All arguments here are covered: \(U\le9.5\), \(s_0<12\). On each u cell take t, \(\mathcal L(u)\) at maximum values and v at minimum for the positive term, t and \(\mathcal U(u)\) at minimum and v at minimum for the subtracted term. The argument \(v(0)\) or smaller-than-one values use the extensions above.
* The mesh denominators R for (6) are 3200, 200, 36, 11, 6 respectively. Use LD39 §4's integer conventions, in units \(1/M=1/(1000VR)\), writing \(f=Mb,\ C=(1000-i)R\). For each subset placed into the first slot, enumerate all subsets of the complement for the middle. At the same left endpoint (3) only needs its largest \(\lfloor M\theta\rfloor\), since this maximizes **both** height and right endpoint. For (4) take
\[
 MT=\lfloor(5M-3C)/8\rfloor,
\]
or in the upper case its maximum with \(\lfloor(5M+f)/9\rfloor\). This gives exactly the width condition of §2 (use the residual level based on the declared upper total b). Among eligible middle assignments keep only the longest interval for this T. If the direct height at this left endpoint is already at least T, (4) is dominated. Discard options of height below b. All these comparisons use integers.
* Start with height \(\lfloor5M/8\rfloor\). Among intervals of at least that height find the reachable right endpoint starting from 0, scanning in order of left endpoints. If it reaches \(\lceil M/3\rceil\), use the current height minus f as the numerator of D. Otherwise lower the height to the largest height of an interval extending past that endpoint while starting at or before it. This strictly decreases, and every successful cover has to cross the gap. No gain is used if the height drops to f or below. For s take the downward grid index at this D and cutoff \(C/M\), clipping to 12. For v round upwards at the maximum t as in LD39. Apply lower \(H\) to s and upper \(H\) to v, keeping only positive differences. Even with s=0 this cannot give a positive payment. The \(t_{\min}^2\) and tie-factorial reciprocal prices, ledger scaling, integer bounds and accumulated decimal integer sums are the same as in LD39 §4; \(VR\le60800\), and \(VR S\le608000000\). At most \(2\cdot2^6\) intervals are stored. The last table takes the better of valid receipts, rounds up at \(10^{-6}\) in (1), and uses the original B32 integration, not any new second-level debits or refunds. Its last millistrip earning a nonzero multiplier option is 132 on all three routes.
