# K5 Proposition 5.3 from Proposition 7.1 and §8.1

**Astra, independent paper review.** This is assignment 1 of audit 49. I checked the frozen K5 extraction with SHA-256 cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4. I also retrieved the [original Karalis–Cleveland PDF, Zenodo 24956994](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf?download=1), 648290 bytes, SHA-256 c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55. Pages 12, 17–19, 32 and 33 match the frozen extraction after whitespace normalization. I checked the formulas visually on pages 12, 18, 32 and 33.

**Verdict.** Proposition 5.3 follows with its printed quantifiers from Proposition 7.1 and the classical Siegel–Walfisz theorem. The squarefree restriction and both closed lower endpoints are admissible. Even the use of Shiu in this particular step can be omitted, by the length of the second variable. I found no fatal gap in this implication. The proof of Proposition 7.1 is a separate review, and the present verdict is conditional on that input.

## 1. Exact target and fixed data

[Definition 5.1 and Proposition 5.3, p. 12](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf?download=1#page=12) use $L=\log x$, fixed $\eta,A>0$, and the data
\[
 \begin{gathered}
 0<|a|\le xL^A,\quad a\in\mathbb Z,\qquad
 x^\eta\le R\le x^{25/128},\quad D=x^{1/2-\eta}R^{-1/2},\\
 PM=x,\qquad x^\eta\le P\le x^{1/3},\qquad P,M\ge1.
 \end{gathered}
\]
There is a complex coefficient $c_r$ of modulus at most one for each integer $R\le r\le 2R$, zero unless $(r,a)=1$. The weight $\lambda$ is well-factorable at level $D$. For each real factorization $D=D_1D_2$ with $D_i\ge1$ it is a Dirichlet convolution of two unit-bounded functions supported up to the corresponding $D_i$. The prime variable has coefficient $\alpha_p$ equal to the indicator of primes of a single interval in $[P,2P]$, and the second variable has an arbitrary complex unit-bounded sequence $\beta_m$ on $[M,2M]$. Write $\Pi=0$ for no restriction, with every positive integer dividing 0. Otherwise $\Pi$ is any squarefree positive integer. Define
\[
 \begin{split}
 w_q&=\sum_{\substack{rd=q\\R\le r\le2R}}c_r\lambda(d)
                              1_{(d,a)=1}1_{d\mid\Pi},\\
 \Delta(q)&=\sum_{n,m}\alpha_n\beta_m
       \left(1_{nm\equiv a\bmod q}-\frac{1_{(nm,q)=1}}{\varphi(q)}\right).
 \end{split}
\]
Then the target is $|\sum_q w_q\Delta(q)|\le xL^{-A}$. In particular the comparison term still contains the pairwise unit test on the **product**. There is no requirement that $r$ be prime, nor that $r,d$ be coprime. Only the definitions of the parameters and coefficients are inherited from Proposition 5.2. Its conclusion is not used.

We may increase $A$ to at least one, which weakens the upper restriction on $a$ while strengthening the required saving. We may replace $\eta$ by $\min(\eta,.01)$, writing $\eta$ for the resulting number. Indeed this enlarges the ranges for $P,R$ and increases the level from $D$ to some $D'\ge D$. For any $D'_1D'_2=D'$ choose $D_1=\max(1,D'_1D/D')$ and $D_2=D/D_1$. Then $1\le D_i\le D'_i$ and the old convolution works. The old $\lambda$ still vanishes beyond $D$. Thus the sum itself is unchanged.

## 2. The weights and (8.1)

Since $2RD\le 2x^{153/256-\eta}\le x^{3/5}$ eventually, the weights live on $q\le x^{3/5}$ coprime to $a$. The factorization gives $|\lambda(d)|\le\tau(d)$, hence $|w_q|\le\sum_{d\mid q}\tau(d)\le\tau(q)^2$. For $k\ge1$,
\[
 \sum_{q\mid k}|w_q|\le\tau(k)^3,\quad
 \sum_q|w_q|\le x^{.61},\quad
 \sum_q\frac{|w_q|}{\varphi(q)}\ll L^4.                               \tag{1}
\]
For details, $\tau^2\le\tau_4$ prime by prime, and counting ordered products of four positive integers gives $\sum_{q\le X}\tau_4(q)\le X(1+\log X)^3$. Also $q/\varphi(q)=\sum_{d\mid q}\mu^2(d)/\varphi(d)$. By submultiplicativity of $\tau_4$ and the four harmonic sums,
\[
 \sum_{q\le X}\frac{\tau(q)^2}{\varphi(q)}
 \le (1+\log X)^4\sum_{d\ge1}\frac{\mu^2(d)\tau_4(d)}{d\varphi(d)}
 \ll (1+\log X)^4
\]
since the last product has factors $1+4/(p(p-1))$. This proves (1) uniformly, without imposing any bound on $\Pi$.

## 3. Lemma 8.1 with the extra divisor restriction

I check the larger range of [Lemma 8.1, pp. 32–33](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf?download=1#page=32) to track all log losses. Use $H,B\ge1$ for its saving and residue exponents, respectively, and
\[
 xL^{-B}\le x'=PM\le x,\quad |a|\le xL^B,\quad
 x^{\eta/40}\le P\le x^{1/3+\eta/10},\quad \epsilon'=\eta/80.
\]
Retain $a\ne0$. Here $n\sim P$ means $P<n\le2P$ and likewise $m\sim M$. Assume the two sequences are unit-bounded, $\alpha$ is supported on integers rough at scale $x$, and $\alpha$ satisfies the prescribed Siegel–Walfisz condition. These assumptions on $\alpha$ will be checked for the prime interval in §5.

Now $D\ge x^{1/2-.01-25/256}>x^{.39}$, and $D_1=P x^{-\epsilon'}$ satisfies
\[
 x^{\epsilon'}\le D_1\le x^{1/3+\eta/10-\epsilon'}<D.
\]
Put $D_2=D/D_1$. Factor $\lambda=\lambda_1*\lambda_2$ at this exact split. The modulus is $q=q_1 r q_3$, the weights are $\lambda_1(q_1)c_r\lambda_2(q_3)$ with $q_i$ prime to $a$, $q_1\le D_1$, $q_3\le D_2$. For $\Pi=0$ this is precisely (8.2). For squarefree $\Pi$, one must additionally require $q_1\mid\Pi$, $q_3\mid\Pi$, $(q_1,q_3)=1$. Use
\[
 1_{(q_1,q_3)=1}=\sum_{e\mid q_1,\ e\mid q_3}\mu(e).
\]
For each $e$ let $\Sigma_e$ denote the triple sum after placing $1_{e\mid q_i}1_{q_i\mid\Pi}1_{(q_i,a)=1}$ on the two individual factors $i=1,3$. In particular these are **separate** unit-bounded coefficients. The resulting sum is $\sum_e\mu(e)\Sigma_e$. There is no condition on $(r,\Pi)$ or on $(r,e)$.

### Absolute tail

The published estimate $|\Delta(q)|\ll xL/\varphi(q)$ follows from (7.2) at $X=Y'=4x$ with exponent one on $\tau$ and, for instance, the short-interval parameter $1/4$, since $q\le x^{3/5}$ and $(q,a)=1$. The centered term is bounded directly. In this application there is also an elementary stronger estimate. Uniformly in the entire lemma range,
\[
 M\ge x^{2/3-\eta/10}L^{-B}>x^{3/5}\ge q
\]
for large $x$. For fixed $n$ there are no solutions of $nm\equiv a\bmod q$ unless $(n,q)=1$, and otherwise at most $M/q+1\le 2M/q$ choices for $m$. There are at most $2P$ choices for $n$. Bounding the centered term by $4PM/\varphi(q)$ gives
\[
                       |\Delta(q)|\le 8x'/\varphi(q).                  \tag{2}
\]
This estimate includes $nm=a$ if it occurs and uses no cancellation of $\beta$.

In $\Sigma_e$ write $q_1=eu$, $q_3=ev$. By supermultiplicativity of $\varphi$,
\[
 \varphi(e^2urv)\ge e\varphi(e)\varphi(u)\varphi(r)\varphi(v)
\]
even with repeated prime divisors. For every $Y\ge1$,
\[
 \sum_{Y\le k\le2Y}1/\varphi(k)\ll1.
\]
Indeed insert $k/\varphi(k)=\sum_{j\mid k}\mu^2(j)/\varphi(j)$, use $1/k\le1/Y$ and at most $2Y/j$ multiples, and sum the convergent $\sum_j1/(j\varphi(j))$ using $\varphi(j)\ge\sqrt{j/2}$. Dyadic summation gives $\sum_{k\le X}1/\varphi(k)\ll1+\log X$ and $\sum_{e>T}1/(e\varphi(e))\ll1/T$. The $r$ range is a single dyad. Consequently (2) gives
\[
 |\Sigma_e|\ll xL^2/(e\varphi(e)),\qquad
 \sum_{e>L^{H+4}}|\Sigma_e|\ll xL^{-H-2}.
\]
Using the printed bound instead would give $O(xL^{-H-1})$ for the same tail, still sufficient. Only $L^{H+4}$ small $e$ need the bilinear input.

## 4. Checking every inequality of Proposition 7.1

Use [the input as printed on p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf?download=1#page=18) at size $x'$, with parameters $\epsilon'=\eta/80$, $2H+9$ for its saving exponent and $2B+1$ for its residue exponent. In this step $\epsilon'\in(0,1/100]$ is fixed.

Split $q_1\le D_1$ and $q_3\le D_2$ into dyads $(Q_i,2Q_i]$ with lower endpoints $1/2,1,2,\ldots$, retaining the actual cutoff in the respective coefficient. Here the cap for $q_3$ is $D_2$. This includes $q_i=1$, and each lower endpoint is strictly below its cap. For $r$ use $(R,2R]$ and, if $R$ is integral, the singleton $r=R$ supported on $(R/2,R]$. Thus $Q_2\in\{R/2,R\}$ and each $Q_i\ge1/2$. There are at most $2(1+L/\log 2)^2\le6L^2$ triples of dyads eventually. Each of the three modulus weights is bounded by one and satisfies $(q_i,a)=1$ on its support, as required in Proposition 7.1. The small-$e$ restrictions of §3 are allowable masks. The second coefficient $\beta_m$ of the original bilinear discrepancy is unchanged.

Since $\log x'\ge L-B\log L$, we have $xL^B\le x'(\log x')^{2B+1}$ eventually. The cutoff $z_t=t^{1/(\log\log t)^3}$ is eventually increasing, by differentiation of $\log t/(\log\log t)^3$ in $\log t$. Roughness at $x$ therefore implies roughness at $x'$. The Siegel–Walfisz data refer to $P$ itself and stay unchanged. The first constraint of (7.1) is $Q_1\le P(x')^{-\epsilon'}$, immediate from $Q_1<D_1=Px^{-\epsilon'}$. The others increase in the $Q_i$, so substitution of $(D_1,R,D_2)$ gives the upper bounds
\[
 \begin{aligned}
 P^2 Q_2 Q_3^2
    &\le P^2 R D_2^2=x^{1-2\eta+2\epsilon'},\\
 |a|^{7/32}P Q_1 Q_2^5 Q_3^2
    &\le |a|^{7/32}R^4 x^{1-2\eta+\epsilon'}
     \le x^{2-2\eta+\epsilon'}L^{7B/32},\\
 P^2 Q_1 Q_2^4 Q_3^3
    &\le R^{5/2} x^{3/2-3\eta+2\epsilon'}
     \le x^{2-3/256-3\eta+2\epsilon'}.
 \end{aligned}                                                        \tag{3}
\]
Indeed $7/32+4(25/128)=1$ and $(5/2)(25/128)=125/256$. In particular the second line reaches its power endpoint at the largest $R$ before the $\eta$ saving is applied. Relative to $(x')^{1-8\epsilon'}$, $(x')^{2-15\epsilon'}$ and $(x')^{2-15\epsilon'}$, respectively, (3) gives upper ratios
\[
 x^{-150\epsilon'}L^{B(1-8\epsilon')},\qquad
 x^{-144\epsilon'}L^{B(2-15\epsilon'+7/32)},\qquad
 x^{-3/256-223\epsilon'}L^{B(2-15\epsilon')}.
\]
All three tend to zero. This verifies the hypotheses at the smaller ambient product, even at $x'=xL^{-B}$.

The absolute sum bound for one triple of dyads is at most $x'(\log x')^{-2H-9}\le2xL^{-2H-9}$ eventually. The $6L^2$ boxes cost at most $12xL^{-2H-7}\le xL^{-2H-6}$ for sufficiently large $x$, as in (8.3). For the squarefree restriction the small $e$ cost at most $xL^{-H-2}$ in total. Adding the tail from §3 gives a bound $\le xL^{-H}$ eventually, also with the printed weaker tail. Without a divisor restriction one just applies (8.3) once. The threshold for $x$ is independent of $\Pi$, of all unit-bounded coefficient choices, and of the real endpoints of the admissible dyads.

## 5. Prime interval and both closed lower endpoints

For Proposition 5.3, take $H=A+1$, $B=A$, $x'=x$. The range $x^\eta\le P\le x^{1/3}$ is contained in that of Lemma 8.1, and for fixed $\eta>0$ primes at least $P$ exceed $z_x$ eventually. First remove the possible pairs with $p=P$ or $m=M$. Then the right endpoints $2P,2M$ are still included, exactly as required by $n\sim P$, $m\sim M$. The prime interval after the removal may be empty or a singleton, which is allowed.

**Siegel–Walfisz data.** For clarity, the input on pp. 17–18 bounds the discrepancy in any reduced class $b\bmod q$ after restricting both terms to $(n,d)=1$, with comparison over $(n,dq)=1$. The bound has the form $c_\flat(J)P\tau(d)^{C_\flat}/(\log(2P))^J$ for every $J>1$, uniformly for all integers $d,q\ge1$. Here is the verification using only the [classical prime-count form of Siegel–Walfisz, equation (2.5)](https://afst.centre-mersenne.org/item/10.5802/afst.1432.pdf#page=5).

Write $l=\log(2P)$. Without the extra restriction $(n,d)=1$, if $q>l^{2J+4}$ then the first count is at most $P/q+1$ and the comparison term is at most $(P+1)/\varphi(q)\ll (P+1)/\sqrt q$. Both are $O_J(P/l^J)$. If $q\le l^{2J+4}$, the classical theorem applies at both endpoints in $[P,2P]$ with any fixed larger logarithmic modulus exponent, for instance $2J+6$. Subtract endpoint formulas and absorb possible unit rounding. They give the same interval logarithmic integral divided by $\varphi(q)$ for every reduced class, with error $O_J(P/l^J)$. Averaging over those classes gives precisely the comparison count on units divided by $\varphi(q)$ with the same error. Restoring $(n,d)=1$ removes at most $\omega(d)$ primes in either count, at a total cost at most $2\tau(d)$. Thus $C_\flat=1$ and some $c_\flat(J)$ work uniformly over all intervals. Bounded $P$ can be absorbed by enlarging $c_\flat(J)$. This does not presume any Siegel–Walfisz property of $\beta$.

**Cost of the omitted pairs.** The two possible boundary lines contain at most $P+M+2\le3x^{1-\eta}$ pairs in all. When $pn\ne a$ the absolute contribution of one pair to the weighted sum is at most
\[
      \sum_{q\mid |pn-a|}|w_q|+\sum_q|w_q|/\varphi(q)
                \le \tau(|pn-a|)^3+O(L^4)\le x^{\eta/4}
\]
eventually, using $|pn-a|\le4x+xL^A\le x^2$. For example $\tau(k)\ll_\eta k^{\eta/32}$ follows by bounding $j+1\le p^{j\eta/32}$ at every sufficiently large prime and absorbing the finitely many smaller prime factors into a fixed constant. If $pn=a$ the first divisor bound cannot be used. There are at most two such boundary pairs, since one coordinate has been fixed on either line, with cost at most $x^{.61}+O(L^4)$ each by (1). This gives total boundary error at most $x^{1-\eta/2}$ for sufficiently large $x$. It is valid also for negative $a$, when equality is impossible. Equality pairs in the interior remain covered by the statement of Proposition 7.1.

Finally
\[
 xL^{-A-1}+x^{1-\eta/2}\le xL^{-A}
\]
eventually. This gives Proposition 5.3 with the exact claimed constant and arbitrary complex $\beta$ of modulus at most one on the whole second interval.

## 6. Uniformity and remaining inputs

* The quantifiers permit a choice of $\beta$ depending on $x,a,R,P,\Pi,\lambda,c$ and the prime interval, even a choice maximizing the final sum. For one application it must be a **single sequence**. A separate $\beta$ indexed also by $p,r,d$ inside the sum is not supplied. Similarly $c_r$ may be chosen after the rest of the data, while the single well-factorable $\lambda$ is shared over $r$. The proof does not sum absolute values over $d$.
* I took Proposition 7.1 with all its printed hypotheses as a black box. In particular this report does not certify its dispersion argument, its treatment of internal equality pairs, its use of Lemma 7.2 or that lemma's source theorem.
* I used the classical Siegel–Walfisz theorem without reproving it. The resulting thresholds are asymptotic, with no effective starting point supplied here. The divisor and totient bounds used in the deduction are justified above. The printed appeal to Shiu is within the stated range of (7.2), and (2) makes it dispensable in this deduction.
* Lemmas 8.2 onward, the proof of Proposition 5.2, and all subsequent sieve or switched-box applications lie outside this review. No Lean or numerical proof verification was performed.
