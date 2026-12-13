# Audit 57a — the five prime-factor bands in the direct test

**Verdict.** Equation (3) and its use to remove terms with at least one good prime in §3 pass on paper, taking K5 Proposition 7.1 as input. The conclusion concerns a signed sum over the prescribed modulus family. It gives neither cancellation with arbitrary joint weights on its three labels nor a comparison between the two artificial measures and the genuine primes.

The [frozen original](direct-box-audit57-original.md) has SHA-256 `5b29e04bab91395bd9650ddde8d32ae7d3b8b42b01d0386b9762ce911c8d5e25`, as required by audit-57. The [live copy](direct-box.md) carries the correction withdrawing (2) and the separation claim. The four other fixed digests matched. This review covers original lines 7–17, 27–52 and 70–74 as needed for the assigned transfer. It takes (4) as the starting estimate for the deletion step. The presieve and final count, and the withdrawn claim in §5, are outside this assignment.

## 1. Statement used, grouping and margins

I used [Karalis–Cleveland, Proposition 7.1, pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), local text lines 1615–1698. The proof and spectral input are in [the earlier review](audit-k5-section7.md). No further proof check of that upstream theorem or Lean run was undertaken here.

For \(N=2x,\ J=[x,3x/2)\), the reflection \(v\mapsto N-v\) sends \(J\) exactly to \((x/2,x]\), including odd \(x\) with a nonintegral endpoint. Use the original integer \(a=N\) in K5. The scales there will have product \(X=PM\asymp x\), and \(N\le X(\log X)^2\) eventually. No reduction of \(N\) separately modulo each modulus is performed.

The prime intervals for \(r,s,t\) defining \(\mathcal H\) are disjoint. Their product lower and upper exponents sum to .50020 and .50023. The coprimality \((rst,N)=1\) splits into independent label conditions. Every two-label product in the table has a unique factorization with those labels, including \(rs\) and \(rt\) in the first slot. Thus each nonempty slot admits a 1-bounded indicator, further cut into \((Q_i,2Q_i]\) dyads. The empty slot uses \(Q_i=1/2\) with indicator of 1. No condition on one slot depends on the values in another slot. Summing over the three dyads and their supports counts each modulus exactly once.

In a product rectangle with a nonempty prime interval of exponent in \([l,u]\), write \((a_1,a_2,a_3)\) for the upper exponents of the slots, zero for an empty slot. These bound \(\log_X Q_i\) up to \(O(1/L)\), \(L=\log x\), while \(\log_X P\in[l-O(1/L),u+O(1/L)]\). With \(\log_X N=1+O(1/L)\), the limiting slacks in order are
\[
 \begin{aligned}
 d_1&=l-a_1,&
 d_2&=1-2u-a_2-2a_3,\\
 d_3&=57/32-u-a_1-5a_2-2a_3,&
 d_4&=2-2u-a_1-4a_2-3a_3 .
 \end{aligned}
\]
The \(57/32\) deducts the factor \(N^{7/32}\) from the exponent 2. Here are my independent integer additions in units of \(10^{-5}\), with \(\eta\) left symbolic.

| Prime exponent | Slots | \(10^5(a_1,a_2,a_3)\) | \(10^5(d_1,d_2,d_3,d_4)\) |
|---|---|---|---|
| \([\eta,.098]\) | \(1,t,rs\) | \(0,20121,29902\) | \(10^5\eta,475,7916,10210\) |
| \([.151,.233]\) | \(r,t,s\) | \(14901,20121,15001\) | \(199,3277,9317,13012\) |
| \([.233,.274]\) | \(t,s,r\) | \(20121,15001,14901\) | \(3179,397,25797,20372\) |
| \([.301,.375]\) | \(rs,t,1\) | \(29902,20121,0\) | \(198,4879,10118,14614\) |
| \([.375,.424]\) | \(rt,s,1\) | \(35022,15001,0\) | \(2478,199,25698,20174\) |

Take the K5 parameter \(\epsilon=\min(\eta/4,10^{-5})\). Fixed \(\eta>0\) and sufficiently large \(x\) absorb the base-conversion errors along with the respective costs \(\epsilon,8\epsilon,15\epsilon,15\epsilon\). This also satisfies \(\epsilon\le1/100\). The first slack in the first row comes from the actual positive floor \(\eta\).

## 2. The two coefficient arrays and the product interval

Fix any \(C>0\) and choose \(B=C+3\) for the mesh. Partition the prime and cofactor axes into disjoint intervals \((P,(1+L^{-B})P]\), \((M,(1+L^{-B})M]\) intersecting the needed scales. Intersect the prime indicator with the desired subinterval, using whichever endpoint convention it specifies. Thus a prime equal to a lower grid endpoint is assigned to the preceding grid interval. Nonempty relevant boxes have \(P,M\ge1\) eventually, since \(p\ge x^\eta\) and \(b\gg x^{1-.424}\). Only rectangles wholly inside \(J\) in the product coordinate need be retained. A discarded pair inside \(J\) has product in a strip of length \(O(xL^{-B})\) at one endpoint, because the product varies by a factor at most \((1+L^{-B})^2\) in its box.

Throughout \(J\), the integer \(N-v\) is positive and has at most six distinct prime factors at least \(x^{.149}\). Hence \(0\le A(v)\le\binom63\). The same fixed bound holds on the slight product enlargement for large \(x\). Also a given \(v\) has \(O_\eta(1)\) eligible prime divisors \(p\) and each fixes \(b\). Finally \(T=\sum_{q\in\mathcal H}1/q\) tends to the product of the three logs of upper-to-lower exponent ratios, strictly positive and fixed. Removing divisors of \(N\) costs \(O(x^{-.149})\) since only boundedly many such large primes divide \(N\). These facts even give total boundary cost \(O_\eta(xL^{-B}+1)\) for (3), before decomposition by modulus dyads.

On a retained box the K5 array \(\alpha_p\) is the prime indicator in a single interval inside \((P,2P]\). The roughness threshold \(X^{1/(\log\log X)^3}\) is below \(x^\eta\) eventually. The uniform prime interval assertion immediately preceding Proposition 7.1 applies, including its auxiliary \((p,d)=1\) test and with no relative lower bound on interval length. The second array is the original \(\beta_b\) restricted to its own interval inside \((M,2M]\). No distribution or coprimality property is required of \(\beta_b\), which can be chosen after fixing \(N\). There is no joint \(p,b\) cutoff left in this box. At most \(O(L^{2B+2})\) product rectangles and \(O(L^3)\) modulus dyad choices occur. Using K5 with log saving exponent \(C+2B+8\) and shift exponent 2 covers all of them.

## 3. Exact principal comparison

A modulus \(q\) contributes the congruence \(pb\equiv N\bmod q\), giving the desired \(A(pb)\) on summation. K5 subtracts \(1_{(pb,q)=1}/\phi(q)\). Pointwise in \(q\),
\[
 \left|\frac{1_{(v,q)=1}}{\phi(q)}-\frac1q\right|
 \ll \frac{x^{-.149}+1_{(v,q)>1}}q .
\]
Here \(q\) has exactly three prime factors, all at least \(x^{.149}\). The number of nonunit \(v\) in \(J\) is at most \(\sum_{\ell\mid q,\ \ell\ {\rm prime}}(|J|/\ell+1)\ll x^{1-.149}\). Grouping all the disjoint retained rectangles before estimating this change, each \(v\) is used at most \(O_\eta(1)\) times. Thus the total absolute cost is \(O_\eta(x^{1-.149} T)\), also when \(p\) itself divides \(q\). The replacement by \(1/q\) supplies exactly \(T\) after summation and proves (3). No replacement by a relative error in one very short interval is used.

## 4. Removing precisely the integers with a good prime

Let \(E_\eta\) denote the union of the five bands after assigning shared endpoints with \(S,M,G\) to those three bad bands and assigning each internal good-band endpoint once. Set \(k_\eta(v)=\#\{p\mid v:\log_x p\in E_\eta\}\) over distinct primes. On the presieved support, integers divisible by the square of any prime at least \(x^\eta\) number at most
\[
 \sum_{m\ge x^\eta}\frac{3x}{2m^2}\ll x^{1-\eta}.
\]
The same power saving holds for sums weighted by \(H(v)(A(v)-T)\), and also after allowing \(O_\eta(1)\) representations \(v=pb\). The polynomial \(H\) stays bounded because the primes counted by \(i,j\) all exceed or equal \(x^{.098}\).

On a squarefree presieved \(v=pb\) with good \(p\), \(H(b)=H(v)\) and \(1+k_\eta(b)=k_\eta(v)\). Thus
\[
 \sum_{\substack{p\mid v\\p\ {\rm good}}}
    1_{P^-(v/p)\ge x^\eta}\frac{H(v/p)}{1+k_\eta(v/p)}
     = H(v)\,1_{k_\eta(v)>0}.
\]
The denominator uses all good bands, not just the particular band of the summand. The weight on \(b\) is independent of \(p\). Define it as zero off \(b\le3x/2\) and divide by an absolute upper bound on \(|H(b)|\) there to meet the 1-bounded hypothesis. One may now restore the nonsquarefree products for the call to (3), at the above power cost. This avoids imposing an illicit common-prime test on the two coefficient arrays. Applying (3) on the disjoint good intervals removes the indicated part at total cost \(O_{C,\eta}(xL^{-C}+x^{1-\eta})\).

For every fixed sufficiently small \(\eta\), choosing \(C>1\) makes this \(o_{\eta}(\Pi T)\). The surviving support consists of products of primes only in \(S,M,G\), independently of \(\eta\), with repeated factors removable or restorable at negligible cost. Thus the order of limits in (4) gives the corresponding signed identity on that support. No uniform estimate as \(\eta\) varies with \(x\) is needed.
