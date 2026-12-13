# R63 · One displaced low identity, using a hidden prime as the pivot

**Paper argument.** Inputs: the printed [Hughes v1 (2.2), Theorem 36](https://arxiv.org/html/2612.15815v1#S10), [R62 two-erased §§2–5](../../round62/repository/two-erased.md), [R63 localized-erasure](../repository/localized-erasure.md), plus the **model calculation and crossing estimates** of [R64 rare-windows](../../round64/repository/rare-windows.md) for the moving version. We do not use the modified Hughes operators. The disclosed low prime slot is not a specified one. No result here implies the unrestricted parity upper bound or gap two.

## 1. A one-low-slot experiment

Keep R63 localized-erasure §§1–2: fixed \(h\ne0,\ \beta,\tau\ge0\), \(L=\log X,\ell=\log L,\ H/X=\delta\in[L^{-\beta},1]\), \(m\le L^\tau,\ (a,m)=1\), \(g=(a-h,m),\ m'=m/g,\ G(v)=v/\varphi(v)\). A uniform prime p in \((X,X+H]\), \(p\equiv a\bmod m\), supplies \(n=p-h\). The comparison model weights integers \(p=n+h\) on this interval and class by
\(W(p)=1_{P^-(p)>w}\prod_{l\le w}G(l)\), normalized to probability. Write \(U=\exp(L^\alpha),\ Z=U^\rho\), for \(0<\alpha<1,\ 1<\rho\le\rho_0\), and let C be the **entire** part of n supported on \((U,Z]\), \(J=\Omega(C)\). All counts include multiplicities.

Use the K, w, F, \(\sigma\) and M auxiliary bands of R63, at fixed precision D as large as desired. Thus \(M\sim\sigma\ell/\log16,\ \sigma<\min(1/8,\alpha/2,1/(2K))\). The i-th band at \(L^{F16^{i-1}}\) is the disjoint union of its full dyads as in R62. A band is active if it contains **exactly one** prime factor with multiplicity. Let S be the active set. The extra-low-slot protocol is:

1. If \(|S|\ge M/10\), choose one active i uniformly. Reveal i, its dyad, and **all other factors of \(n/C\)** with full identities and multiplicities. Otherwise flag failure and reveal \(n/C\).
2. Equivalently for our bounds one may publish an independent uniform permutation of the M indices and choose the first active index in that permutation on success. No part of C is disclosed in either case.

Let the target be a label \(b(J)\), e.g. the count itself, its parity or its residue class modulo any fixed integer \(\ge2\). For parity one may instead predict \(\lambda(n)\): the sign of \(n/C\) is known since exactly one low factor is missing on success. Denote the minimum error by \(R_X\). For fixed \(\rho>1\),
\[
 \lim_X R_X=\frac1\rho\int_{\mathbb R}
       \left(\sum_{k\ge1}a_k(x)-
           \max_j\sum_{\substack{k\ge1\\b(k)=j}}a_k(x)\right)dx,
 \qquad
 a_k=\frac{(1_{(1,\rho]}(x)/x)^{*k}}{k!}.                           \tag{1}
\]
For \(\rho=1+\varepsilon\to1\), \(\varepsilon\ge c_*\log\ell/\ell\), any fixed \(c_*>0\), take \(D>100(1+c_*^{-1}+\alpha^{-1}+\tau+\beta)\). For the exact count, its parity and any such residue label,
\[
 R_X\sim R=\frac{(\varepsilon w_*)^{3/2}}{\sqrt{\pi e}}\,
            e^{-(1/w_*-w_*)/\varepsilon},\qquad
 w_*^{-1}=2\log(1/\varepsilon)+\log2-1+2\log(1+w_*)-\log w_* ,         \tag{2}
\]
where \(w_*\) is the small positive solution tending to zero. In particular \(R=L^{-2/c_*+o(1)}\) at the lower endpoint. For the permutation protocol the mean over permutations of the absolute error in (1), or absolute **relative** error in (2), tends to zero. Hence a fraction \(1-o(1)\) of deterministic priority lists at each height suffice in the corresponding sense, not necessarily a prescribed list.

## 2. Localization with one high pivot

Use the unnormalized weights \(\varphi(m)\Phi(n+h)/H,\ \varphi(m)W(n+h)/H\) on the prescribed interval and class, where \(\Phi(p)=(\log p)1_{\{p\ {\rm prime}\}}\). First restrict to
\[
                 J=k,\quad x_C=\log_U C\in E_k,\qquad
                    1\le k\le C_0\ell                               \tag{3}
\]
for any list of intervals \(E_k\), allowing empty ones, \(C_0\) fixed. Only k in the designated range are used. Let \(E_k^+\) enlarge the nonempty intervals by \(2\log 4/\log U\) on both sides. Define
\[
 \mathcal A^+=\sum_k\int_{E_k^+}a_k(x)\,dx .
\]
The absolute mass discrepancy on the **restricted** joint law of record and target, **without renormalizing after restriction**, is
\[
                     O(\mathcal A^+/\sqrt M+L^{-D}).                 \tag{4}
\]
The same estimate holds with the permutation published. Log weights can be replaced by the actual normalized laws. We make no comparison in (4) for \(J=0\).

Distinguish a prime r of C with weight \(1/k\) per choice. We may sum over distinct prime values: high squares cost \(O(L^{-3D})\) even after the trivial bound for either measure, and the total weight on them is at most one. Partition \((U,Z]\) into dyads starting at U, merging any terminal leftover into the preceding dyad. In our two applications \(Z/U\to\infty\), so each resulting \(\mathcal D=(P,P']\) has ratio in \([2,4]\). We require \(Z/U\ge2\) in (4). For each define
\[
 \mathcal H_{P,k}=\{d:\ p'\mid d\Rightarrow U<p'\le Z,\ 
          \Omega(d)=k-1,\ 
          \operatorname{dist}(x_d+\log_U P,E_k)\le\log 4/\log U\},
 \quad
 \mathcal A_0=\sum_{P,k}\frac1{k\log P}\sum_{d\in\mathcal H_{P,k}}\frac1d .
\]
Here \(p'\) denotes a prime. Then
\[
                  \mathcal A_0\ll\mathcal A^++L^{-3D}.             \tag{5}
\]
In fact the reciprocal mass of primes in \(\mathcal D\) is comparable to \(1/\log P\), and \(rd\) lies in the enlarged event and each product occurs at most k times. This bounds \(\mathcal A_0\) by a constant times the reciprocal mass of the enlarged event. R64 §2(a) gives (5): the same ordered reciprocal-prime calculation works at every \(k\le C_0\ell\) and bounded \(\rho\), with the exponential series absorbing the factorials, using a larger fixed accuracy in the ordinary prime number theorem if necessary.

For each active low slot split its dyad into M equal log intervals, for the proof only. On a block with given S, these low subintervals, one high interval \(\mathcal D=(P,P']\) of ratio in \([2,4]\) and k, write
\[
                    n=t r\prod_{i\in S}p_i .
\]
The restrictions on t are: it avoids the active low bands, has no singleton in the other low bands, has \((t,m)=g\), and \(C(t)\in\mathcal H_{P,k}\). Also require
\[
 \left|\log(X/t)-b_{\mathcal D}-\sum_{i\in S} b_i\right|\le 5,
\]
where the b's are the harmonic means of log prime within the respective bins. This keeps every required representation since the log widths together are at most \(\log4+\log2\). On each block take the full product reference measure
\[
             d\mu=\frac1{kt r}\prod_{i\in S}\frac1{p_i}
\]
in counting notation. Harmonic averaging \(E_0\) over r and \(E_i\) over active \(p_i\) gives commuting orthogonal projections on this measure. By R63 (4) summing d dividing t for each fixed \(P,k\), then multiplying by \(\sum_r1/(kr)\asymp1/(k\log P)\),
\[
                        \int d\mu\ll\frac{\mathcal A_0}{gG(m')}.      \tag{6}
\]
Indeed all \(d\le Z^{C_0\ell}=X^{o(1)}\) are prime to m and disjoint from the low bands. The proof there uses a fixed width log interval, so 10 instead of 8 only changes the absolute bound. Every CRT endpoint error can be absorbed relative to \(1/d\), and the interpolated low-band probability cost is multiplied by \(1/d\). No factor for the number of active subsets remains.

## 3. The high second moment and the low projections

On the blocks take
\[
 f(n)=\frac{\varphi(m)n}H
       1_{\{n\in\mathcal J,\ n+h\equiv a\ (m)\}}
       1_{\{x_C\in E_k\}}(\Phi-W)(n+h),
 \qquad \mathcal J=(X-h,X+H-h].
\]
The term \(1/k\) remains in the reference measure. Then
\[
 \begin{split}
 \|E_0 f\|_2^2&\ll_h gG(m')\mathcal A_0,\\
 \|E_I f\|_2^2&\ll L^{-4D-10}\qquad (I\subset\{1,\ldots,M\},\ |I|=K).
 \end{split}                                                        \tag{7}
\]
In the second line the norm uses only blocks on which I is active.

For the first line fix \(\mathcal D,k\). Merge by \(q=n/r\) before discarding any restrictions: every low label and t is then known. Retain that \(d\mid q\) for some \(d\in\mathcal H_{P,k}\), and majorize by the sum over d. Apply R62 (5)–(6) with the same modification as R63 (5). Explicitly, if \(v_{\mathcal D}=\sum_{r\in\mathcal D}1/r\), the bound for one d and either nonnegative weight \(\Psi=\Phi,W\), apart from the factor \(1/k\), is a constant times
\[
 \frac{\varphi(m)^2}{\delta^2 v_{\mathcal D}}\!
 \sum_{r,r'\in\mathcal D}\frac1{rr'}
 \sum_{\substack{d\mid q;\ rq,r'q\in\mathcal J\\
                    rq,r'q\equiv a-h\ (m)}}
 \frac{\Psi(rq+h)\Psi(r'q+h)}q .
\]
The diagonal costs \(O(L^{2+2\tau+2\beta}/(Pd))\), negligible even relative to \(1/(d\log P)\). For unequal r and \(r'\), the q-progression now has step md, and its enlarged length in progression units is \(\asymp\delta X/(Pmd)=X^{1-o(1)}\). Skipping primes dividing d in the two-linear-form sieve gives price
\[
         \ll_h\frac{\delta}{md}G(m)^2G(d)^2G_{(m)}(r-r'),
 \qquad G_{(m)}(u)=\prod_{l\mid u,\ l\nmid m}G(l).
\]
Here \(G(d)=1+O(\ell/U)\) and \((d,m)=1\). We still need \(r'\equiv r\bmod m'\) and \(|r-r'|\ll\delta P\). The Brun–Titchmarsh average in R62 §3 is unchanged:
\(\sum_{r'\ne r}G_{(m)}(r-r')/r'\ll\delta/(\varphi(m')\log P)\) under these restrictions. Indeed \(\delta P\ge P^{.99}\), \(m'\le P^{.01}\) eventually. The resulting cost is \(O_h(gG(m')/(d\log P))\), proving the first line of (7) on summing with weight \(1/k\).

For the second line freeze only the K selected low subintervals, of total choice count \(O_K((ML^\sigma)^K)\). In the dual \(L^1\) test for the projection let \(q=n/\prod_{i\in I}p_i\). This q determines all remaining active low coordinates, and **all k high prime factors**. For each possible marked high prime r of q, both its interval and t are recovered. Sum the maximizing phases with the restrictions on these complementary variables, weighting each by \(1/k\). The result is one coefficient of q of absolute value at most one, not a sum of separate Hughes errors over the high blocks. The test \(x_C\in E_k\) is readable from q. On the selected low coordinates the subinterval indicators are single-prime coefficients. Enforce the progression by the character average modulo \(m'\) and the short interval by Perron as in R62 §3. Thus the same printed Hughes estimate as in R63 (6) applies, and with \(\|f\|_\infty\ll L^{1+\tau+\beta}\) gives the second line. In particular the high pivot does **not** have to be in a Hughes band.

On each product fiber use the orthogonal components of the low coordinates only, after \(E_0\). A component constant on j low coordinates is counted j times by the sum over single omissions. For \(j\ge K\), \(j\le K\binom jK\); otherwise \(j\le K-1\). Thus
\[
 \sum_i\|E_i E_0f\|_2^2
       \le (K-1)\|E_0f\|_2^2+K\sum_{|I|=K}\|E_I f\|_2^2.
\]
For a given block, fixing i and erasing r and \(p_i\) costs at most \(\int |E_i E_0f|\,d\mu\) restricted to that block. The revealed record, k and hence the label are functions of the other coordinates and block: the high interval and remaining high factors may all be dropped at the end. Summing over i on success costs a factor at most \(10/M\) per active i, also when publishing the permutation. In fact even before dropping any block data, the chance over permutations that i occurs first in S is \(1/|S|\); the permutation does not change either projection. Cauchy–Schwarz and (6)–(7) give an upper bound
\[
 \ll \sqrt{\frac{\mathcal A_0}{M gG(m')}
               \big(gG(m')\mathcal A_0+L^{-4D-9}\big)} .
\]
Failure costs \(O(e^{-cM}(\mathcal A^++L^{-3D})+L^{-D})\) in both laws by R63 (3), summing target d from the actual event. The same bound without \(e^{-cM}\) controls the restricted masses, so replacing log weights costs \(O(\mathcal A^+/L+L^{-D})\). This proves (4).

## 4. The two risks

For fixed \(\rho\), use (4) for all \(1\le k\le C_0\ell\) and full intervals. Higher k have negligible probability by the factorial moment bound in R63 §2 (or just the first moment). The count-zero part requires **no** comparison: it is distinguished without error for large X since, with \(V_{\rm obs}\) the product of the factors actually disclosed,
\[
     \big|\log_U(X/V_{\rm obs})-x_C\big|\ll L^{\sigma-\alpha},
\]
so the threshold \(1/2\) separates zero from nonzero. The optimal risk on the positive-count part changes by \(o(1)\) on passage to the model. In the model a lower bound is the risk with the entire complement \(n/C\) known, since it simulates the protocol. R62 §5 evaluates this lower bound as the right side of (1) plus \(o(1)\); that calculation uses no erasure inside the model formula. Conversely finite interval rules on the displayed log coordinate attain that limit by the same weak convergence, uniformly in the chosen low omission. This proves (1).

For the moving window use precisely the central indices \(j\), crossings \(j+1+t_j\), and intervals \(E_j\) of R64 §4. In (3) keep counts \(j,j+1\) in that interval. This is a union of at most two intervals per k; apply (4) to the two families separately. The extra \(2\log4/\log U\) in the enlarged event costs less than one unit of the R64 parameter T because
\[
       k/((k\varepsilon-1)\log U)=o(1)
\]
on the central indices. Thus R64 (7) or its proof gives
\(\mathcal A^+\ll (T+1)e^{O(T+1)} R=o(\sqrt M R)\), where \(T=\min(\log\log M,\varepsilon^{-1/3})\). Also \(L^{-D}=o(R)\). The restricted transfer costs \(o(R)\). The model lower bound in R64 §4 by revealing \(n/C\) now applies verbatim: we **do not** reveal the marked high prime's interval, or any extra high information, in the actual experiment. The sparse-event restriction was used before comparing errors and need not be observed. For each of the stated targets the two adjacent counts still have different labels given the full complement. The upper rule of R64 §3 uses only the displayed log coordinate, with the same deterministic tolerance and the same count probabilities, so it gives \((1+o(1))R\) uniformly for every choice of priority list. This proves (2).

Finally the upper rules work uniformly for every permutation. The optimal risk when the permutation is disclosed is the mean of the optimal risks of the separate permutations, by conditioning. Combining the mean lower bound with the uniform upper bound gives the stated absolute-deviation conclusions. The empty case in this argument is important: no high pivot exists there, but no parity or count error needs to be paid there either.
