# Both Liouville signs with a skew prime-or-semiprime source and a rough partner

Internal author result, batch 144. Write $m+n=N$, with $N$ prescribed even, $m$ in an interval in $[x,2x]$ of length $Y\asymp x\asymp N$, and $n\asymp x$ throughout. Put $L=\log x$,

    S(N) = 2 product_(p>2) (1−1/(p−1)^2) product_(p|N,p>2) (p−1)/(p−2),
    H = S(N) Y/L²,  b = 5999/10000,  β = 64/451,  T = b/(1+b).

Let E consist of the primes and the integers $rq$ for distinct primes $x^β<r<q$ satisfying $r≤q^b$. For each prescribed sign of the Liouville function, at least **0.024 H** of the decompositions have $m∈E$, $P^-(n)>x^{7/250}$, $n$ squarefree, and that sign on $n$, for every sufficiently large even $N$. At cutoff $x^{1/40}$ the lower bound is **0.33 H**. Constants implicit in centrality are fixed. At both cutoffs the partner can have many prime factors. The Goldbach target at exponent 1.5999 remains open.

## The signed progression row at a fixed even total

For $d|n,e|m$, let $g=(d,e)$. There are no solutions unless $g|N$. In the admissible case set $n=dk$. The integer $k$ occupies the residue $(N/g)(d/g)^{-1}\bmod e/g$, and $λ(n)=λ(d)λ(k)$. For fixed exponents $D+2E<1$, summed absolute signed discrepancies on $d≤x^D,e≤x^E$, including any fixed divisor-power coefficient, are $O_A(x/L^A)$. Here and below zero signed mean refers to the entire signed integer progression.

Indeed for fixed $d,g$ write the residue's common divisor with its modulus as $h$ and extract $h$ from $k$. The remaining reduced modulus is at most $x^E/(gh)$, below the square root of $x/(dh)$ by a fixed power. The latter scale is polynomially large since $D+E<1$. Apply Bombieri–Vinogradov for Liouville on this scale, uniformly in interval endpoints and residue. Restoring divisor weights costs logarithms by Cauchy–Schwarz, a trivial progression bound and divisor moments. The $h$-sum costs at most a logarithmic power by summing divisor weights divided by $h$, the $g|d$ sum costs a divisor power, and the $d$-sum with weight $1/d$ costs logarithms. For unsigned counts the integer CRT gives $Y/[d,e]+O(1)$ on the admissible classes, and $D+E<1$ absorbs those errors. Thus each sign selector $(1±λ(n))/2$ has one half the ordinary CRT main term. Granville–Shao, *Bombieri–Vinogradov for multiplicative functions, and beyond the $x^{1/2}$-barrier*, Theorem 1.1(b), gives the Liouville row from ordinary prime BV and the Siegel–Walfisz estimate for Liouville. See also Appendix A of [Aquila, Hexagon 2611.01153v1](https://hexagonmath.org/pdf/2611.01153v1). No estimate on the sequence of shifted primes is used in this cancellation.

## Joint sieve and singular factor

Use $D$ for the exponent on $n$ and $E'$ for the sieve level on $m$ (distinct from the source population E). Reserve $10^{-6}$ in $D+2E'$. Let $w=x^κ$. First sieve the pair at all primes through $w$ using the dimension-two fundamental lemma at level $x^a$, where $2a<10^{-6}$ and $κ/a$ is sufficiently small. Its local number of roots is two for $p∤N$ and one for $p|N$, including 2. A squarefree small modulus expands into at most $2^{ω(h)}$ disjoint CRT assignments, with its portion of the level costing at most $2a$. The upper and lower small-prime main factors approximate the Euler product to any predetermined relative precision by fixing $κ/a$ sufficiently small.

Above $w$, one-dimensional linear sieves on the two respective coordinates terminate at $x^δ,x^v$. We may omit primes $p|N,p>w$ with total counting error $O(x^{1-κ}\log x)$, also with fixed divisor powers absorbed into $x^{o(1)}$. A common medium prime in both coefficients would be CRT-incompatible when $p∤N$. Its fictitious independent contribution, in absolute value, costs $O(Y\log^{O(1)}x\sum_{p>w}p^{-2})=o(H)$. The product of the small-prime factor and the two medium factors is consequently asymptotic to $S(N)e^{-2γ}/(δ v L²)$, uniformly for the fixed cutoffs. The factor at 2 is $1/2$ versus the independent $1/4$.

Use the three-term vector inequality $L_0U_nU_m+U_0L_nU_m+U_0U_nL_m-2U_0U_nU_m$, where each $U$ is a nonnegative upper bracket. The selector for the prescribed sign is nonnegative. With $F,f$ the dimension-one linear sieve functions this gives the following lower coefficient in units of H, up to an arbitrarily small fixed loss,

    e^(−2γ)/(2δv) [ f(D/δ) F(E'/v) + F(D/δ) f(E'/v) − F(D/δ) F(E'/v) ].

The upper coefficient is the same prefactor times $F(D/δ) F(E'/v)$. In the lower bound one may use the quoted upper bounds for the two upper means: after using the lower bounds for the lower means the expression decreases in each upper mean since its partner upper bracket majorizes the corresponding lower bracket. Equivalently apply the vector bound with the actual upper and lower means first, then increase upper means. All weight errors can be made smaller than the final quoted strict margins.

## Physical upper bound for every excluded source shape

Write $u=1/β$. The angular mass of all β-rough sources is $U(u)=uω(u)$, by Buchstab's recursion, while the retained mass is $B=1+\int_β^T dt/[t(1-t)]=1+\log[b(u-1)]$. In these formulas the rank $k$ measure on the product simplex is $dt_1\cdots dt_{k-1}/(k!\prod t_i)$ for labelled factors, with $t_k=1-\sum_{i<k}t_i$. The excluded mass $C=U(u)-B$ includes balanced semiprimes and every rank from three to seven. Localized to the physical interval its unconditioned count is $(C+o(1))Y/L$. The largest possible factor and the boundary $r=q^b$ use the actual product $m$; replacing $log m$ by $L$ moves a bounded angular face by $O(1/L)$. Repeated factors above $x^β$ contribute $O(x^{1-β})$ by the square-divisor count (with harmless lower-order (O(\sqrt x))).

To upper-sieve the partner for each of these shapes, use the distribution of the *full product* to level $D_*=1/2-10^{-6}$. Here is the needed argument, including the range of a large last factor. Cover the original prime variables by multiplicative intervals of ratio $1+1/L$, accepting all boxes meeting the shape and central radial interval. There are only a fixed power of $L$ boxes. The enlarged faces and radial endpoints have $o(1)$ angular or relative radial measure, by boundedness on the compact rough simplex. Successive PNT with arbitrary logarithmic saving on each polynomially long slot evaluates the upper mass. Rank one uses ordinary prime BV. For rank at least two group any one original prime of size $U_1$ against the remaining product of size $V_1$. Both lengths lie between $x^{β/2}$ and $O(x^{1-β/2})$, even at the largest-factor face. Coefficients are bounded by the fixed rank factorial. Separate imprimitive characters of modulus $fj$ into their primitive conductor $f$ and the two coprimality filters against the fixed $j$. On conductors $f\asymp R$, Cauchy and the primitive large sieve, with the $1/φ(f)$ weight, give

    O(x/R + sqrt(x)(sqrt(U_1)+sqrt(V_1)) + R sqrt(x)).

For $L^J≤R≤x^{D_*}/j$ this absorbs arbitrary logarithmic powers, including the sum over $j$ weighted by $1/φ(j)$. For smaller conductors apply Siegel–Walfisz in the original prime slot. Deleting its prime divisors of $j$ costs $O(\log x)$ and its length is polynomial. Principal coprimality restrictions can be removed in the summed main with negligible error: each prime dividing an input product exceeds $x^β$, and the sum of $1/φ(d)$ for moduli divisible by that prime is $O(L/(p-1))$. For the rough-partner sieve use primes coprime to $N$; the density from $1/(p-1)$ on these primes is $S(N)e^{-γ}/(δL)(1+o(1))$, uniformly, with 2 omitted and $p|N$ corrections as above. Such omissions only enlarge the count. This gives the **unsigned** shape charge

    Cδ = C e^(−γ) F(D*/δ)/δ = 2 C A_+(D*/δ)/D*,   A_+(s)=s F(s)/(2e^γ).

It bounds the true two-coordinate count, with either sign discarded only at this subtraction. Further details of the product-distribution estimate are in [small-factor-physical-angular.md](small-factor-physical-angular.md). A prime BV estimate that first fixes the cofactor and only uses the large prime at its shortened scale would give a weaker level. On the final δ-rough partner its squares cost $O(x^{1-δ}+\sqrt x)=o(H)$.

## One source Buchstab step and arithmetic

At $δ=.025$, set $v=β,D=.11223,E'=(1-10^{-6}-D)/2$. Subtracting $C_δ$ from the rectangular lower coefficient gives more than .33013.

At $δ=.028$, first use $v=.059,D=.20243,E'=(1-10^{-6}-D)/2$. Subtract those pairs whose source has least prime $r$ between $x^{.059}$ and $x^β$. A marked source $m=r m'$ uses up twice $log_x r$ in the wedge. The designation as least prime implies $P^-(m')≥r$. For each fixed closed-open log bin $[l,h)$ we weaken this to roughness through $x^l$, dropping equality endpoints at negligible cost. The signed progression proof still applies with the full modulus on $m$ containing $r$. A given full modulus has at most a divisor-power multiplicity, and the local marked density is $1/r$. Prime divisors of $N$, and coincidences with a medium sieve divisor at $r$, are negligible by the same divisibility estimates or the square count. The small-prime roots for $m'$ and $n$ are still distinct for $p∤N r$. Thus, with $D_j+2(E_j+h)=1-10^{-6}$, the upper charge per bin is at most

    2 A_+(D_j/δ) A_+(E_j/l) (h−l)/(D_j E_j l)

in units of H, by Mertens' theorem for the marked primes. The 16,384 rational bins and rational levels in the certificate are fixed before sending $x$ to infinity. Summing fees, then subtracting $C_δ$ on the recovered original β-rough source, gives

| Coefficient | Directed bound |
|---|---:|
| Source rough through .059, prescribed partner sign | ≥95.40547327 |
| Least source prime between .059 and β | ≤61.93320038 |
| Original β-rough excluded source shapes | ≤33.44734252 |
| Remaining | ≥0.02493038 |

The allowance down to .024 absorbs small-sieve approximation and asymptotic errors. mixed-signed-ramp-cert.py encloses the normalized linear-sieve and Buchstab delay functions on a mesh of width 1/65536. It uses monotonicity of $A_+,A_-=sf(s)/(2e^γ),U$ and integer outward rounding on the derivative recursions $A_±'(s)=A_∓(s-1)/(s-1)$ and $U'(s)=U(s-1)/(s-1)$ above their respective initial constant intervals. Every proposed level is rounded to a rational before evaluating the bound. The floating-point explorations mixed-signed-ramp.py and mixed-signed-ramp-buchstab.py suggest cutoffs near .02675 and .02819 for the respective trials. The certified Buchstab cutoff is .028.

## Why this accounting cannot reach .30

A positive direct vector coefficient needs $D>2δ,E'>2β$, since the relevant lower function vanishes through 2 and $f≤F$. It therefore requires $2δ+4β<1$. There is also a limit applying to *any* lower estimate for the original signed rough rectangle if it continues to pay the full unsigned shape charge above. At .18 the negative partner has rank one, three, or five; at .30 it has rank one or three. Use full prime-product BV in the partner and upper-sieve the source to $x^β$. This bounds the total pre-subtraction negative-sign population by

    [2 A_+(D*/β)/D*] [1+J3(δ)+J5(δ)] H + o(H),
    J3(δ) = ∫_(δ to 1/3) log((1−2t)/t) dt/[t(1−t)],
    J5(δ) ≤ max(0,1−5δ)^4/(5! 4! δ^5).

The triple integral orders the least prime first. The quintuple estimate comes from the translated labelled simplex and the denominator $\prod t_i≥δ^5$. The certificate proves bounds 6.55880 at .18 and 4.29722 at .30. Monotonicity bounds the whole interval $[.18,.30]$ by the first value. Throughout $[.18,1/3]$ the adopted charge is at least $4C>6.67185$, since $D_*/δ<3$. At .30 even an exact signed-rectangle lower would require a mean complement price below $4.29722/C<2.577$ per unit angular mass before allowing for any remaining negative triple partners. This comparison is an obstruction to the stated accounting rule. It supplies no lower bound for the actual signed leakage. Paying an upper estimate exploiting the sign and excluded shapes simultaneously remains a different possibility. The rough Goldbach estimates of Ratliff on prime sources likewise do not control that leakage or establish partner primality in the present mixed-source family.
