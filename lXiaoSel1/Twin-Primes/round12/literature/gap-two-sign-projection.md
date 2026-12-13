# R12 / Single true signs also escape the full low-modulus two-sided space

Continue [the projection note](gap-two-local-projection.md), in particular its honest integer space V_𝒟, odd interval I, M∼X/2 and empirical projection P. The Lean inspiration and proof-body chain are recorded there. The following arithmetic input is separate, **not** an application of an unproved uniform version of the OpenAI affine theorem.

For every fixed A≥1 choose B sufficiently large in terms of A. For R=√X/L^B and every permitted 𝒟,
\[
  \max_{a=0,2}\{\|P\lambda(m+a)\|_2+\|P\mu(m+a)\|_2\}\ll_A L^{-A}.
\]
In particular the empirical best squared error tends to 1 for λ and to 8/π² for μ (odd integers). This does **not** estimate the interaction of the two signs or exclude approximations outside that space.

## BV for the absolute, uncentred sign sums on reduced classes

Use [Granville–Shao, Theorem 1.1(b)](https://arxiv.org/pdf/1706.05710#page=2) at f=λ and its Dirichlet inverse g=μ². Both satisfy their class C: their logarithmic derivatives have coefficients at p^k of magnitude log p, by the Euler factors 1/(1+p^(-s)) and 1+p^(-s). On primes f is −1 so ordinary prime BV applies. For Siegel–Walfisz use λ(n)=Σ_{r²|n} μ(n/r²). On any reduced class the substitution omits (r,q)>1 and transports the normalized coprime mean in exactly the same way. Truncation at r≤(log Y)^C costs O(Y/(log Y)^C) in the class and the mean, by counting multiples; use arbitrary log savings for μ on the remaining ranges (see [Fouvry–Tenenbaum's paper, p.15 preceding Lemma 4.6](https://tenenb.perso.math.cnrs.fr/PPP/BV.pdf#page=15)). Thus the centred BV estimate follows.

The principal sums Σ_{n≤Y,(n,q)=1} λ(n) equal Σ_{d|rad q} Σ_{v≤Y/d} λ(v), by removing Euler factors. For q≤√Y the inner lengths are ≥√Y. Unrestricted λ has arbitrary log savings by the same square expansion and the Möbius PNT. Summing the normalized principal sums over q uses Σ_{q≤√Y} (Σ_{d|rad q}1/d)/φ(q)≪(log Y)^3 by the elementary harmonic bound. Consequently for any fixed K, some b=b(K) suffices for
\[
 \sum_{q\le\sqrt Y/(\log Y)^b}\max_{(c,q)=1}
 \left|\sum_{\substack{v\in I_Y\\v\equiv c\ (q)}}\lambda(v)\right|\ll_K Y(\log Y)^{-K},
\]
on any one common interval I_Y with endpoints between Y/2 and 3Y (enlarge b for constants). No independent cutoff for each modulus is used.

## Allowing all mixed residue labels, even nonunits

Write f₁=λ, and f₂(n)=λ(n)Σ_{r≤L^C,r²|n} μ(r), with C=8A+100. Only a square k² dividing n with k>L^C can cause f₂(n)≠μ(n). At most O(X/L^C) points are affected; the error is ≤1+τ(n). Hence its mean square is ≪L^{-C/2+15/2} by Cauchy and Στ⁴≪XL^15. This already pays the desired norm error.

For odd squarefree t≤R and t=uv consider the modulus condition u|m+a and v|m+2−a. Let E_t be the maximum absolute interval sum of f_i(m+a) under those conditions, over all splits u,v, both a and i. In the expansion for f₂ keep one r (and for f₁ take r=1). Write w=lcm(u,r²). If w is even the term is empty since m+a is odd. Otherwise put m+a=w n. A common divisor of w and v would divide 2 and is odd, so it must be 1. The remaining condition selects the single **reduced** class
\[
 n\equiv (2a-2)w^{-1}\pmod v,\quad n\equiv1\pmod2 .
\]
The summand is λ(w)λ(n). At each fixed u,r,a all intervals for n are the same, of scale Y=X/w. Since w≤uL^{2C} and u≤R, log Y is comparable to L. Also
\[
 2v\le 2R/u\le 2\sqrt{Y}\,L^{C-B}/\sqrt u.
\]
Taking B>b(K)+C+3 suffices for the reduced-class estimate. Bounding the maximum over all splits by the sum and summing first over v then u,r gives
\[
 \sum_{t\le R} E_t\ll_K X L^{-K}\sum_{r\le L^C}\sum_{u\le R}\frac1{[u,r²]}
 \ll_K X L^{1-K}.
\]
The last bound follows from Σ_{u≤R} gcd(u,r²)/u ≤ (1+log R) τ(r²) and convergence of Σ τ(r²)/r². The simple pointwise estimate E_t≪X L^C/t holds by counting one class modulo t.

Apply the dual argument in the projection note §3 with model zero. Replacing the crude L/t by L^C/t gives
\[
 \sum_{d,\sigma}|\langle f_i(m+a),e_{d,\sigma}\rangle|^2
 \ll L^{C+5} \sum_{t\le R} \tau(t)^2 E_t/X
 \ll L^{C+5+(1-K+C+16)/2}.
\]
Only odd squarefree t contribute. Choose K=10(C+A+20). The single Gram loss O(L) for squared norms and the empirical near-isometry are harmless. Contractivity of orthogonal projection handles the square cutoff error. Finally λ²=1 on positive integers, and the usual square-divisor expansion of μ² on odd integers gives mean ∏_{p>2}(1−p^−2)=8/π²; this proves the stated approximation errors.

**Caution.** Even simultaneous failure to approximate each separate λ or μ does not rule out the product having correlation with a low-degree test. Two orthogonal residuals need not be mutually orthogonal. No estimate for a fixed +2 four-point sum or for short varying progression rows was used or obtained.
