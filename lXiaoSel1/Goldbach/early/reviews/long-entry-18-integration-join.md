# Long-entry addendum: algebra and norm conventions

This additive root integration note preserves the original M78 answers unchanged. It applies to workers/check-physical-long-entry-16/parent-answer.md together with workers/check-long-tail-endpoint-addendum-18/parent-answer.md. It is a routine integration correction for independent review, not a new theorem or review verdict.

## Positive-profile identity

For h_R^+=(psi+Re g)/2, h_R^-=(psi-Re g)/2 and the analogous imaginary profiles, the exact reconstruction is

    g = (h_R^+ - h_R^-) + i (h_I^+ - h_I^-).

The extra factors1/2 in addendum18's reconstruction are typos and are deleted. Each h is nonnegative because psi>=|g|. For g=chi exp(i t u), chi>=0, psi=chi is a frequency-independent smooth envelope. For the two-long-variable core, use the SAFE PRODUCT OF INDIVIDUAL C2 NORMS, not a total-order-two norm for the product:

    ||h_1||C2 ||h_2||C2 <= C L^2 (1+H)^4 delta^-4.

For s profiles the safe bound is C_s L^s (1+H)^(2s) delta^(-2s). This is a fixed logarithmic loss after choosing H and delta; it need not be sharp. This also covers mixed derivatives up to order2 in EACH long coordinate. The one-long case has the corresponding single norm. No rescaling makes a derivative loss free.

## Fourier measure and parameter order

The compact smooth original chart uses the continuous logarithmic Fourier transform. Read the addendum's informal sum of Fourier coefficients as the integral of |hat w(xi)| dxi, bounded by the original D_w. Retained frequencies have |xi|<=H; no factor counting frequencies is introduced. Fourier-expand ORIGINAL w before inserting the individual long-endpoint cutoffs. D_w therefore does not depend on delta.

With full doubled moment orders fixed before kappa, the actual discarded tail is

    (D_w/H) [x log^Cabs(x) + D N^o(1)].

The endpoint error for a long slot U>=x^nu is

    x log^Cstrip(x) [sqrt(delta)+x^(-nu/2)] + D N^o(1),

before the fixed Fourier L1 and chart costs. The product-image-set argument in addendum18 supplies this bound; it does not bound a tuple multiset by its cardinality. The b=N split is used ONLY in absolute error estimates. The retained progression/Kloosterman core includes b=N and has no inserted coupled arithmetic exclusion.

Choose moments, kappa and trim exponents first; then target accuracy A and original chart norms; then H from the original tail; then delta from the proved strip estimate. The core finally absorbs the displayed finite logarithmic derivative losses through its faster-than-any-log epsilon_x and strict power margins. Raise the local accuracy first to pay the fixed number of charts. This yields arbitrary logarithmic saving, not a uniform power saving for the entire branch.

The earlier no-medium core remains a separately supplied checked argument until the assembled independent review accepts its use. The global physical-policy realization, all-chart medium coverage, mean replacement and numerical K are not asserted here.
