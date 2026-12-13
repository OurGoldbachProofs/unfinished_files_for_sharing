# A packet test for genuinely active unsmooth mixed moduli

Use the notation of [trial37.md](trial37.md), especially (4), (6), (8), (9). The elementary packet lemma and the support checks below are standalone. For the indicated prime estimate we use as a **separate analytic input** [OpenAI, *Improved short gaps between primes* (2026), Eq. (2.5) p. 7 and Cor. 2.19 p. 11](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf#page=11) (abbreviated OAI). We have checked its parameter and quantifier fit here, not independently re-proved its analytic contents. No assertion of priority for this packet criterion, and no full AP transfer.

## 1. Packet lemma

Use [DHJ Polymath, Definition 2.1 and Theorem 2.4](https://arxiv.org/pdf/1402.0811#page=8). Every integer is in $D_0(y)$. Membership in $D_r(y)$ means: for all $j+k=r-1$ and $1\le U\le yn$ we can write $n=ab$ with $U/y\le b\le U$, $a\in D_j(y), b\in D_k(y)$.

Let $n=SL$ be squarefree. Suppose $S$ is $y$-smooth, $P=P^+(L)>y$, and $S$ contains **$r$ disjoint packets**, i.e. $r$ pairwise coprime divisors each at least $P/y$. Then $n\in D_r(y)$.

Proof. Induct on $r$, with order zero automatic. A $y$-smooth integer alone is in every order by greedily adjoining prime factors and inducting. Split $L$ by assigning a prefix $L_t$ of its prime factors to $b$, in any order; $L_0=1,L_\ell=L$. Assign $j$ of the packets (product $J$) to $a$ and $k$ others (product $K$) to $b$, retaining the last packet as free; if $t=0$ free the $K$-packets as well, and if $t=\ell$ free the $J$-packets too. The two sides have the required orders by induction, whatever the assignment of free factors, since a side receiving no rough prime needs no reserved packets. For internal prefixes the attainable **targets** $U$ cover
\[
 [L_t K,\, yL_t S/J].
\]
Indeed divisors of the free smooth factor cover every multiplicative interval of ratio $y$ between its extremes, including the allowed endpoint extension. At the two outer prefixes replace the lower endpoint by $1$ or upper endpoint by $yn$, respectively. There are no gaps because $L_{t+1}/L_t\le P$ and $y S/(JK)\ge P$. This proves the claim. In particular if $S$ is $z$-smooth, $z\le y$, the mass bound $S\ge(P/y)^r z^{r-1}$ suffices: take $r-1$ minimal greedy packets each smaller than $zP/y$ and use the rest as packet $r$.

This is a **sufficient** test on the actual modulus. It need not hold on its divisors, and is not inserted as a hereditary root test.

## 2. An explicit nonzero mixed box

Write $s(p)=\log p/\log X$. Let $q$ comprise exactly three distinct primes with
$.08941<s(p)\le.08942$ and seven distinct primes with $.03346<s(p)\le.03347$. Thus $.50245<s(q)\le.50255$. All fall in (8), including the maximum-prime restriction, and the elementary BV pruning does not cover the box. Let $y=X^{.03355}$. The seven smaller primes are smooth and contain three disjoint pairs of size $>X^{.06692}>X^{.08942-.03355}$. Hence $Wq\in D_3(y)$ for fixed $W$ and large $X$ by §1, taking $W$ into the smooth remainder.

In OAI take $r=3,\omega=.00130,\delta=.03355,\epsilon=.00002$. Then $240\omega+80\delta=2.996<3$ and $.50255<.5+2\omega-\epsilon=.50258$. A fixed wheel is absorbed. Corollary 2.19 applies with $\Lambda$ and with a single primitive residue for every divisor of one ambient squarefree integer. Use exactly the independent-colour averaging outside the modulus sum in trial37.md §5, including the fixed wheel residue, then the coefficient bound and arbitrary log savings. Here there are exactly $36^{10}$ assignments per $q$. The resulting contribution to (9) is $o_w(1)$; a switch of interval endpoints costs only a polylog times $X^{.50255}$ before normalization. This argument works for any fixed finite set of packet bands satisfying the same strict hypotheses (or all qualifying moduli at those fixed parameters).

Why this is not just smooth-modulus pruning:
* At levels above $.50245$ the maximal widths in the order 1 and 2 tests of OAI Cor. 2.19 are $<.028924$ and $<.033213$. These moduli are not even singly dense at those widths: choose a target just below the smallest non-wheel prime. The wheel is fixed.
* The order 3 width must be below $.033825$. The usual sufficient prime-factor test $p^3\le y(Wq)_{<p}$ (OAI Lemma 2.2) fails at the smallest of the three larger primes: $3(.08941)=.26823>7(.03347)+.033825=.268115$. This is a failure of a sufficient **test**, not of the actual order-3 property.
* For order 4 in Polymath Theorem 2.4(i), even the limiting width $(7-300(.50245-.5))/180<.034806$ cannot work here. Ask for $U=X^{.08940}$ four successive times, each time placing all remaining order on the complementary factor. Each extracted factor cannot include a larger prime but must include at least two smaller primes since $.08940-.034806>.03347$ and $W$ is fixed. All targets are legal because the large primes remain. Eight such small primes are impossible.

## 3. Genuine signed coefficients, not formal support

For every detected $i$ and **every** assignment of the ten selected primes to the 36 other coordinates in (6), the collected coefficient $c_{i;q,a}$ of $AB_i$ is strictly positive. This concerns the real physical trial, not an arbitrary coefficient on a convenient modulus.

A selected prime repeated across both labels increases total required size by its exponent. One larger repetition or two smaller ones would exceed $R+T=.5399$. Even one smaller repetition is impossible: the root would have to take $\ell$ larger and $j$ smaller, the companion $3-\ell$ and $8-j$, for some $0\le\ell\le3,0\le j\le8$. No such choice fits both
\[
 .08941\ell+.03346j\le.29,\qquad .08941(3-\ell)+.03346(8-j)\le.2499.
\]
This is a 36-case integer check. Each selected prime therefore contributes the negative coefficient $-p/(p-1)$, with ten such primes in all. Unselected constant terms are positive, including when two labels contain the same unselected prime. An incompatible pair of indicators cannot restore a selected term with a different sign. Thus every surviving term has the same sign.

A witness for any colouring: put one larger and five smaller primes in $U$, and two larger and two smaller primes in $V_i$. Even if assigned all to a single coordinate the totals are respectively $\le.25677,.24578$. Floors lose at most five and three cells, respectively. The possible root indices are 14498–14506 and retained indices 13880–13885. All are allowed, with $F_s>0$ throughout; the summand $j=0$ in (1) already proves $V_i>0$. The check file also verifies positivity across up to 37 and 36 additional cells respectively.

In fact $c_{i;q,a}\gg K^{73}$ for fixed sufficiently large $w$, uniformly on the box. To each of the 37 root and 36 retained labels attach an extra squarefree integer having all prime factors $>w$ and size $<X^{h/100}$, as the **constant** part in the expansion. Require these 73 auxiliary integers pairwise coprime; they automatically avoid the ten selected primes. Each increases its cell by at most one; so (1) is bounded below by a fixed positive number on all these labels. The sum of their reciprocal totients is $\gg K^{73}$ by the one-axis calculation in trial37.md and the $O(1/w)$ bound for collisions (or union bound over shared prime divisors). No cancellation occurs by the preceding sign argument. By Mertens, $\sum_{q\ \mathrm{in\ box}}1/q$ tends to
\[
 \frac{\log(.08942/.08941)^3}{3!}\frac{\log(.03347/.03346)^7}{7!}>0.
\]
Thus replacing this part by a naked $X/\varphi(Wq)$ absolute envelope would give a normalized cost at least a constant times $K^{36}$ in (9), not a convergent error. This is why an actual distribution input on the box is useful. It gives no positive credit outside its own range.

## 4. Replay

Run **py -3 -B packet_check.py** in this directory. Only the elementary inequalities, label support, signs and radial minima are computational checks. The distribution inputs are paper references. Source files pinned locally:

|file|SHA256|
|---|---|
|source/oai-short-gaps.pdf|456f05e0a3ef589ebb0e9abcfd31f140f3c945adbf6950e00ef371a3c88b0930|
|source/polymath8a.pdf|f4b4556f9451ea0524b974376b9dbe4478faf3734847897460274f6bae98b65c|
|source/polymath8b.pdf|4085a675d4716db2b22e672d083d4e38262b88b37b8d05b06bcdceb7cb4086a7|
