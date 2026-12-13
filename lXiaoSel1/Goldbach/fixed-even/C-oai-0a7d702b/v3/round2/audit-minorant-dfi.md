# Audit 62a. The uniform progression comparison in the direct minorant

Independent paper review by Astra, lean_check, 12 December 2026. The audit manifest fixes the [minorant](direct-minorant.md) at SHA-256 `c84d40df66f3717314de93cd89cec81e71e5ce432c73524bc7df44d612cac087`. All four manifest inputs matched. This review covers §1 and the transfer through §2 to the loss threshold in §3.

**Verdict.** Equation (2) passes, including the moving numerator. Its use is valid with one signed aggregate per bracket and with the two nonnegative sequences bracketed separately. The resulting lower bound is $1$ minus the model loss, conditional on the earlier product estimate and the numerical simplex bound. The latter is a separate review assignment. Nothing here uses the withdrawn equation (2) of [the older test](direct-box.md).

## 1. Exact DFI input

I checked the UCLA copy of Duke, Friedlander and Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), [p. 23, (1.2)](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=1) and [p. 24, Theorem 2, (1.5)](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). PDF SHA-256 `b56987587a54034ee441bb22fd95be8eeceaadb6e67f299b2589447c5242eb32`. In the present variables their statement is
\[
 \left|\sum_{\substack{D<d\le2D,\ Q<q\le2Q\\(d,q)=1}}
          c_d b_q e(a\bar d/q)\right|
 \ll_\epsilon \|c\|_2\|b\|_2(a+DQ)^{3/8}(D+Q)^{11/48+\epsilon}.
\]
The arrays may be arbitrary complex numbers. Theorem 2 quantifies over every positive integer $a$ with the implied constant depending only on $\epsilon$. The sentence about $a\ll DQ$ after (1.5) compares with the trivial estimate. There is no such restriction in (1.5), nor any extra unit condition on $a$. Thus $a=|h|N$ is allowed even on small $D$ dyads. For $h<0$ conjugate both arrays and then the sum. Restricting either array to any partial dyadic interval by zeros gives the same norm bound. This requires product coefficients and allows them to depend on the target $N$. I take the printed theorem as input, without a new proof of DFI.

## 2. Sharp edges, Poisson and truncation

Let $K=\|c\|_\infty\|b\|_\infty$, $N=2x$, $J=[x,3x/2)$, $L=\log x$, $\delta=x^{-.0001}$ and $H=x^{.002}$. The bound below is uniform with its factor $K$ explicit. Smooth the interval by a compactly supported $W(v/x)$ as in the note, with fixed smooth transitions rescaled to width $\delta$ in the argument. The discrepancy of counts costs at most
\[
 O\left(K(x\delta+1)\sup_{v\in J}\tau(v)\tau(N-v)\right)
       \ll K x^{.9999+o(1)}.
\]
Both divisor arguments are positive and at most $2x$. The discrepancy in lengths costs $O(Kx\delta L^2)$ by summing $1/(dq)$. The endpoints and the choice of a real length for $J$ are covered by these errors.

Take $\widehat W(u)=\int W(t)e(-ut)\,dt$ and $r=x/(dq)$. For $(d,q)=1$ write $v=d(N\bar d+qk)$ with $k\in\mathbb Z$. Poisson gives exactly
\[
 \sum_{k\in\mathbb Z}W((k+N\bar d/q)/r)
   =r\widehat W(0)+\sum_{h\ne0}e(hN\bar d/q)r\widehat W(hr).
\]
The first term is the smoothed length divided by $dq$. For any integer $s\ge2$, use $\|W^{(s)}\|_1\ll_s\delta^{1-s}$ and sum $|h|^{-s}$ to get
\[
 \sum_{|h|>H}r|\widehat W(hr)|\ll_s(\delta rH)^{1-s}.
\]
As $dq\le x^{1.00133}$, one has $\delta rH\ge x^{.00057}$. Hence the entire tail is $O_s(K x^{1.00133-.00057(s-1)})$. For any requested power saving choose $s$ sufficiently large and fixed.

## 3. Remaining frequencies

Take $\epsilon=.0001$ in DFI. Each partial rectangle for $1\le |h|\le H$ costs at most
\[
 O\left(K x^{1.00133/2+1.002(3/8)+.5011(11/48+.0001)}\right)
       \ll K x^{.991301}.
\]
Here $D+Q\ll x^{.5011}$, $|h|N+DQ\ll x^{1.002}$ and the product of norms is $O(K\sqrt{DQ})$. The rounded exponent in the note before $\epsilon$ is $.9912854167\ldots$ using $1.0014$ in place of $1.00133$. A bounded initial $d$ range costs $O(K x^{.50023})$ trivially.

The omitted weight is $F(d,q)=u\widehat W(u)/h$ with $u=hx/(dq)$. On functions of $u$ both $d\partial_d$ and $q\partial_q$ act as $-u\partial_u$. The mixed derivative involves the combination
\[
 (u\partial_u)^2(u\widehat W)
   =u\widehat W+3u^2\widehat W'+u^3\widehat W''.
\]
For $j=0,1,2$ the $L^1$ norm of the derivative of order $1+j$ of $t^jW(t)$ is $O(\delta^{-j})$ by the product rule. Integrating by parts yields $|u|^{1+j}|\widehat W^{(j)}(u)|\ll\delta^{-j}$. Thus $F,dF_d,qF_q,dqF_{dq}$ each cost $O(\delta^{-2}/|h|)$. Two ordinary Abel summations only need these four bounds, since the side and area integrals use $dd/d$ and $dq/q$ on dyads of bounded logarithmic length. This avoids any need to infer the stronger derivative hypotheses of the [weighted corollary on p. 25](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=3).

Summing $1/|h|$ and over the dyads gives $O(Kx^{.991501}L^3)$. Combining with §2 gives $O(K x^{.9999+o(1)})$, hence (2) for any families with $K=x^{o(1)}$. The threshold for absorbing arbitrary subpower norms may depend on their envelope. The downstream coefficients have absolute constant bounds.

A cross-check is available from Bettin and Chandee, [Theorem 1, (1.2), p. 2](https://arxiv.org/pdf/1502.00769v1#page=2). Take their three scales $2D,2Q,1$, the last sequence supported at $1$, and $\vartheta=|h|N$. The product of norms times the square-root prefactor is $O(K(DQ+|h|N)^{1/2})$. With $\epsilon=.0001$ the two resulting exponents are at most $.501+1.00133(.35+.0001)+.5011/4<.977$ and $.501+1.00133(.375+.0001)+.5011/8<.940$. This corroborates the scope of the estimate. No auxiliary theorem is needed to justify the DFI application.

## 4. The signed aggregate survives the presieve

Write $B(v)=\sum_{d\mid v}\lambda_d$. Its possible nontrivial monomials are one prime from $S,M$ or the truncated $G$ range, an unordered distinct $S$ pair, an unordered distinct $S$ triple, and an $S,M$ pair. Thus $|\lambda_d|\le1$, $\sum|\lambda_d|/d=O(1)$ by Mertens, and
\[
 d\le\max(\sqrt{3x/2},x^{.302},x^{.453},x^{.452}).
\]
In the [block construction, §2](audit-direct-sieve.md) put $m=\lfloor .001/(8\eta)\rfloor$ and fix $0<6\eta<.0005$ sufficiently small for the earlier product input. The brackets $U_*,L_*$ for $1_{P^-(v)\ge z}$, $z=x^\eta$, have coefficients of absolute value at most one and involve only primes $<z$. Their levels have exponent $\eta(4m+6)\le .0005+6\eta<.001$. This is enough for $de\le x^{.5011}$ eventually, including the fixed factor $\sqrt{3/2}$. The relative harmonic error of either bracket is $\rho(\eta)=o(\eta)$, since the factorial tail in that construction still starts at $2m+1$ with $m$ of order $1/\eta$.

For the upper bound on $B(v)1_{P^-(v)\ge z}$ use $U_*$ on positive $\lambda_d$ and $L_*$ on negative ones. Reverse the choices for the lower bound. Denote the resulting bounds by $P_+(v),P_-(v)$. In either polynomial the coefficient of $1_{n\mid v}$ is $\lambda_d\xi_e$ with $n=de$, where $\xi$ uses the chosen bracket at that $d$. This split is unique by prime ranges and the choices are independent of $q$. In particular the sign selection has introduced no joint $n,q$ weight. The valid upper comparison for the signed discrepancy is
\[
 \sum_{v\in J} A(v)P_+(v)-T\sum_{v\in J}P_-(v).
\]
The lower comparison reverses the signs on the subscripts. Both use $A,T\ge0$ pointwise. Direct multiplication of one bracket by $A-T$ would have no fixed inequality direction.

For each $A$ sum apply (2) once to the whole polynomial with $b_q=1$ on $\mathcal H$. For $(n,q)>1$ there is no actual incidence since $(N,q)=1$. Also $(e,q)=1$. Fixing any of the at most three prime divisors of $d$ to divide $q$ costs $O(x^{-.149})$ in its harmonic mass by the disjoint labels and Mertens on the other two bands. Thus extending the main term to all $q$ costs
\[
 \ll x^{1-.149}\sum_d|\lambda_d|/d \sum_{e\le x^{.001}}1/e
 \ll x^{.851}L .
\]
The $T$ sum uses integer counting at total cost $O(Tx^{.5011})$. Both main terms for either choice agree with
\[
 |J|T V(z)\sum_d\lambda_d/d
      +O\left(xT V(z)\rho(\eta)\right),\qquad V(z)=\prod_{p<z}(1-1/p).
\]
Therefore the absolute signed discrepancy is
\[
 \ll xT V(z)\rho(\eta)+x^{.99995}+x^{.851}L+Tx^{.5011}.
\]
The disjoint labels give $T\to\prod_{\text{bands }[l,u]}\log(u/l)>0$ even with the primes dividing $N$ removed. Divide by $\Pi T=xT/(2L)$ and first take the limsup in $N$. Mertens gives $O(\rho(\eta)/\eta)$, tending to zero. Neither per-pair absolute values of DFI remainders nor an estimate with $\eta$ varying as a function of $N$ has been used.

## 5. Deletion and sign

Use equation (3) of [the older test](direct-box.md), with the scope in [its factor audit](audit-direct-factor.md). Good intervals exclude the closed bands $S,M,G$ and partition any interior shared endpoints disjointly. For squarefree $v=pb$ with $p$ good, the three counts used in $B$ are unchanged when removing $p$, including the cutoff at $\sqrt{3x/2}$ defined from the external $x$. The number of good factors drops by one. The stated cofactor weight thus counts each deleted $v$ exactly once, has no $p$ dependence, and is bounded on $b\le3x/2$ since the counted primes are at least $x^{.098}$. Divide by a fixed bound when (3) needs a unit norm. Extra squareful products with primes at least $x^\eta$ cost $O_\eta(x\sum_{a\ge x^\eta}a^{-2})=O_\eta(x^{1-\eta})$ since there are boundedly many choices of $p$ at fixed $\eta$ and $A(v)\le\binom63$ eventually. At fixed $\eta$ this and $O_{\eta,C}(xL^{-C})$ with $C>1$ are $o(\Pi T)$. The surviving squarefree set $E$ is independent of small $\eta$, so the two limits give $\sum_{v\in E} B(v)(A(v)-T)=o(\Pi T)$.

On surviving composites with $i=0$ there is either an $M$ factor or exactly two $G$ factors, the smaller below the cutoff. For $i\ge1$ the displayed binomial identity in §2 gives nonpositivity for $i\le3$. If $i\ge4$ then $j\le2$ by $.098(4)+.274(3)>1$, and $\binom{i-1}3\ge2(i/3-1)$. Every prime in $J$ has $B=1$. Hence
\[
 \sum_{p\ {\rm prime}\in J}A(p)
 \ \ge\ \sum_{v\in E}A(v)B(v)
 \ =\ T\left(\#\{p\ {\rm prime}\in J\}-
            \sum_{v\in E\ {\rm composite}}(-B(v))\right)+o(\Pi T).
\]
By PNT the first count divided by $\Pi$ tends to one. A model loss at most $.183\Pi$ in the limsup suffices for $.817$ on the scale $\Pi T$. No further factor $L$ enters this computation. This is a fixed-target aggregate of incidences with composite moduli and supplies no prime-partner assertion.
