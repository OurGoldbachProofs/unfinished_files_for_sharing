# R18 · Extensions preserving every large factor and prescribed local data on the genuine prime rows

**Status.** Paper deduction using [Hughes v1, Theorem 36](https://arxiv.org/html/2612.15815v1#S10), specifically its reference to the second estimate of [Theorem 12](https://arxiv.org/html/2612.15815v1#S1). It is not a reverification of the upstream preprint. Unlike the [ambient polylogarithmic law](../../round17/lead/polylog-dilations.md), these multipliers use a controlled number of prime factors, none as small as a polylogarithm. They can be forced to preserve the input and output modulo a prescribed modulus. We control the absolute row errors at a fixed inverse-log accuracy, including on the original prime support. The final test on the **original sign** is still open.

## 1. Setup and result

Take \(X\to\infty,\ L=\log X,\ S=2\prod_{p>2}(1-1/(p-1)^2),\ H=SX/L^2\). Put
\[
 {\cal E}=\{X<h\le2X:P^-(h)>X^{.265}\},\qquad
 {\cal R}=\{h\in{\cal E}:h+2\text{ prime}\}.
\]
Let \(\theta_{\mathbb P}(m)=(\log m)1_{\mathbb P}(m)\). Fix \(0<\eta<1/2\) and any positive constants \(A,B\). There exist a fixed integer \(K\ge1\), \(Q=\exp(O_{K}(L^\eta))\) and two sets \({\cal V}_k\) for \(k=K,K+1\), such that
\[
 Q<v\le2Q,\quad \mu^2(v)=1,\quad \Omega(v)=k,\quad
 P^-(v)>\exp(L^\eta)\qquad (v\in{\cal V}_k).
\]
In particular \(2Q<X^{.265}\) eventually. For \(d\le L^B\) and each unit residue r modulo d write
\[
 {\cal V}_k(d,r)=\{v\in{\cal V}_k:v\equiv r\bmod d\},\qquad
 S_d=S\prod_{p\mid d,\ p>2}\frac{p-1}{p-2}.
\]
The cardinalities are \(\asymp_K Q/(\varphi(d)L^\eta)\). Simultaneously for both k we have
\[
 \sum_{h\in{\cal E}}\ \max_{\substack{d\le L^B\\(r,d)=1}}
 \left|\frac{\sum_{v\in{\cal V}_k(d,r)}\theta_{\mathbb P}(vh+2)}
                   {|{\cal V}_k(d,r)|}
          -S_d\,1_{(rh+2,d)=1}\right|\ll_{A,B,\eta} X L^{-A}.       \tag{1}
\]
The maximum includes every unit residue and may be taken separately on each row. K and the sets depend on the requested accuracy; this does not give arbitrarily strong accuracy on a single fixed collection.

For instance take \(A>5\). Except for \(o(H)\) rows of \({\cal R}\), every \(d\le L^B\) admits, in **each** parity, \(\gg_K Q/(\varphi(d)L^{1+\eta})\) extensions \(vh+2\) which are primes with \(v\equiv1\bmod d\). Indeed the indicator in (1) is then 1; use Markov at error \(S/2\) and \(\log(vh+2)\sim L\). Thus the conclusion holds on more than \(.870H\) original rows by the [R16 lower estimate](../../round16/repository/fourth-mark.md). One can in particular set \(d=\operatorname{lcm}(1,\ldots,\lfloor c\log L\rfloor)\) for any fixed \(c<B\) by the PNT. The input \(vh\) and output \(vh+2\) then agree with h and \(h+2\) modulo every integer through \(c\log L\). Both choices of parity have the **same exact multiset** of prime factors \(>2Q\) as h in their input. Their signs \(\lambda(vh)=(-1)^k\lambda(h)\) are opposite.

## 2. Choosing the multipliers and applying the marked estimate

Take c=2 in the source, choose \(\eta<\vartheta<1/2\), and take \(0<\kappa<\min(\eta,\vartheta,(1-2\vartheta)/3)\) small enough for Theorem 36. Choose source accuracy \(A_0=A+5B+30\) and let \(K,B_0,C_\flat\) be its fixed outputs. Use the common start \(w_1=2(C_\flat+1)\log L\), \(w_i=16^{i-1}w_1\), and bands \((e^{w_i},e^{2w_i}]\). Let j be the first index with \(w_j\ge L^\eta\). Put \(W=w_{j+K}\) and \(Q=\exp(3W/2)\). All selected bands are permissible at both \(x=XQ+2,\,2(XQ+2)\) for large X: \(2W\ll_K L^\eta\), and the common start lies between the source lower and upper limits. Choose the model threshold \(w=(2L)^D,\ D>\max(B_0,A+5B+30)\), allowed at both scales. Write \(\Lambda_w=1_{P^->w}\prod_{p\le w}(1-1/p)^{-1}\).

For k use the final k bands ending at \(j+K\), choose one prime from each and keep their product v when \(Q<v\le2Q\). If b denotes the product from the first \(k-1\) of these bands, then \(1\le b\le \exp(2W/15)\). The interval \(Q/b<p\le2Q/b\) for the last prime lies entirely inside its band. Thus
\[
 \sum_b 1/b=(\log 2+o(1))^{k-1}.
\]
The ordinary prime number theorem in progressions, uniformly here since \(d\le L^B\) is a fixed log power of \(Q/b\), gives the asserted cardinalities by summing the counts in the unit class \(rb^{-1}\bmod d\). All the selected primes exceed d and w.

In the second Hughes estimate take \(\nu=-2\) and as the K chosen positions take the final K bands. When \(k=K+1\) the first prime \(p_*\) is assigned to the free cofactor \(p_*h\). It is the unique prime below \(2Q\) in that cofactor since \(h\in{\cal E}\); hence any desired bounded h-sign can be imposed there, as can the interval and roughness of h. For k=K use h itself. Impose the residue by character orthogonality modulo d (total coefficient cost one) and place the characters on the primes, including \(p_*\) in the cofactor when present. Impose the product interval by Perron at \(\lfloor Q\rfloor+1/2,\lfloor2Q\rfloor+1/2\), height \(X^4\), real part \(1/\log X\), with v-factor \(v^{-s}\) split in exactly the same manner. The integrated cost is \(O(L)\). Each raw contribution has truncation error \(O(Q/X^4)\); there are at most \(O(QX)\) possible products before cutoff since the source intervals already give \(vh\le5QX\) and all selected small prime factors of \(vh\) are determined by it. This last assertion also follows from \(h\in{\cal E}\) and the disjoint bands. The two adjacent source dyads contain the whole target. Thus
\[
 \sum_{h\in{\cal E}}\left|\sum_{v\in{\cal V}_k(d,r)}
                 (\Lambda-\Lambda_w)(vh+2)\right|
             \ll QX L^{1-A_0}.
\]
Here and below constants may depend on the fixed parameters. Prime powers cost \(O((QX)^{1/2}L^2)\) in this unnormalized estimate, again by unique decomposition. After division by the set size, summation over \(\ll L^{2B}\) choices and both k is harmless.

## 3. The model uniformly in every row

Fix h, d, r and a choice b. If \((rh+2,d)>1\), the model and the prime indicator vanish. Otherwise the last prime lies in \(p\equiv rb^{-1}\pmod d\), and the forbidden divisors of \(pbh+2\) are the odd primes \(\ell\le w\) not dividing d. At those primes the excluded class is a unit and has prime density \(1/(\ell-1)\). At 2 the condition is automatic. Consequently the model normalization times the survival product is
\[
 \prod_{\ell\le w}(1-1/\ell)^{-1}
 \prod_{\substack{2<\ell\le w\\\ell\nmid d}}(1-1/(\ell-1))
 =S_d(1+O(1/w)).
\]
We detail an error estimate to avoid using a relative sieve bound with a fixed ratio. Set \(P=Q/b\). Truncate ordinary inclusion-exclusion in these forbidden primes at two adjacent even and odd orders \(J,J+1\), \(J=2\lceil (A_0+10)\log L\rceil\). Every modulus is \(de\le d w^{J+1}\le P^{1/3}\) for large X. Each squarefree e gives one reduced class by CRT, and the moduli de are distinct. At the two common endpoints P and 2P, ordinary Bombieri–Vinogradov with arbitrary log saving bounds the absolute sum of errors by \(\ll_M P/(\log P)^M\), uniformly in h,b,d,r. The positive and negative truncations bracket the answer. The neglected product tail is bounded by \(\sum_{i\ge J}V^i/i!\), with \(V=\sum_{\ell\le w,\,\ell>2}1/(\ell-1)=O_D(1+\log\log L)\); this is smaller than \(L^{-A_0-10}\) eventually. Also \(\log P\asymp_K L^\eta\), so a sufficiently large fixed M pays all powers of L, the model normalization \(O_D(\log L)\) and \(\varphi(d)\). The same estimate controls the unsieved denominator with e=1. Summing b and using the cardinalities proves the model part of (1). This proves (1) with the claimed uniformity, without independence between \(h+2\) and \(vh+2\).

## 4. A numerical conditional bias, not a new sign upper bound

For illustration take A>5, set r=1, d=1, let \(Z_k(h)\) be the measured prime mean in (1) divided by S, and write
\[
 \Delta_k=
 \frac{\sum_{h\in{\cal R}}\lambda(h) Z_k(h)}{\sum_{h\in{\cal R}} Z_k(h)}
 -
 \frac{\sum_{h\in{\cal E}}\lambda(h) Z_k(h)}{\sum_{h\in{\cal E}} Z_k(h)} .
\]
The denominators are nonzero eventually by (1) and the R16 floor. Since the two absolute replacement costs are \(o(H)\),
\[
 \Delta_k=D(1)/T(1)-r_*+o(1),\quad
 r_*=\frac{-1+\log(147/53)-c_3}{1+\log(147/53)+c_3}
       =-.0365352\ldots
\]
with \(c_3\) as in [R17](../../round17/lead/polylog-dilations.md). Thus if the twin number is \(o(H)\) along a sequence, the R16 bounds imply
\[
 \Delta_k\ge1-.640042/.87048-r_*+o(1)>.3012+o(1).
\]
Conversely a bound \(\Delta_k\le .300\) along unbounded X would imply \(B_{\rm twin}/H>.00054+o(1)\). This is an **open** directional comparison. The two true sign extensions on a row, even preserving all those congruences, do not settle it: they carry exactly opposite copies of the *same* unknown sign. In particular these extensions do not force a single odd Liouville-negative input in the original sample.
