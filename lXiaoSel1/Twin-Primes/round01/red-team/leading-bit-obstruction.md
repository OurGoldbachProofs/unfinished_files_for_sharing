# R1 independent red team: a leading-bit leak for unweighted power cutoffs

Paper draft, not independent acceptance or a novelty claim. The experiment below is the lead's frozen experiment, not a claim about the exact sampling law of an unrecovered report. The pinned README states conditional finite reductions for specified tests. None of those implications is disputed.

## Proposition

Fix real constants \(0<b<c\le a<1/2\). On \(I=(X,2X]\) let \(R_e=\{m\in I:P^-(m)>X^e\}\), \(C=R_a\setminus\mathbb P\), \(D=R_b\setminus R_c\). Sample uniformly within each. On \(X=2^n\), the deterministic test which accepts precisely when the **second most significant bit** of its positive input is 1 has absolute acceptance gap
\[
 (c_*+o(1))(\log X)^{-r},\qquad c_*>0,\quad r\in\mathbb N,\ r\ge1.
\]
Here \(r,c_*\) depend on the fixed cutoffs, not \(n\). In fact the same gap holds for the test \(m\ge3X/2\) for any sufficiently large \(X\) when the scale is given. For the dyadic version no scale or advice is needed: \(2X\) itself is even, hence never sampled for large \(X\).

Thus a formulation requiring cryptographically negligible advantage for **all** polynomial-time tests on these exact uniform samples is false. An inverse polynomial in the bit length is not negligible. This does **not** falsify polynomial-time hardness of perfect classification, a particular constant-over-log threshold, the one-sided bound for testing primality of \(m+2\), or a differently normalized or relabelled sampler. In particular \(r>1\) would give \(o(1/\log X)\), not a counterexample to every \(o(1/\log X)\) conjecture. 

## 1. Density with sufficiently strong remainder

Write \(L=\log X\), \(s=\log m/L=1+\log(m/X)/L\). For fixed \(e>0\) and any fixed subinterval \(J\subset[1,2]\), define \(h_e(v)=1_{v>e}/v\) for \(v>0\), zero otherwise, and \(f_e(s)=\sum_{k\ge1} h_e^{*k}(s)/k!\) using real additive convolution. The sum is locally finite. For each fixed \(A>0\),
\[
 \#\{m/X\in J:P^-(m)>X^e\}
 =\frac X L\int_J f_e(1+\log u/L)\,du+O_{e,A}(X/L^A). \tag{1}
\]
Here and below a single endpoint may be ignored at cost \(O(1)\).

**Proof.** For large \(X\), the number \(k\) of prime factors counted with multiplicity is bounded by \(\lfloor 1/e\rfloor+1\) on this range. Count ordered \(k\)-tuples of primes \(y_i>X^e\) with product in \(XJ\) and divide by \(k!\). The error from repeated factors is \(O_e(\sum_{q>X^e}2X/q^2)=O_e(X^{1-e})\), summing over integers \(q\). By the classical prime number theorem with remainder \(\pi(y)=\operatorname{li}(y)+O_N(y/(\log y)^N)\) for each fixed \(N\), replace each prime sum in turn by \(dy_i/\log y_i\). For fixed remaining variables of product \(B\) the allowed slice is an interval inside \([X^e,2X/B]\); its error is \(O_{e,N}(X/(BL^N))\) even when cut at the roughness endpoint. Summing or integrating \(1/B\) over the remaining variables costs \(O_e(1)\) for each fixed \(k\): both \(\sum_{X^e<q\le 2X,\ q\ {\rm prime}}1/q\) and \(\int_{X^e}^{2X}dy/(y\log y)\) are bounded for fixed \(e\). Substitute \(v_i=\log y_i/L\); \(dy_i/\log y_i=X^{v_i}\,dv_i/v_i\). Convolving, then using \(s=\sum_i v_i\), \(X^s=Xu\) and \(ds=du/(Lu)\), gives (1). This argument provides arbitrarily many fixed logarithmic orders; a mere first-order Buchstab equivalent would not suffice.

By multiplying each convolution by \(s\) and summing its \(k\) symmetric contributions,
\[
 s f_e(s)=1+\int_0^{s-e} f_e(v)\,dv=H(s/e)\quad(s>e),
\]
where \(H=1\) on \([1,2]\), \(H'(w)=H(w-1)/(w-1)\) for \(w>2\). More explicitly, the equation defines the same \(H\) after scaling \(s=ew\) for every \(e\); this is \(w\omega(w)\) in Buchstab notation. For \(C,D\) the respective density functions in (1) are
\[
 G_C(s)=(H(s/a)-1)/s,\qquad G_D(s)=(H(s/b)-H(s/c))/s.
\]
The subtracted prime term is \(1/s\). Both values at 1 are strictly positive since \(H\) is strictly increasing above 2. These formulas include the use of a cutoff fixed by the common lower endpoint \(X\), not by the individual \(m\).

## 2. Why some finite Taylor coefficient must differ

Use the right germ at \(s=1\), including when \(1/e\) is an integer. On \(j<w<j+1\), \(j\ge2\), let \(H_j\) be the corresponding branch. It continues real-analytically to \(w>j-1\): \(H_2=1+\log(w-1)\) and
\[
 H_j(w)=H(j)+\int_j^w H_{j-1}(v-1)/(v-1)\,dv\quad(j\ge3).
\]
At \(w\downarrow j-1\) its derivative of order \(j-2\) has a nonzero logarithmic divergence, and every lower-order derivative has a finite one-sided limit. This holds at \(j=2\) for order zero. For the induction, differentiate \(H_j'=H_{j-1}(w-1)/(w-1)\) exactly \(j-3\) more times; only the top derivative of the numerator diverges, with its nonzero coefficient divided by \(j-2\). Integrability of the logarithm gives the asserted finite lower limits, including at \(j=3\).

For any finite list of **distinct** \(e<1/2\), the right germs \(H(s/e)\) are linearly independent modulo constants. Indeed, in a purported nontrivial relation retain the nonzero coefficients and put \(j_e=\lfloor1/e\rfloor\). The first obstruction to continuing left from 1 is the largest \(s_0=e(j_e-1)\) among those terms. The analytic identity extends throughout their common open interval \((s_0,\infty)\) for the continued branches. Among terms sharing this endpoint, choose the smallest \(j_e\). It is unique since \(e=s_0/(j_e-1)\). Its order-\((j_e-2)\) derivative diverges as \(s\downarrow s_0\), while all others have finite limits there. Contradiction.

Consequently \(G_C/G_C(1)\) and \(G_D/G_D(1)\) cannot have identical right germs: multiply by \(s\) and collect repeated \(c=a\) terms if necessary; at least the term with \(e=b\) has a nonzero coefficient. Both functions are right-analytic (the preceding continuation includes their value at 1 even at an integer cutoff). Their constant terms agree. Let \(r\ge1\) be the first index at which their coefficients differ, and let \(\Delta_r\ne0\) be the coefficient in the difference.

## 3. The observable test and example

Insert the Taylor expansions through order \(r\) into (1), choosing \(A>r+2\), then divide each half-interval mass by its full mass. The lower-order terms coincide. Hence the signed gap for the upper half is
\[
 \frac{\Delta_r}{L^r}\left(\int_{3/2}^2(\log u)^rdu-\frac12\int_1^2(\log u)^rdu\right)+O(L^{-r-1}).
\]
The bracket is positive by strict increase. This proves the proposition.

For \(1/3<b<c\le a<1/2\), all sampled composites are semiprimes for large \(X\). Let \(F_e=\log((1-e)/e)\), \(B_e=1/(1-e)-F_e\). Then \(G_C(1)=F_a\), \(G'_C(1)=B_a\), \(G_D(1)=F_b-F_c>0\), and \(G_D'(1)=B_b-B_c\). Since \(B_a>0\) and \((B_b-B_c)/(F_b-F_c)<-1\), the signed gap equals
\[
 \left(\log 2-\tfrac32\log(3/2)\right)
 \left(\frac{B_a}{F_a}-\frac{B_b-B_c}{F_b-F_c}\right)/L+O(L^{-2}).
\]
So in this subrange \(r=1\).

**Repair and limits.** If roughness is instead defined by \(m^e\), not \(X^e\), the continuous profile after scaling the factors has the common shape \(1/s\) times a constant. Thus the displayed leading-bit argument no longer separates the normalized profiles; this is not a proof of security. Likewise, hiding magnitude information, making intervals extremely short, or normalizing within small bins changes the question. None of these sampling repairs supplies the missing estimate for \(1_{\mathbb P}(m+2)\). The manuscript's typed finite estimates require no general cryptographic assumption.

**External analytic input.** Only the classical quantitative prime number theorem is used here. A modern stronger explicit form is available in [Trudgian, arXiv:1401.2689](https://arxiv.org/abs/1401.2689); the proof above uses arbitrarily high fixed log savings, not the numerical constants. No Lean verification, external post, or global priority check was performed.
