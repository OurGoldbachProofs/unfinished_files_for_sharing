# EH analytic join: completed fresh checks and a Mertens correction

The two fresh M78 tasks22 completed with final answers. Their exact interfaces match: the local proof supplies the optimized actual weights |w_d|<=1, remainder coefficient tau3(k), uniform moving-prime J comparison and the main constant4; the aggregate proof supplies the actual summed EH error and the small-q completion. No individual-r EH estimate is used.

## One incorrect auxiliary comparison in the aggregate fresh check

In workers/check-eh-aggregate-22/parent-answer.md, the attempted 'For completeness' proof comparing the product at exponent1 with the product at sigma=1+1/logQ has its first inequality REVERSED. Delete that attempted derivation. Use the classical Mertens product theorem, already within the elementary prime-product inputs of these sieve arguments:

    product_{p<=Q}(1-1/p)^(-1) ~ exp(gamma) logQ,

and in particular it is O(logQ). Primary reference: [Tao, Mertens' theorems](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/), Theorem1, product estimate. No leading sieve constant is inferred from this auxiliary upper estimate. The preceding correctly proved local factors for f(m)=tau4(m)^2 tau(m) are1+32/p+O(p^-2), including all higher prime powers. Thus

    sum_{m<=Q} f(m)/m <= product_{p<=Q} sum_{a>=0}f(p^a)/p^a
                        << product_{p<=Q}(1-1/p)^(-32)
                        << log^32Q.

The needed moment exponent32 and choiceA40 therefore remain valid. This root correction introduces an explicit classical Mertens input, not an unproved reversed zeta comparison. The original fresh-check artifact is preserved unchanged.

## Other exact joins

The local fresh proof repairs the author's unjustified passage from bounded diagonal variables u_k to bounded weights w_d. Its inversion formula and injective subcollection of J(R) prove |w_d|<=1 directly. The fixed base J0(R)=logR/(2C2)+O(1) and finite exceptional-prime factors are independently proved there.

The aggregate fresh proof replaces the author's false a/(a+2)<=1/3 by the exact convolution majorant sum_{r prime|m}tau3(m/r)<=sum_{d|m}tau3(m/d)=tau4(m). It keeps all repeated-prime moduli, includingr². WithE atA40 andB(40), Cauchy givesO(N/log^4N). At no point does this imply a separate rowwise error.

The full prime-pair row count required by the consumer includes q<=Rr. The fresh aggregate proof pays these by sum_r Rr<<sqrt(QN^beta)=N^(8993/14000)log^(-B/2)N=o(H_N). This explicitly closes the author's lost-row-only scope to the full-row U. The local theorem applies to the entire sifted-survivor measure, so the join is valid.

Consumer20 and reviews/eh-band-consumer-20-execution-join.md then use this U with standaloneL. All alpha,beta,epsilon andB are fixed beforeN. Exact rational arithmetic was actually executed. This note is part of batch95's integration, not the final independent Astra verdict or an unconditional numerical claim.
