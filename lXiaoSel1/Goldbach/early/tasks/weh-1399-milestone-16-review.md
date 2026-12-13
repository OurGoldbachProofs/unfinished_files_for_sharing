# Review packet: a source-premised G(1.39900) consequence

Both bounded independent M78 checks have now returned usable paper-pass verdicts. The first combined check exhausted its output budget without a final answer and is not used as evidence. This packet is for one important independent Astra review; no acceptance is implied by preparation.

## Frozen result and scope

Write C_N=C_2 product_{s|N,s>2}(s-1)/(s-2), H_N=C_N N/log^2 N. D_{1,a}(N) counts exactly N=p+rq with p,q prime, r=1 or prime, r<=q^(a-1). The proposed theorem assumes the explicit external premise (L): every sufficiently large even N satisfies D_{1,1.4}(N)>31/500 H_N. It concludes, for every sufficiently large even N,

    D_{1,1.399}(N) >= (15804473/5699943000) H_N > 0.

The final positive constant is half of a verified rational slack, leaving room for all uniform lower-order errors. A weaker strict positive conclusion is sufficient if the reviewer prefers its exact quantifiers.

Li–Liu arXiv:2606.05224v2 Theorem1.3 states (L) under its full WEH(0.999). The actual source definition matches this run's G(a). This review does not replay that entire paper. Scout located a printed r2 support-domain inconsistency and an H9 range-display mismatch; sources/gold-upstream-incremental-15.md records them with exact TeX lines. Do not silently repair WEH, infer WEH from GRH, or label this an unconditional record. The clean mathematical deliverable is (L)=>G(1.39900), with WEH attribution explicitly through the published theorem. The assumptions differ from the previous K8/Li and Chan-premised routes.

## Candidate mechanism

1. For even N, odd prime r not dividing N, H=floor(N/r), R=floor(sqrt(H)/log^10 H), and r<=R, the author proves uniformly as H grows

       A_r(N) <= (16+epsilon) C_N (r-1)/(r-2) H/log^2 H + C H/log^3 H,

   where A_r counts t and N-rt both prime for 1<=t<=H. H0(epsilon) and C are independent of N,r and their exceptional prime sets.
2. Actual forbidden residues have nu(2)=1; nu(s)=1 for odd s|Nr and 2 otherwise. CRT gives |e_d|<=nu(d). Tao's finite Selberg inequality gives H/J(R)+sum_{d<=R^2}tau3(d)|e_d|. The remainder is <=sum_{d<=R^2}tau6(d)=O(R^2 log^5 R)=O(H/log^15 H). Add both small-prime outputs at cost <=2 pi(R), which fits H/log^3 H.
3. For any one exceptional odd prime s, write the truncated kernel as A+h(s)B with 0<=B<=A. Replacing h0(s)=2/(s-2) by h1(s)=1/(s-1) gives

       A+B/(s-1) >= ((s-2)/(s-1)) (A+2B/(s-2)).

   This is exactly A>=B after multiplication, independent of previously changed primes. Iteration bounds the moving J below by fixed J0 times product (s-2)/(s-1). The FIXED model has J0(R)~log^2 R/(4 C2), so log R~(1/2)log H gives 16. Primes dividing N above R are inserted only as an upper-bound enlargement. No moving singular-series asymptotic is invoked.
4. Remove only q^.399<r<=q^.4 from D1,1.4. With delta=1/100000, products rq<=N^(1-delta) cost at most N^(1-delta)+1 globally, because r<q implies unique factorization for each p. Otherwise N^alpha<r<=N^beta, alpha=(1-delta)399/1399, beta=2/7. Rows r|N have p=r and cost at most omega(N)<=log N/log2. r=1 survives; r=2 divides N; q=2 cannot occur in the removed band. No repeated prime-power representations are counted.
5. Throughout the band H>=N^(5/7)/2 and R>>N^(5/14)/log^10 N>r. Sum the row bounds using prime Mertens: sum 1/r=log(beta/alpha)+o(1); the extra 1/[r(r-2)] sums to O(N^-alpha). Summed additive errors are O(N/log^3 N). The removed mass is

       <= [16(1-beta)^(-2) log(beta/alpha)+o(1)] H_N.

6. log u<=u-1 bounds the leading loss by 8044688/142498575. Subtracting from31/500 gives 15804473/2849971500>0. The actual rational execution agrees with both independent authors. This establishes the proposed eventual half-slack constant once the uniform o(1) is small enough.

## Inputs and review questions

- Main author: workers/derive-weh-uniform-selberg-15/parent-answer.md.
- Independent band author: workers/derive-weh-band-consumer-15/parent-answer.md. Its displayed omega(N)<=log N/log3 is not used; use log2 as in the main author. Its broadened r>R lemma is unnecessary here.
- Fresh local checker: workers/check-weh-local-selberg-17/parent-answer.md, PASS on the supplied finite Selberg and fixed-model premises.
- Fresh consumer checker: workers/check-weh-narrow-consumer-17/parent-answer.md, PASS for the half-slack consequence from L and the local lemma; explicit epsilon must be chosen before the eventual N threshold. It rejects direct WEH relabeling as part of the proven implication.
- Actual executed arithmetic: reproducibility/weh-band-margin-16.py and .json, exit0, all checks true.
- Primary sources: Tao Notes4 Lemma29/Theorem30 and proof of32; Li–Liu v2 Theorem1.3. Scout's source card includes version hashes, paper text and explicit scope.

Check the moving-prime finite comparison, constant16, all prime exceptions, representation uniqueness, floor and summed-error uniformity, and the final conditioned statement. An independent paper pass is meaningful; this is not a full Lean kernel proof. Provide one succinct PASS/FAIL with exact premises and numerical consequence. Do not optimize a further or launch additional derivations during this review.

## Final accuracy order

Keep the row coefficient16+epsilon. Choose epsilon so its band contribution is less than one quarter of the exact slack; then choose N large enough for the remaining errors to use less than one quarter. This directly proves the stated half-slack lower density without an ambiguous uniform-o notation.
