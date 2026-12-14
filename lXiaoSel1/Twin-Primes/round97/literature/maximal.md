# R97-L34 · A separate moving endpoint for every divisor and every small prime-power record

**Scope.** This combines [Hughes v1, Theorems 12 (second estimate) and 36](https://arxiv.org/html/2612.15815v1#S10), [BFI III as stated in Fiorilli v1, Theorem 1.2, pp.1–2](https://arxiv.org/pdf/1108.0439v1#page=2), classical maximal BV and the elementary upper sieve. These are inputs; no claim about priority or independent reconstruction of the preprint. This is a fixed-residue near-half result, not a distribution theorem to a fixed exponent strictly past one half. A terminal prime in the cofactor is **not** inserted.

## 1. Absolute statement

Use \(h=\pm2,\ L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\
Y=\exp L^\kappa,\ b(n)=n_{\le Y}=\prod_{p\le Y}p^{v_p(n)}\) as in [L33](sharp-record.md). For an odd Y-smooth b put
\[
 \pi_Y(b)=\prod_{2<p\le Y}\begin{cases}
     1-1/(p-1),&p\nmid b,\\ p^{-v_p(b)},&p\mid b,
       \end{cases}
 \qquad \mathcal M_b(d)=
 \frac{\pi_Y(b)1_{d_{\le Y}\mid b}}{\phi(d/d_{\le Y})}
 \quad(d\text{ odd}).
\]
Both are model masses, not prime counting functions. In particular \(\sum_b\pi_Y(b)=1\), \(\sum_b\mathcal M_b(d)=1/\phi(d)\).

Let \(0\le\lambda<1/8,\ B\ge0,\ \epsilon>0\) be fixed. For all sufficiently small fixed \(\kappa>0\), depending on these parameters, and \(Q_*=\sqrt X\exp(L^\lambda)\),
\[
\boxed{\displaystyle
 \frac1H\sum_{b}\tau(b)^B
   \sum_{\substack{d\le Q_*\\ d\ {\rm odd}}}\
       \sup_{X\le t\le2X}
 \left|\sum_{\substack{X<n\le t\\d\mid n,\ b(n)=b}}1_{\mathbb P}(n+h)
     -\mathcal M_b(d)\{\pi(t+h)-\pi(X+h)\}\right|
      \ll L^{-1/4+2\lambda+\epsilon}.}                              \tag{1}
\]
The sum on b is over **all** odd Y-smooth b, with powers. The supremum is inside both sums. One may take the difference of two such endpoints or attach bounded-variation functions of n independently for each row (with the usual supremum plus variation cost). Neither \(\mu(d)\) nor restriction to squarefree divisors is required. Taking a common cut and the signed weights of L33 loses some rate here: L33 exploits labels on both sides, whereas (1) uses only labels **not in d**.

Take \(0<\epsilon<1/4-2\lambda\), and choose one endpoint \(t_{b,d}\in[X,2X]\) and one phase \(|u_{b,d}|\le1\) per summand. Write
\[
 F_{b,d}(n)=\tau(b)^B u_{b,d}1_{n\le t_{b,d}},\qquad
 F^{\rm sm}_{b,d}(n)=\tau(b)^B u_{b,d}W_\eta(\log(t_{b,d}/n)),\quad
 \eta=L^{-s},\quad s=3/4-\lambda
\]
where \(W_\eta(v)=\min(1,\max(0,(v+\eta)/(2\eta)))\). Use
\[
 T(F)=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)\sum_{d\mid n,\ d\le Q_*} F_{b(n),d}(n),\quad
 M(F)=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)\sum_{b,d}\mathcal M_b(d)F_{b,d}(n).
\]
All d hereafter are odd and within the limit. Let \(T_z\) be T with \(1_{\mathbb P}(n+h)\) replaced by \(\Lambda_z(n+h)/\log(n+h)\), where
\(\Lambda_z(m)=1_{P^-(m)>z}\prod_{p\le z}(1-1/p)^{-1},\ z=L^{B_0}\).
Use the exponent \(B_0\) sufficiently large and fixed below. Even n do not contribute. The argument is
\[
 T(F^{\rm sm})-M(F^{\rm sm})\quad\text{by common-endpoint BFI};\qquad
 (T-T_z)(F-F^{\rm sm})\quad\text{by cofactor labels and a rare seam};\qquad
 (T_z-M)(F-F^{\rm sm})\quad\text{by CRT}.
\]
Before smoothing one can remove the range \(d\le D_*=\sqrt X\exp(-2L^{2\kappa})\) directly; in the remainder \(D_*<d\le Q_*\) both sides are large even when their individual endpoints vary arbitrarily.

## 2. Common-endpoint and model calculations

For either family F write \(f_{k,d}(t)=\sum_{v\mid k}\mu(k/v)F_{v,d}(t)\), odd \(P^+(k)\le Y\). Thus
\[
 F_{b(n),d}(n)=\sum_{k\mid n,\ P^+(k)\le Y}f_{k,d}(n),\qquad
 \sum_b\mathcal M_b(d)F_{b,d}(t)=\sum_{k}\frac{f_{k,d}(t)}{\phi([d,k])}.
                                                                    \tag{2}
\]
Indeed \(\Pr_{\pi_Y}(v_p(b)\ge a)=1/\phi(p^a)\) for each \(a\ge1\); averaging \(1_{k\mid b}1_{d_{\le Y}\mid b}\) gives the lcm. The second series converges absolutely. Restrict \(k\le K_X=\exp L^{2\kappa}\) throughout. T and \(T_z\) tails are negligible by [L33 §3](sharp-record.md) with the full factor \(\tau(n)^{B+3}\); only \(b(n)>K_X\) can matter. For M the bound
\[
 \sum_{d\le Q_*}\sum_{P^+(k)\le Y}
      \frac{\tau(k)^{B+1}k^{1/\log Y}}{\phi([d,k])}\ll L^{O_B(1)}
\]
follows by Euler products (at \(p\le Y\) sum over exponents i,j with denominator \(\phi(p^{\max(i,j)})\), first term \(O_B(1/p)\), summable higher tail; above Y use only d). This buys \(e^{-L^\kappa}\) in the tail. All these estimates also apply to the differences of the families.

For \(d\le D_*\), (2) has \(m=[d,k]\le\sqrt X\exp(-L^{2\kappa})\). Pay sharp rows here using ordinary maximal BV as in L33 §3. For each m there are at most \(\tau(m_{\le Y})^2\) contributing pairs; each \(f_{k,d}\) has supremum plus variation \(O(\tau(k)^{B+1})\), so the fixed divisor weight is harmless by Cauchy and a fixed log moment. The total error divided by H is \(O_A(L^{-A})\) for every fixed A.

For the remaining d use (2) with the smoothed weights. The bound (4) of L33 is unchanged, since \(|\partial_t W_\eta(\log(t_{b,d}/t))|\le1/(X\eta)\) a.e. at each common t and we need no special d weight. Thus [L33 §3, (4)–(6)](sharp-record.md) gives with \(\beta=\max(\lambda,2\kappa)\) and fixed \(p_0\ge2\)
\[
 |(T-M)(F^{\rm sm})|
   \ll L^{s-1+3\beta+2/p_0+2^{p_0(B+3)}\kappa/p_0}.                  \tag{3}
\]
Only the BFI sum with one common endpoint was invoked.

For \(T_z\) the sharp or smoothed local calculation uses, uniformly for odd \(m\le X^{.6}\) and any subinterval \(I\subset(X,2X]\),
\[
 \sum_{n\in I,\ m\mid n}\Lambda_z(n+h)
   =\frac{|I|}{m}\prod_{\substack{p\le z\\p\mid m}}(1-1/p)^{-1}
      +O_A\left(\frac X{m L^A}\right).
\]
Apply Bonferroni at the two adjacent parities around \(2\ell^2\) on primes \(\le z\) not dividing m. The CRT errors cost \(z^{O(\ell^2)}=X^{o(1)}\); the omitted mass is smaller than any log power by the factorial bound with prime harmonic sum \(O(\ell)\). Primes dividing m cannot divide \(n+h\). Replacing the leading density by \(1/\phi(m)\) costs relative \(O(L/z)\), since at most \(O(L)\) primes above z divide m. Partial summation with each bounded-variation summand of f, the factor \(1/\log(n+h)\), and PNT on the dyad now gives
\[
               |(T_z-M)(F-F^{\rm sm})|\ll_A L^{-A},                 \tag{4}
\]
for any prescribed fixed A when \(B_0\) is sufficiently large. Sum the errors with (2)'s moment; this comparison uses **all** rows, not an unproved prime model on the exceptional rows.

## 3. The cofactor-only transfer on the seam

From here keep \(D_*<d\le Q_*\), \(e=n/d\). Use all complete octaves
\(2^i L^\kappa<\log p\le 2^{i+1}L^\kappa,\ 2^{i+1}L^\kappa\le L^\vartheta\), \(\vartheta<1/2\) close to \(1/2\) and \(\kappa<\min(\vartheta,(1-2\vartheta)/3)\). Call a pair rich if **e alone** has occupied octaves in at least \(K_0\) positions of one start class modulo 4. Take the first qualifying class and its first \(K_0\) occupied octaves. These are legal spaced bands by [L32 §2](exceptional.md), using [Hughes v1, §10](https://arxiv.org/html/2612.15815v1#S10). Classification is by the pair, not by n alone.

We claim the rich part of \((T-T_z)(F-F^{\rm sm})\) is \(O(L^{-10})\). Here are the modifications to [L31 §2](occupied.md), to ensure arbitrary d rows are legitimate. First discard \(\Omega(n)>C\ell,\ b(n)>K_X\) and squares above Y at this precision, for T and \(T_z\), using the odd-integer Rankin bounds of [L32 §2](exceptional.md) and [L33 §2](sharp-record.md). Remaining divisor counts and weights are bounded by fixed powers of L independent of \(K_0\). Replace the sharp step temporarily by width \(L^{-A_1}\), \(A_1\) sufficiently large. For each b,d, n is a multiple of \([b,d]\) in an interval of length \(O(XL^{-A_1})\), so the total unweighted rounding cost is
\[
  \ll XL^{-A_1}\sum_{b\le K_X,\ d\le Q_*}\frac1{[b,d]}+ K_X Q_*
     \ll X L^{-A_1+O(1)}+X^{.5+o(1)}.
\]
The reciprocal sum is bounded by \((1+\log Q_*)\sum_{b\le K_X}\tau(b)/b\), by grouping according to \((d,b)\). No counting of arbitrary thresholds in a fixed row is required.

Write \(e=a(g/d),\ n=ag\), selecting the product a of one prime from each chosen band. At fixed T of band indices, for each g sum over \(d\mid g\). One has \(b(n)=b(g)\). Read the occupancy vector of e by adding 1 in the selected bands to the counts on \(g/d\); test the prescribed class and exact first positions with this vector. Use
\[
         \prod_{i\in T}(1+\omega_i(g/d))^{-1}
\]
to average the choices, \(\omega_i\) counting primes in band i. The construction is exact for \(n/b(n)\) squarefree; as in L31, imposing squarefreeness on \(g/b(g)\) and dropping \((a,g)=1\) costs only a log power times \(X/Y\). Indeed \(\Omega(n)=\Omega(g)+K_0\) even on overlaps and the number of choices is at most \((1+C\ell)^{K_0}\). The factors depending arbitrarily on b,d are entirely **external** to a. Fourier inversion in \(\log n\) for the two tent steps and \(L/\log(n+h)\) costs \(O_{A_1}(1+\ell)\) in total \(L^1\) norm, as in L31; the phase involving \(t_{b,d}\) is external too. At each common frequency only \(p^{i\xi}\) is needed on a selected prime p. Prime powers and the dyad shift by h are negligible as in L31. Thus Theorem 36 with \(\nu=-h\) applies after summing the external weights over \(d\mid g\); the number of T is \(O_{K_0}((1+\ell)^{K_0})\). Choose C and \(A_1\) before the saving in Hughes, then \(K_0,B_0\), increasing \(B_0\) to cover (4). Undo the narrow smoothing on the model side. No exceptional-set weighting by an uncontrolled maximum over divisors of a was used.

## 4. Rare cofactor boundary and absolute scale

On the other pairs e meets only \(O_{K_0}(1)\) octaves, with \(L^{o(1)}\) choices of the pattern. Both d and e exceed \(X^{.4}\). With the preceding harmless truncations, remove their largest primes \(d=qD,\ e=rE\); both exceed \(M=X^{.3/(C\ell)}\), are distinct and lie above the octave range. Hence b is fixed by DE. Given D,E, q is restricted by \(D_*<qD\le Q_*\) to log length \(O(L^\beta)\), so its reciprocal mass above M is \(\ll \ell(1+L^\beta)/L\) by the prime upper bound on dyads. Given q as well, r lies in \((W,2W]\), \(W=X/(qDE)\), within \(\eta\) in log of the chosen endpoint after multiplication by qDE. Thus its interval has length \(O(\eta W)\) and, when nonempty, \(W\ge M/2\). As in [L33 §2](sharp-record.md) the two-root sieve gives
\[
 \sum_{r\text{ in interval}}1_{\mathbb P}(r)1_{\mathbb P}(qDEr+h)
      \ll \frac{\eta W\ell^2}{L^2}\mathcal S(qDE),\qquad
 \mathcal S(v)=\prod_{p\mid v,\ p>2}\frac{p-1}{p-2}.
\]
For \(T_z\) a bound of the same size is easier: \(\Lambda_z/\log(n+h)\ll_{B_0}\ell/L\) and Brun–Titchmarsh for r costs \(\ll \eta W\ell/L\). This use is absolute, not a distribution in short intervals of either sequence.

The weighted reciprocal D sum is \(O_B(L^{1+2^B\kappa})\) (unrestricted). For E, above Y only \((1-\vartheta)\ell+O_{K_0}(1)\) prime reciprocal mass is allowed, as in [L32 §3](exceptional.md). Its cost is \(O_{B,K_0}(L^{1-\vartheta+2^B\kappa})\). These include \(\mathcal S\) and \(\tau((DE)_{\le Y})^B\) by Euler products. Consequently
\[
 |(T-T_z)_{\rm rare}(F-F^{\rm sm})|
       \ll L^{-s+1-\vartheta+\beta+2^{B+1}\kappa+o(1)}.              \tag{5}
\]
Take \(1/2-\vartheta<\epsilon/4,\ p_0>8/\epsilon\), then shrink \(\kappa\) so that \(6\kappa+2^{p_0(B+3)}\kappa/p_0+2^{B+1}\kappa<\epsilon/3\) and the starts are legal. Since \(s-1+3\lambda=-s+1/2+\lambda=-1/4+2\lambda\), (3)–(5) prove (1).

**Test.** [maximal97.py](maximal97.py) checks the model via finite exact local sums including overlaps, per-row distinct endpoints, averaging only cofactor labels, the two exponents, and both shift directions. These tests do not certify the cited distribution results.
