# One least-prime budget for the two- and three-prime terms

Internal paper argument; no publication, ID, priority or formal-verification claim. The inputs below retain their own paper/source status. This removes an actual part of [LD13's remaining test](../../round90/long-divisors/prices.md) without determining the sign on the whole test.

## 1. The part paid

Fix \(h=2\) or \(-2\) separately. Write \(P=1_{\mathbb P}, H=2\prod_{p>2}(1-(p-1)^{-2}) X/\log^2X\) (product over primes),
\([g]=H^{-1}\sum_{X<n\le2X}g(n)P(n+h)\), and \(B=[P]\). Use the weight
\[
 F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2 .
\]
Write \(V_k(I)=[F1_{\{\mu^2(n)=1,\ \Omega(n)=k,\ \log_X P^-(n)\in I\}}]\), and omit I for the whole layer. Put \(a=.182,\ b=.206,\ c=.265,\ u=2/7\). We prove
\[
 \limsup_X\big(V_2((a,b])+V_3((a,b])\big)<.374572497.                 \tag{1}
\]
For comparison, charging these two pieces separately at the common product-box price \(K=3.243310\) gives .565323934 (rounded upwards). Even after sharing a single least-prime cap, using only the maximum weight of a triple at each least factor gives .375254366. The improvement to (1) is needed to keep the sufficient target in §4 above the ordinary model value at this exact cutoff a.

Use \(x=\log_n p_1\le y=\log_n p_2\le z=\log_n p_3\) in a triple; take \(x=\log_n p_1\) for the smaller of two primes. \(\log_X p_i\) differs by \(O(1/\log X)\). On these squarefree products the weights are, by expansion,
\[
 D_2=4x(1-x),\qquad
 D_2-D_3=
 \begin{cases}4x(z-y)&z\ge1/2,\\2x^2+2(z-y)^2&z\le1/2.\end{cases}       \tag{2}
\]
For fixed x, put \(t=\log(z/y)\) (logarithm of a ratio of **exponents**), so \(z-y=(1-x)\tanh(t/2)\). Then \(0\le t\le \log((1-2x)/x)\) and \(D_3(x,t)\) is nonincreasing, with its two formulas agreeing at \(z=1/2\). Write \(d\xi=dx/(x(1-x))\).

## 2. Three simultaneous upper constraints

Work on the compact band \([a,b]\). The measures below count true hits divided by H, before multiplying by F. Let \(\mu_2\) be any subsequential limit for two factors on x and \(\mu_3\) the simultaneous one for three factors on \((x,t)\). Write \(\pi(x,t)=x\). Then
\[
 \mu_2\le K\,d\xi,\qquad \mu_3\le K\,d\xi\,dt,\qquad
               \mu_2+\pi_*\mu_3\le 4\,d\xi.                           \tag{3}
\]
These are upper bounds, not three independent addends.

* The first two follow from [R76c §§1–2](../../round76/correlation/cap.md) with the true medium-axis extension in [R84c §1](../../round84/lead/joint.md), [LD12 §3](../../round89/long-divisors/riesz.md). Here the extension is important: the displayed R76c statement alone starts at .265. On either product the actual smallest prime in a fixed exponent box has exponent between .182 and .206 up to endpoint errors, hence is a genuine SW axis below \(1/3\), with the other one or two fixed prime factors of bounded convolution multiplicity. Run the **same** positive upper test to .2 on the opposite argument, without a new subtraction. Its original slots, detached offers at positions 2–5 and suffix tests depend on the opposite labels, not on a lower bound .265 for x. In a detached offer with product exponent \(w\in(.2,4/15)\), the other two slots sum to \(d=\min((1-w)/2,1-5w/2)>1/3\) in the interior, admitting \(x-\sigma,d-x-49\sigma\) as in [CI §3](../../round20/sieve/CI-folded.md). Use compact interior restrictions first. Where a modulus and a true input share a prime, the actual odd class is a unit and the principal discrepancy discarded per input after recombination is
\(\ll L^{C'}\sum_{p\mid n}1/p\ll L^{C'}X^{-.182+o(1)}\),
\(L=\log X\), by summing \(\tau(d)^C/\varphi(d)\) over multiples; this is the R84c correction, not a presumption that every input exceeds .2 in every coordinate. The ordinary ordered PNT masses are \(d\xi\) and \(dx\,dy/(xyz)=d\xi\,|dt|\). Fixed boxes then refinement give the first two assertions; ties and all limiting edges cost zero. No factorial is retained on an ordered domain.
* For the last one, **reverse the test**. Start with a genuine prime at \(n+h\), and mark a divisor \(p\mid n\) of exponent x. Impose absence of primes smaller than p on the cofactor. This includes the required two and three layers with their true least prime marked once; further layers can only increase the price. Use the single slot-2 placement of [R84a §2](../../round84/lead/threshold.md), [CI §3](../../round20/sieve/CI-folded.md), now across both sides of .2. Indeed the residual level \(d=(1-x)/2\) is at least .397, with \(2d+x=1,\ 2d+5x=1+4x<2\). The allowed upper cutoff is \(\min(x,d/2)\), approached from below as needed, so the level-to-cutoff ratio belongs to \([2,2.25]\). The dimension-one upper coefficient is exactly \(2/d\) in the limit. This uses the upper polynomial, **not** a lower suffix after the first mark: the descending upper list satisfies the square-prefix tests and fits the two free slots. More explicitly, for a medium HB3 axis \(2\sigma\le v\le1/3+\sigma\), the available slots are \(v-\sigma,d-v-49\sigma\), with the small modulus absorbed in the reserve. Without such an axis the one/two-long-axis treatment of [R27 §3](../../round27/correlation/axis-lower.md) and R84c applies, since \(x+d\le.603<5/8\). Take the same true small presieve, then remove fixed margins and refine. Thus against the mark's \(dx/x\), we pay \(4/(1-x)\), proving the last assertion. The .2 split changes neither this single detached test nor its upper coefficient. No use is made of the unverified strip \(d=.6-x\) for this cutoff.

Each bound is obtained on fixed rectangles or intervals first, on the original dyad with the endpoint convention of R84. Translating n to \(n+h\) in an unsieved true count costs \(O(1)\) endpoints before normalization. Repeated large factors have \(o(H)\) total count. The product bounds give bounded mass on a slightly extended compact band and zero limiting boundary mass there; they justify taking subsequences, replacing the exponent conventions and using continuous weights. There is no need for pointwise upper bounds at an individual prime p.

## 3. A sharp price given just (3)

Set \(r=4/K-1\). On the whole band \(0<r<\log((1-2x)/x)\) and \(e^r<1/(1-2x)\), so \(z<1/2\) for \(0\le t\le r\). Use the common shadow price \(\lambda(x)=D_3(x,r)\ge0\). The contribution of both measures is at most
\[
 \int_a^b\left\{4\lambda+K(D_2-\lambda)
             +K\int_0^r(D_3(x,t)-\lambda)\,dt\right\}d\xi
 =\int_a^b K\left(D_2+\int_0^r D_3(x,t)dt\right)d\xi .                \tag{4}
\]
Indeed only positive excess over \(\lambda\) needs the separate caps. The measures \(K\,d\xi,\ K\,1_{[0,r]}(t)d\xi\,dt\) attain equality among all measures obeying (3); these are not asserted to be integer data. In particular no further improvement follows just by subdividing these same three caps. Substitution of (2) gives exactly
\[
 \begin{split}
 J={}&16(b-a)-2(4-K)\left(\log\frac{1-a}{1-b}-(b-a)\right)\\
    &-2K\big(r-2\tanh(r/2)\big)
                   \left(\log(b/a)-(b-a)\right).
 \end{split}                                                        \tag{5}
\]
The first line alone is the price using \(D_3(x,0)\). The second line saves more than .00068186 from the same integer sample. This proves (1).

## 4. Use the one-sided source only for the unpaid part of the upper weight

Keep [LD13 §§2–3](../../round90/long-divisors/prices.md) with the **original** higher-band coefficient
\(K_h=1215623893230371/375000000000000-.001011851410971\) (the subscript means “high”, not a dependence on direction). Write \(m(s),M(s)\) as there for the unweighted and weighted ordinary three-prime mass with least exponent above s. The weights on the near band \((b,c]\) are \(\ge8b^2\); on \((c,1/3]\), \((u,1/3]\) they are respectively \(\ge c_c,c_u\), where \(c_w=2-4(2w^2+(1-2w)^2)\), \(c_c=.5546,c_u=30/49\). The older LD13 cap is
\[
 U=K_h M(b)-8b^2 d_{\rm near}-c_c d_{\rm far}
 <.669811738,\quad
 (d_{\rm near},d_{\rm far})=(.001893983329762,.001163768472703).
\]
For **\(h=-2\) only**, [R93r-A §§1–2](../../round93/repository/lean-triangle.md) gives a true unweighted upper price .15 on \((u,1/3]\) from the pinned [TriangleBudget.lean:635–643](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss/TriangleBudget.lean#L635-L643). The sign matters: \(p=n-2\) is prime, \(p+2=r_1r_2r_3\), \(r_1<r_2<r_3\). At \(U_X=\lfloor2X\rfloor,Y_X=\lfloor X\rfloor-2\), \(r_1r_2^2<U_X\); the small discrepancy between \(X^u\) and \(U_X^u\) costs zero in the limit by a fixed thin box then refinement. The charge is .15 against length \(U_X-Y_X=X+O(1)\); no doubling. This uses the local source reading, not an independent build.

On the far piece decompose the weight itself into three nonnegative terms
\[
 c_c+(c_u-c_c)1_{x>u}
 +\big(D_3-c_c-(c_u-c_c)1_{x>u}\big).
\]
Use the old far discount only on the first term, the .15 price only on the second, and ordinary box domination at \(K_h\) only on the third. Thus for this sign replace U by
\[
             U_-=U-(c_u-c_c)(K_hm(u)-.15)<.669751341.                \tag{6}
\]
The improvement is \(>.00006039\), not \(c_u(K_hm(u)-.15)\) on top of the previous price. No lower bound for a prime-or-product count has been turned into an upper bound on products. In particular [R93r-D](../../round93/repository/early.md)'s positive \(N_{.304605}\) is a different use of the source, **not** a further saving here.

Remove exactly the two paid pieces and set
\[
 W=V_2((0,a])+V_2((b,1])+V_3((0,a]).
\]
From LD13 (4), \(\liminf(B+V_2+V_3)>3.79095\), we get
\[
 \boxed{\liminf(B+W)>
     \begin{cases}2.7466261&h=-2,\\2.7465657&h=+2.\end{cases}}          \tag{7}
\]
Consequently \(\liminf W\) not exceeding the corresponding number suffices for \(\limsup B>0\). This is an **open** upper test. The lower numerical value compared with LD13 is due to a smaller test function; it is not a relaxation on the same quantity.

For scale, the ordinary unconditioned model for W is
\(2+4\log 2-\pi^2/6-M(a)-4(b-a)\in(2.746262019,2.746262020)\)
by [LD12 (9)](../../round89/long-divisors/riesz.md). Omitting the second line of (5) would put even the one-sided ledger below this value. The ordinary value is not an estimate for W. The LD12 odd-layer-zero test still has \(B=0,\ W=4-8(b-a)=3.808\), obeying (3) and the upper prices; the two-layer transfer alone does not force twins.

**Replay.** Run `py -3 -B least_check.py` here. The script reuses only the rational mass routines of LD13 and R84, verifies the direction of all numerical inequalities (including the loss comparison), and checks 6,672 ordered integer triples. The displayed input bounds are not re-certified by that script.
