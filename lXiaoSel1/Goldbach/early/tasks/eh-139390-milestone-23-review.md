# Independent review: explicit L plus E consumer

STATUS: READY FOR INDEPENDENT REVIEW. Both fresh M78 analytic checks completed and root read their final proofs. Local22 supplies the actual optimized coefficient bound and uniform fixed-model comparison. Aggregate22 supplies regrouped errors and full-row completion; its incorrect auxiliary zeta-product comparison is explicitly removed and replaced by classical Mertens in reviews/eh-analytic-22-integration-join.md. No numerical acceptance is claimed before your verdict. Batch95 coordinate check passed before this preparation and dispatch.

## Exact proposed implication

For each sufficiently large even N define C_N=C2 product_{s|N,s>2}(s-1)/(s-2), H_N=C_N N/log²N. D1,a counts primes p with N=p+rq, q prime, r=1 or prime, r<=q^(a-1). Assume BOTH:

* (L) D1,1.4(N)>31/500 H_N for every sufficiently large evenN.
* (E) theta999/1000; for every A>0 there is fixed B(A)>0 such that sum_{m<=x^theta/log^{B(A)}x} max_reduced_v |pi(x;m,v)-Li(x)/phi(m)| <<_A x/log^A x for every sufficiently large realx. Only common endpointx=N is used.

Proposed result: for every sufficiently large evenN,

    D1,1.3939(N) >= c H_N > 0,
    c = 5673724635575998142012272466081
        / 44856337870570080605132547079551000 > 1/10000.

This is a DIFFERENT explicitly stronger-premise line from the already reviewed L-only G1.399. No GRH or unconditional consequence is asserted. Li-Liu's first printed WEH inequality at alpha0=1,f(1)=1 directly supplies E, while its theorem1.3 STATES L under fullWEH; the source's lower-count proof/range issues remain unreviewed. Keep the clean theorem as L+E=>G1.3939. tasks/eh-prime-band-19-routing.md pins this source specialization and classical Tao sieve inputs.

## Candidate and exact interfaces

Author: workers/derive-eh-prime-band-20/parent-answer.md. Fresh checks22 must be read as corrected local/aggregate proofs; original flawed short arguments are not silently accepted.

Local: actual prime measure p<=N,p=N(modr), q=(N-p)/r, r prime in N^alpha..N^beta and r not dividingN. alpha393896061/1393900000, beta2/7. Rr=floor sqrt(Q/r), Q=N^.999/log^B N. Squarefreek sieve intersection is EXACTLY pi(N;rk,N), including r|k and repeated factorr². Normal localg(s)=1/(s-1), deletedprimesdividingN, and g(r)=1/r. Base J0(R)=logR/(2C2)+O(1). Finite one-prime A+hB comparison with0<=B<=A pays every prime dividingN and the movingr correction; no moving Euler-series asymptotic. Include correct optimized actual square-root coefficient bound, not merely a bound on its diagonal variables. The uniform MAIN TERMS have constant4+epsilon; the errors remain actual e_rk until summed.

Aggregate: regroupm=rk<=Q, multiplicity <=sum_{d|m}tau3(m/d)=tau4(m). The author's intermediate a/(a+2)<=1/3 is false and must be replaced. E_m<<N tau(m)/m and a proven logarithmic moment sum tau4(m)^2tau(m)/m<<log^32Q allow Cauchy with A40 and B(40), giving O(N/log^4N). Verify these exact exponent choices or use the fresh check's corrected fixed choices. Never infer per-row EH or convert one aggregate error to o_r(H_N). The fresh aggregate check must also pay all prime q<=Rr by sum_r Rr<<sqrt(QN^beta)=o(H_N), so its output is the full-row U used by the consumer. Alternatively an explicitly limited lost-row theorem can be joined directly, but the scope mismatch must not be hidden.

Consumer: workers/check-eh-band-consumer-20/parent-answer.md independently proves L+U=>positive count, with routine exact corrections in reviews/eh-band-consumer-20-execution-join.md. Reproducibility/eh-band-margin-20.py and matching JSON were ACTUALLY EXECUTED with all Fraction assertions passing. The M78 consumer's rational denominators are mistyped; use the root note/script values, not those originals. Root's constant c=M/2 has M=31/500-[4/(theta-beta)]P, u=beta/alpha-1, P=u-u²/2+u³/3. Choose epsilon first to pay <=M/4, then one eventual N threshold to pay all remaining errors and discarded counts<=M/4. The author used a separate looser constant1/10000; do not mix its numerical shortcuts into this exact consumer without checking.

## Gate and output

The frozen manifest is tasks/eh-139390-milestone-23-manifest.json. Read the two fresh analytic proofs, the root analytic join, the independent consumer and its exact arithmetic correction. The original author is provenance and need not be reread in full. Verify hashes, exact quantifiers, actual weights/local factors, uniformity over evenN and normalization. A pass is a scoped independent PAPER result. No new Lean execution or private/public formal submission is involved. If important gap found, identify it for M78 rather than undertaking a new long derivation. Output reviews/astra-eh-139390-milestone-23.md with exact theorem, PASS/PARTIAL/FAIL and remaining source assumptions; return to standby.
