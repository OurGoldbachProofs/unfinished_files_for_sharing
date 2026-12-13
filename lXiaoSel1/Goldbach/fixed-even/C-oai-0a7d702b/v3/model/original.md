# Direct extension of the original mean

This is a shorter variant of [global.md](global.md), retaining exactly $b_x$ from [endpoint-test, §3](../../endpoint-test.md) on the fresh upper range except for the required exclusions. It gives a single sequence with the statistics asked there. The rough version in the main note adds the large collection of growing progressions by changing the mean.

## Precise distinction

If one requires $A(x)=P(x)$ at **every** $x\le H_i$ for infinitely many $H_i\to\infty$, necessarily $A=P$ pointwise. An infinite set of missing even sums for that literal demand would concern the real primes themselves. The extension here retains the old prefix, uses $P$ on the fresh low range, and preserves the row **statistics** with either $A(q)$ or $P(q)$ as the inner weight. Exact equality of those two pointwise inputs on the old prefix is neither needed nor claimed.

## Construction

Follow [global.md, §§2–4](global.md#2-one-extension-without-changing-earlier-choices) with the following changes. Choose $N$ at stage $i$ divisible by every integer $1,\ldots,i$. Use the same $M,H$ and replace the upper mean by
$$
 b_x=S_N D(N-x)1_{(x,N)=1}(1+\lambda(N-x)).
$$
It is $O((\log\log(3N))^2)=o(L)$ by Mertens, so the two marginal probabilities still sum to less than one. Every new prime on $(M,H]$ has a partner of zero mean. Set $A(N-s)=0$ for every old positive $A(s)$, even for composite $s$. This changes only $M$ possible positions. The old prefix need not have any special structure. The central point has zero mean. The pairwise sampling and the deterministic zero at $N$ exclude the whole sum exactly.

For $W\le i$, the [fixed-modulus parity formula (1)](../../../C-complete-parity.zh.md) has $U=1$ because $W\mid N$. On $(N-x,N)=1$ all excluded local factors of $D$ are already absent. Thus its mean is exactly $b_x$. This proves (2) of the global note for $b=1$, every fixed $W$ and the stated $a$ and compatible residues. It also supplies the high-accuracy diagonal choice in §4, so (1) at all intermediate scales continues to hold.

For $(k,N)=1$ and $N^\delta\le k\le N^{1-\delta}$,
$$
 \sum_{\substack{q\ {\rm prime}\\N-kq\in I}}(\log q)b_{N-kq}
 =(1-\lambda(k)) S_N D(k)|I|/k
 +O_{\delta,B}(N/(kL^B)).
$$
Indeed $D(kq)/D(k)=1+O(1/q)$ at every prime (including 2 after a harmless absolute adjustment), and $q\mid N$ must be deleted. Both costs are log powers by $\sum_{q\le N}(\log q)/q\le\sum_{n\le N}(\log n)/n\ll L^2$ and $\sum_{q\mid N}\log q\le L$. Apply the ordinary prime number theorem to endpoints bounded by $N/k$, bounding endpoints below $(N/k)^{1/2}$ trivially. This gives the displayed uniform error on all intervals.

With $j=a$ or $k$ the transfer errors to the actual samples are bounded by a constant times
$$
 L^2(H/j+1)+L^2(M/j+1)+L^4\sqrt{N/j+1}
 +1_{j\ {\rm is\ the\ slope}}\,ML^2 .
$$
The last term is for replacing $P(q)$ by $A(q)$ at the old points $q\le M$. A forced deletion at $N-s$ and a changed inner weight at $s$ are two separate effects. Because $M<\exp(L^{1/3})$, $H/N\le L^{-i}$ and $N/j\ge N^\delta$, these errors are $O_{B,\delta}(N/(jL^B))$ eventually for every fixed $B$. The uniform selection argument in §3 applies without modification. This proves (3) with $b=1$ in the full-parity case, and then the diagonal (4) follows from (2). No additional growing-modulus claim is needed for this variant.
