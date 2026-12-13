# Independent review of the half-level upper count

**Verdict.** The two displayed terminal statements imply the positive-excess \(K=8\) estimate on paper. Li's published lower bound uses the same count and normalization. Together these premises imply the stated conditional \(G(891/500)\). The original joint Lean import failed. The assembled upper and the Li subtraction have paper status. \(G(1)\) remains open.

## Count and quantifiers

Let \(B_b(N)\) count distinct primes \(2\le p<N\) with \(N-p=rq\), primes \(r\le q\), and \(q^b<r\). Both declarations take the cardinality of a set of \(p\)'s with existential witnesses. Their two predicates on \(p\) are \(p<(1-\varepsilon)N\) and \((1-\varepsilon)N\le p\).

Fix \(1/2<b<1\) and \(\delta>0\). Put \(a=1+b,\ \beta=b/(1+b)\). Take \(0<\varepsilon<\min(1/10,\beta/3,\beta-1/3)\), set \(\tau=\beta-\varepsilon\), and take \(\eta=\delta/8\). These choices meet both sources' strict hypotheses. By continuity one may also require
\[
(8+9\varepsilon)\log((1-\tau)/\tau)<8\log(1/b)+\delta/4 .
\]
The two additive source errors total \(\delta/4\) in the coefficient.

For \(r<N^\tau\), badness gives \(rq<N^\kappa\), where \(\kappa=\tau(1+1/b)<1\). There are at most \(N^\kappa+O(1)\) possible first primes. Squares give at most \(\sqrt N\) choices. A prime divisor of \(\gcd(rq,N)>1\) divides \(p=N-rq\), hence equals \(p\). This costs at most \(\log N/\log 2\). Every other witness has \(r<q,\ N^\tau\le r,\ (rq,N)=1\) and lies in the appropriate source set.

The odd-prime Euler product \(C_2\) is positive since its positive factors have summable deficits. Every factor over odd prime divisors of \(N\) is at least one. Thus \(\Theta(N)\ge C_2N/\log^2 N\), and all three errors together are eventually at most \(\delta\Theta(N)/4\). Taking the maximum of the two source thresholds, this error threshold and \(3\) gives one threshold for **every** even \(N\), at fixed \(b,\delta\). The resulting coefficient is \(8\log(1/b)+\delta\). Bulk statement · Endpoint statement

## Published lower bound and subtraction

Li's equations (1), (3) and Theorem 1.1, pp. 39–40, give \(D_{1,2}(N)\ge1.9728\,\Theta(N)\) for sufficiently large even \(N\). The prime \(p\le N\) is counted once, with multiplicity in the number of factors of \(N-p\). The local product in (3) agrees exactly. For even \(N>2\), \(p=N\) is impossible. A prime remainder gives \(r=1\). An included unit costs at most the single \(p=N-1\). A surviving semiprime satisfies \(r^{500}\le q^{391}\) at \(b=391/500\). [Published paper](https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf)

For \(x=109/891\), the positive atanh series bounds \(\log(500/391)\) above by \(U=2x+2x^3/[3(1-x^2)]=257009029/1045143000\). Exact rational arithmetic gives \(1.9728-8U-1/1000=23703677/5225715000>0\). The admissible count is therefore at least this surplus times \(\Theta(N)\), less at most one, and is eventually positive.

## Local verification and scope

At pin `0120cd5b1a0a834c07588b2629ce4229cf4ac772`, all six original modules separately exited 0 under Lean 4.36.0 `--trust=0`. I matched all six current hashes and both literal terminal type strings. The original 01:36:34 UTC receipt records exit 1 for `ImportHalfLevel.lean`. Both import branches declare `OAI.LargePrimeGaps.productCharacter`. The collision preceded the typed examples and axiom queries, leaving `axioms={}`. A namespace-adapted replay requires its own receipt and a check against the same literal types. The M78 assembly contains placeholders. Original receipt

The separate analytic reconstruction supplies no additional proof here. Its cutoff implies \(rq<N-Z\). Its small-\(r\) sieve step requires a bound on the \(N/\log^2N\) scale. The declaration-based argument above uses neither step.

The coverage check validates the recorded search. Formalpedia returned HTTP 401. Route selection and parent-level stopping are both disabled in that receipt. Coverage record
