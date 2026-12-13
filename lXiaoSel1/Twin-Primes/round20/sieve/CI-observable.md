# R20b · An auxiliary-free observable and an alternative signed test

This is a corollary to [CI-folded](CI-folded.md), keeping its V and H normalization. The inputs to the proposed estimates below depend only on actual factorizations and X. No fold, presieve, limit over uncomputable parameters or fitted constant is needed to **define** them. Neither upper estimate is proved.

## 1. Remove the artificial low weight

Let \(P=1_{\mathbb P}\), \(T=1_{P^->X^{.154}}\), \(k=\#\{q\mid j:X^{.154}<q\le X^{.260},\ q\text{ prime}\}\). Define
\[
 J=T(1-k/2)_+,\quad C=J-P,\qquad c_X=m_X(C),\qquad
 Y=[C,C]+[C,P]+[P,C].                                               \tag{1}
\]
Thus C is 1 for the unmarked rough composites, \(1/2\) for exactly one distinct mark, and 0 otherwise. Every pair counted in Y contains a composite. We have the unconditional paper deduction
\[
 \boxed{\quad b_X\ \ge\ 6.1964\,c_X-3.656347-Y+o(1).\quad}           \tag{2}
\]
In particular an upper estimate \(Y\le6.1964\,c_X-3.657+o(1)\) along unbounded X suffices for infinitely many twins. There is no presumption that deleting double primes makes (1) easy to estimate.

To see it, abbreviate \(c=c_X,\ e=e_X,\ g=g_X\) for the real masses of C, E and W in CI-folded. There \(R=C+D\), \(J=W+E-D\), with \(D,E\ge0\). The transfer (3) there holds for C as well: its positive input is a fixed finite prime-product partition with the same coordinate and product tests. More generally it holds for signed fixed linear combinations of such bounded rough inputs with fixed positive cutoff; this does **not** allow arbitrary coefficients depending on the opposite member of the pair. For these fixed inputs \(m_X(|F|)=O(1)\) and the small-sieve error in the proof remains negligible. Consequently
\[
 [C,C]+[C,D]+[D,C]=2gc-Y+[C,E]+[E,C]+\mathrm{err}.
\]
This is the nonnegative part of \([R,R]\) that just deletes \([D,D]\), **not** the further deletion of high-high pairs. Since the two E terms on the right have favorable sign, the full expansion in CI-folded §§4–5 gives
\[
 b_X\ge 2g(c+1-e)-g^2-e-Y+\mathrm{err}.
\]
The quantity \(c+1-e=g-m_X(D)+o(1)\) is at most \(g+o(1)\), so the quadratic is nonincreasing over the relevant range up to negligible errors. In the successive parameter limits \(g\le G=3.0982\) and \(e\le e_0=.035282\) in limsup, with strict slack; the bound is weakest on replacing them by \(G,e_0\). More explicitly the derivative in g is \(-2m_X(D)+o(1)\) at g and decreases thereafter, while at G the expression decreases in e. The quantity \(G(G-2)+(2G+1)e_0\) equals \(3.6563466248\). The strictly larger rounded constant in (2) absorbs all parameter errors by choosing the auxiliary parameters sufficiently accurately. Both sides of (2) are free of those choices.

## 2. The signed variant

Instead define \(K=T(1-k/2)\) without clipping, \(B=K-P=C-E\), \(z_X=m_X(B)\), \(Y_{\pm}=[B,B]+[B,P]+[P,B]\). This time \(K=W-D\). By (3) of CI-folded, including its extension to C,
\[
 b_X+Y_{\pm}=[K,K]
    =2g(1+z_X)-g^2+[D,D]+\mathrm{err}.
\]
Here the only deleted term is a nonnegative square in the sense of actual nonnegative inputs, not positivity of a shifted quadratic form on arbitrary functions. Thus
\[
 \boxed{\quad b_X\ge 6.1964\,z_X-3.402444-Y_{\pm}+o(1).\quad}        \tag{3}
\]
This uses \(G(G-2)=3.40244324\). It is the same family of tests with an arithmetic signed correction; it is not a second independent gain. Expanding \(B=C-E\) and bounding \([E,E]\) recovers (2). The two inequalities can also retain the additional favorable terms \([D,D]\) or \([E,P]+[P,E]+[C,E]+[E,C]\) with their original signs.

## 3. A diagnostic that keeps the observed normalization

The independent product value of Y would be \(c_X^2+2c_X\). Completing the square, the excess of the proposed right side \(6.1964c_X-3.657\) over that value is
\[
            (2.0982)^2-3.657-(2.0982-c_X)^2.
\]
From \(1.3747\le c_X\le2.1335\) eventually (CI-folded §§1,5), this is greater than .22. An absolute saving of 1 in the double-prime term without any change in the whole weighted rough-pair count would push Y up by 1 and defeat this test. Neither diagnostic is an assertion of independence or an integer counterexample. For disjoint accounting, split (1) by the zero/one mark on each composite, keeping the \(1/2\) and \(1/4\) factors. Control the two orientations separately; no symmetry of the one-sided shifts is required.
