# Audit 96. Positive affine blocks

Independent paper review by route_design, 12 December 2026. The seven bindings in audit 96 matched. The [reviewed manuscript](positive-graph.md) has SHA-256 bbdffecf154ffc6eebd1d2509d21e789610814e572a2ad1ba093238be1b79936.

**Pass under the cited arithmetic inputs.** The probability and conditional criteria are valid with $W=L^4$. The unrestricted prime first moment and the row model comparison are separate inputs. No arithmetic construction of a low set of sufficient size is proved. Sections 1–3 check the transfer. Section 4 records the offline applicability of the three old statements.

## 1. Actual data and signs

Use $L=\log N$, $H=N/2$, $I=[N/4,3N/4]$, $T=H/L$, $S=\mathfrak S(N)$, $K_q=H/q$. The support has $K_q/2\le k\le3K_q/2<p$ and $k<x=N-qk$ for large $N$. A prime $x$ implies $(k,N)=(k,x)=1$. The prime table $P$ therefore gives precisely the original marked prime row, with the full signed subset sum squared before multiplying by the prime log weight divided by $S$. The original $A_q$ uses $D(k)$ and the unit condition. Neither is to be inserted into the sampled tables.

On prime slopes $k$ one has $k>q$ and $t(k)=\log k/L>\rho$ uniformly. Thus $w^*=\min(1,t(q)/\rho)^2\gg_a1$. Removing the $O(L)$ divisors of $N$ among these primes still gives $B_q\gg_a K_q/L$ by PNT. The reverse bound is [joint (3)](../slopes/joint.md). In particular $1-h_q=K_q/(L^2 B_q)\ll_a1/L$. For the prime mass fix $k=t\ell$ with $\ell$ its largest prime. A nonempty contribution has $K_q/t\gg N^a$. If $(qt,N)>1$, a common prime divides $x$ and is smaller than it. Otherwise the cited two-root bound on $\ell,N-qt\ell$ costs $O_a(SK_q/(t L^2))$, since the additional factors at primes dividing $qt$ have bounded product. Multiplication by $O_a(L/S)$ and summation against the bounded reciprocal mass of $t$ give $u_q\ll_a1$.

The [marked estimate (1)](../scout/marked-prime-errors.md) compares the model sum with $\sum_k w^*_{qk}$. On rough support $D(k)=1+O_a(N^{-a})$ and the nonunits number $O((K_q/N^a+1)L)$. These errors divided by $B_q$ save every logarithmic power. Use the marked estimate with exponent increased by two to obtain the stated uniform model mass.

Write $r_q(F)=\sum_k F_{qk}/B_q$. At a fixed label the intercepts give independent uniform residues even conditional on both slopes. Thus exactly
\[
 \mathbb E Z(F,G)=\sum_q\mu_q
   \left(r_q(F)r_q(G)-B_q^{-2}\sum_k F_{qk}G_{qk}\right).
\]
For $F,G=P,M$ the diagonal is $O_a(L/(S\min B_q))=o_a(1)$ after averaging. [Joint (4)](../slopes/joint.md) gives $\sum\mu_q u_q=(4-G)/3+o_*(1)$ by dividing the two masses in units of $T$. Here the central count $G$ is ordered and $O(1)$. This gives the two equal mixed expectations and the model expectation in (3). At $G=0$, Cauchy gives $16/9-o_*(1)$ for the true product. Subtracting the two mixed means and adding one subtracts $5/3$ in total, leaving the signed lower threshold $1/9$. The order is to fix the margin, choose $a$ sufficiently small, then take $N$ large.

For the change from prime logs to $\Lambda$, write the signed table as $P-M+R$ with $R\ge0$ supported on proper powers. The reflected arguments in a row are distinct. Thus $\sup_q r_q(R)\ll_a\sqrt N L^2/(S\min B_q)=N^{-a+o(1)}$. Majorize the two cross products by $R$ against $P+M$ and include $R$ against itself. The intercept calculation gives the claimed mean absolute bound. Such an error alone would not transfer probabilities as small as (2).

## 2. Single completion and block scales

The labels of each block are distinct modulo $p$ since $2Q<p$. Use normalized Fourier coefficients on the field square. Parseval in $b,d$ turns the centered second moment into the sum over $(h,g)\ne(0,0)$ of
\[
 \mathbb E_{A,C}\left|\sum_q\widehat f_q(h,g)e_p((hA+gC)q)\right|^2.
\]
At $h\ne0$ fix $C$ and extend only $A$ to the field, paying $p/s$ by positivity. Orthogonality gives $\sum_q|\widehat f_q(h,g)|^2$. For $h=0$ use $C$. Summing proves (4), also for different tables at the two positions. No independence between distinct labels is needed.

With $\alpha(P)=1,\ \alpha(M)=1/10$ the separate nonnegative row bounds give $\sum_k F_{qk}^2\ll_a L^{\alpha(F)}B_q/S$. Consequently
\[
 \mathbb E|f_q|^2\le
 \frac{p^2}{B^2 B_q^2}\sum_k F_{qk}^2\sum_jG_{qj}^2
 \ll_a \frac{L^{2+\alpha(F)+\alpha(G)}}{Q^2 S^2}.
\]
Multiply by $O_a(Q/L)$ labels and by $p/s\le Q/D$. Since $D=L^4 W/S^2$, the variance per block is $O_a(L^{\alpha(F)+\alpha(G)-3}/W)$. The exponents are $-1,-19/10,-19/10,-14/5$ for $PP,PM,MP,MM$ respectively. Independent blocks add variances. The mixed products need no independence from one another for the triangle bound on their centered $L^2$ norms.

There are $O(1+D)$ pieces per block. Each discarded piece contains at most $Q/(DL^9)+1$ integers. Even the crude $O_a(L^5/Q)$ per entry from $B_q\ge K_q/L^2$ gives $O_a(L^{-4}+DL^5/Q)$ per block and $O_a(L^{-3})$ overall. This is deterministic and therefore survives conditioning. Both inequalities $D\gg1$ and $D\ll L^8$ hold for large $N$.

## 3. Lower events and conditioning

For the untrimmed nonnegative $Y_i$, each $\mu_i\ll_a1/L$ follows from $\mu_q\ll_a1/q$ and bounded $u_q$. The discarded mass and the loss in the mean lower bound can together be made smaller than $\epsilon/2$. On the low event the total deficit is then at least $\epsilon/2$. With at most $C_0 L$ blocks, those having deficit at most $\epsilon/(4C_0 L)$ contribute at most $\epsilon/4$ in total, even allowing negative deficits. Each remaining deficit is at most $C_a/L$ by positivity. At least $\lceil\epsilon L/(4C_a)\rceil$ blocks must therefore be deficient. Each such event has probability $O_{a,\epsilon}(L/W)$ by the $PP$ variance. At $W=L^4$ the subset union bound and independence give logarithm at most
\[
 C_0L\log2+\lceil\epsilon L/(4C_a)\rceil(-3\log L+O_{a,\epsilon}(1)),
\]
as claimed. This beats $N^{-A_0}$ for any fixed $A_0$. By contrast zero slopes in all full blocks cost $\exp(-\Omega_a(L^2))$ since $\gg_a L$ dyads below $N^{1/4}$ have $\log s\gg L$. A single low seed is insufficient.

On a global subset of probability at least $N^{-A_0}$, conditional mean at most $16/9-2\epsilon$ gives conditional probability at least $\epsilon/(16/9-\epsilon)$ of the low event by Markov. For $\epsilon>8/9$ the mean premise is impossible. For the separate local events use
\[
 \sum_i|\mathbb E(Y_i\mid E_i)-\mu_i|
 \le\sum_i\sqrt{\operatorname{Var}(Y_i)/\Pr(E_i)}
 \ll_a (L^4/W)^{1/2}L^{-\tau/2}.
\]
Thus (6) retains $W=L^4$ from the preceding paragraph. Trimming costs $O_a(L^{-3})$, absorbed for $0<\tau<3$. No lower bound by an inverse power of $N$ on the product of local probabilities follows or is required.

## 4. Offline task-value check

The frozen list labels 27–29 proved. Their exact UTF-8 statement hashes matched the recorded values, beginning 726954d8, d0b0978e and 17ecf60d respectively. This is a statement comparison only.

* **27.** Use $b(q)=B_q$ and the original $B,H,L$. Its full-field mean for one table matches the off-diagonal formula on that law, and its size assumptions follow from the regularizer, the pointwise bounds and $B\gg_a H/L$. It gives a full-field variance for the same table in both slots. It does not give (4) at the restricted slopes or the arbitrary two-variable table energy.
* **28.** Its sample uses $m=\lfloor pQ^{-1/2+\sigma}\rfloor$, $0<\sigma<1/2$. Our $s/m\to0$ even at the lower exponent endpoint since $D\ll L^8$ and $Q\ge N^a/2$. The density loss from restricting both coordinates would discard the gain in (4). Its final abstract aggregation also lacks the independent nonnegative block hypothesis that produces the exponential bound.
* **29.** Take $\sigma=1/4$ so $A,C<s\le\lfloor pQ^{-1/4}\rfloor$ eventually. Its intercepts are $b,d$. Use the valid label and original support conditions in the mask, $c(q,k)=w^*_{qk}$ and the prime log divided by $S$ as the integer table, zero off $I$. Retain $p^2/(BB_q)$ externally. It gives exactly the two masked polynomials and the jump estimate $2+Q(A+C)/p\le2+2D$, hence the needed common partition. Its mean length alone would not pay the discarded mass.

The two useful finite interfaces beyond these three statements are the arbitrary-table single completion and the nonnegative independent-block deficit bound. Within the probability implication the former supplies the per-block variance and the latter upgrades a logarithmic probability loss to (2). Removing either leaves that implication incomplete with these inputs. They do not yield the required joint arithmetic low set or a conditional upper estimate for the prime polynomial values. I would retain that hardest input as open and would not describe these finite steps as a complete decomposition of the prime problem. No new route, task, publication or Lean run was made.
