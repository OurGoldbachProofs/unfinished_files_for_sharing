# R97-L30 · True unsigned centre second moment: a full factor of the order

**Result.** Take the sample of [L25](true-centre.md): \(h=2\) or \(-2\) fixed, \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2\), \([F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\), \(I_j=1_{\mu^2(n)=1,\Omega(n)=j}\). Let \(p=P^-(n)\) and \(A^\#=\#\{d\mid n/p:\sqrt n/p<d<\sqrt n\}\). Uniformly for every integer \(j\in[\alpha\ell,\beta\ell]\) with fixed \(1/2<\alpha<\beta<1\), on **both** parities,
\[
             \boxed{\quad [I_j(A^\#)^2]\asymp_{\alpha,\beta} j\,2^j.\quad}     \tag{1}
\]
The upper bound uses only the elementary upper sieve of L25 §6. The lower bound takes the second display of [Hughes, v1 Theorem 12](https://arxiv.org/html/2612.15815v1#S1) as stated, in fact only with constant band weights, without a phase. This gives a rate to the divergence of [L29](cluster-energy.md), independently of that process proof. For odd j the signed square is instead asymptotic to \((4/\pi^2)2^j\) by [L27](moving-kernel.md); on even j it vanishes identically. These assertions about large composite orders do not imply a twin-prime estimate.

## 1. Upper bound for actual pairs of divisions

Use \(t=\log_Xp,\ v=\log(1/t)\). Start with one oriented d. In the notation of L25 §6 let q and r be the largest primes on the sides d and \(n/(pd)\), with log-exponents in \((a_1,2a_1]\), \((a_2,2a_2]\) on dyadic intervals, and let \(G=n/(pqr)\), \(k=j-3\). For each unordered second split orient its divisor \(d'\) to contain q. Thus the desired square is twice the ordered count with this convention. The other labels are k factors of G of exponents \(y=\log_X l>t\), in an ordered list divided by \(k!\).

We recall exactly the cost from L25. At fixed p and G with assigned sides the charge, divided by H, is at most
\[
     C\frac{e^{-.1/b}}{a_1a_2^2}\frac t p
       \prod_{l\mid G}\frac{W(l)}l,\quad b=\min(a_1,a_2),\quad
     W(l)=\frac{l-1}{l-2}\exp\Big(\frac{y}{2b}1_{y\le 2b}\Big)
                 \qquad(l\ {\rm odd}).
\]
Indeed prime q is in a log window of width \(\log p+O(1)\), prime r has the two-root upper bound, and for \(b<.1\) the smaller maximum forces at least .2 exponent in the corresponding non-pivot side. The dyadic factors are summable. Here \(W(l)=O(1)\), and over an exponent subinterval \([t,d]\) its reciprocal sum is at most \(\log(d/t)+C\) with **additive** absolute C: the tilt excess is \(O(\sum_{l\le X^{2b}}\log_X l/(bl))=O(1)\), and the singular correction is summable. We use this charge after replacing constraints on the second split by necessary conditions involving p and G only.

If \(r\mid d'\), its complement is a subset of G with sum of exponents in \([.5-t,.5+O(1/L)]\). This sum is at least .4 for large j. Designate one of the labels in that subset with weight its exponent y, multiplying the bound by 3. With every other label fixed, the weighted reciprocal cost of this label in a window of length \(O(t)\) is \(O(t)\) by Mertens, since \(t\ge\log3/L\). There are at most four assignments per label (two sides in each division). Designating one cancels k from \(k!\). The total is at most a constant times
\[
  \frac{4^k}{(k-1)!}\sum_p\frac{t^2}{p}(v+C)^{k-1}\ll 2^k.
\]
Here and below we may group \(i\le v<i+1\), using \(\sum t/p\ll e^{-i}\) there; compare the resulting sum with the integral of \(e^{-2v}(v+C')^{k-1}\). Additive constants in the power cost only an absolute multiplier in the integral.

Now \(r\nmid d'\). An unchanged division costs \(O(2^j)\) in total by L25 §6. Otherwise all flipped labels are in G and the total signed change of their exponents has absolute value \(<t\). Designate the largest changed label, with
\[
            m=\lfloor\log(y/t)\rfloor,\qquad 0\le m\le v .
\]
It has reciprocal cost \(\ll e^{-m}\) for each direction of change: the window has width \(2t\) and lower exponent at least \(e^m t\). Mertens here has error \(O(1/(Le^mt))\), sufficient even at small p. For each other label sum over its original side and allow a flip only if \(y\le e^{m+1}t\); this costs at most \(2(v+m+C)\) per label. As before these are ordered variables with one designated. The resulting bound is
\[
 \ll\frac{2^k}{(k-1)!}\sum_{i\ge0}\sum_{m=0}^i e^{-(i+m)}
                 (i+m+C')^{k-1}\ll (k+1)2^k .                      \tag{2}
\]
Indeed each \(i+m=l\) is counted at most \(l+1\) times. Integrate the increasing polynomial with exponential weight over the next unit interval and then use the Gamma integral. This proves the upper bound without assuming bounded multiplicity under the witness law.

## 2. Lower bound: use only flips below all band markers

Fix \(1-\alpha<\theta_0<\theta<1/2\) and a sufficiently small \(\eta>0\) with \(1-\alpha+5\eta<\theta_0,\ 5\eta<\alpha\). Use the K consecutive Hughes bands of L25 §2 with \(\vartheta=\theta\), starting at the first index with log lower endpoint at least \(L^{\theta_0}\). For large X their greatest log endpoint is \(\le L^\theta\). Fix this single family for the whole proof. Write a for the product of one prime from each of these bands, \(z=L^{\max(B,2)}\) in the Cramér model there. Place **every selected band prime outside both d and \(d'\)**. The remaining factor g of \(n=ag\) excludes every prime in these bands. This choice will make both the flip and a sufficient gap test independent of a.

In this section redefine \(k=j-K-5\). Use all integers m with \(\eta\ell\le m\le2\eta\ell\) and all primes p with
\[
        |v+m-k|\le\sqrt k,\qquad U=t e^m.
\]
Then \(v\to\infty,\ \log p\ge L^{1-\beta+o(1)},\ UL<L^{\theta_0-o(1)}\) with a fixed exponent margin, since \(v-m\ge(\alpha-4\eta-o(1))\ell\). In particular the two special primes below are strictly below the selected bands, yet their logs tend to infinity. We choose two large primes q,r, two opposite-change primes \(l_+,l_-\), and k auxiliary primes \(l_i\). All labels are distinct and \(>p\). The following conditions on
\(g=pqrl_+l_-\prod_i l_i\) use neither a nor the prime status of \(ag+h\).

1. Use a fixed \(J=12,\ d_0=10^{-4}\). The k labels satisfy \(t<y_i=\log_X l_i\le d_0\) outside the K bands. Assign each to its initial side, \(\sigma_i=-1\) inside d, \(+1\) outside. Select a subset F to flip, using only \(y_i\le Ue^{-J}\) for these flips. Impose \(\sum y_i\le .05\) and \(\sum_{i\in F} y_i\le .01U\).
2. With \(y_\pm=\log_X l_\pm\), take
\[
       1.3 U<y_+<1.5U,\qquad
       |y_- -(y_++\textstyle\sum_{i\in F}\sigma_i y_i)|<.04t .
\]
Here \(l_+\) enters d, \(l_-\) leaves, so the net change has absolute exponent \(<.04t\). Both exponents are in \((1.2U,1.6U)\).
3. Put \(A_0=l_-\prod_{\sigma_i=-1}l_i\) and \(d=qA_0\). Require
\[
           .46t<.5-\log_X d<.54t,\qquad
           X^{.38}<q,r<X^{.62}.
\]
The second d is obtained by the changes above. For any \(X<ag\le2X\), these strict inequalities imply both gap tests at n because \(\log_X n-1=O(1/L)=o(t)\). Thus they give a pair in the original count. Also q and r are uniquely the large labels on their respective sides. The largest flip determines m; the signs identify \(l_+,l_-\) as the two largest changes. The K bands each contain exactly one prime, assigned outside both divisions. Hence after dividing the ordered auxiliary list by \(k!\), every counted pair has at most one representation. The two initial-side choices of every auxiliary label are genuine, including when it flips.

Let \(\gamma(g)\) count these decompositions with the \(k!\) division. It is bounded by \(O(j^5\,4^j)\): designate the five labels and assign auxiliary states. By the constant-weight Hughes estimate L25 (2),
\[
 \sum_{X<ag\le2X}\gamma(g)\big(\Lambda-\Lambda_z\big)(ag+h)
                         \ll X L^{-10} j^5 4^j+L^{O(1)}=o(HL).
\]
The sum takes a over the fixed family. The endpoints shifted by h have only polylogarithmic cost here since a is recovered from the product. Proper prime powers on the output have cost \(O(X^{1/2}L^{O(1)})\). There is no factor depending on the band primes in either gap restriction. This is why no assertion on moving individual prime shifts, or on the regularity of a dyadic edge below the band spacing, is needed.

## 3. The surviving ordinary integral

For each a and the small labels just chosen, the q reciprocal interval in step 3 costs \(\gg t\) by Mertens and \(tL\to\infty\), since its exponent is in \((.43,.51)\). The remaining r interval \(Y<r\le2Y\) with Y equal to X divided by all the other factors lies strictly inside \((X^{.38},X^{.62})\): the auxiliary sum is at most .05, the K selected exponents are \(o(1)\), as are \(t,y_+,y_-\), and d has exponent \(.5+o(1)\). All factors exceed z. As in L25 §5, summing \(\Lambda_z(ag+h)\) over this last prime costs \(\gg Y/L\), uniformly, by Bonferroni and maximal prime BV at moduli \(z^{O(\ell^2)}\). A forbidden equality \(r=q\) loses at most \(O(\log z)\). The special primes have reciprocal mass \(\gg e^{-m}\): \(l_+\) has a fixed-ratio exponent interval, \(l_-\) has width \(.08t\) at scale U, with Mertens error \(O(1/(LU))=o(e^{-m})\). Each excludes at most \(k+1\) earlier primes and the reciprocal loss is exponentially small in \(\log p\). The sum over a gives a fixed positive constant by L25 §2.

For the k labels in step 1, before imposing their two total-sum conditions, each contributes reciprocal mass
\[
      D=2\sum_{t<y\le d_0,\ {\rm off\ bands}}\frac1l+
        2\sum_{t<y\le Ue^{-J}}\frac1l
       \ge 2(v+m-C_K),
\]
with the second range automatically below \(d_0\) and off the marked bands. In independent draws normalized by D, the expected sum of exponents is at most \(4k(d_0+O(1/L))/D\) and that of flipped exponents at most \(2k(Ue^{-J}+O(1/L))/D\) by Mertens. As \(D\sim2k\), Markov leaves at least half the mass after both cuts and omission of the \(o(1)\) repeated-label fraction (each prime has weight at most \(4/(pD)\)). The lower constants may depend on K but not on m or j.

Dividing the output by \(L+O(1)\), the lower bound after normalization by H is therefore
\[
    \gg_{\alpha,\beta}
      2^k\sum_m\sum_{p:|v+m-k|\le\sqrt k}
            \frac t p e^{-m}\frac{(v+m-C_K)^k}{k!} -o(1).
\]
On this range \(e^{-(v+m)}(v+m-C_K)^k/k!\gg_K 1/\sqrt k\) by Stirling, and the p reciprocal mass in each such interval is \(2\sqrt k+o(1)\). There are \(\asymp_{\alpha,\beta}j\) distinct values of m and no multiplicity across them. This proves the matching lower half of (1).

**Check.** Run `cluster-size97.py` for the exact finite two-division classification, large-change bin recovery, both signs of h and the Gamma multiplicity budget in (2). The toy marked test uses additive coordinates to check combinatorics only and does not simulate the Hughes input.
