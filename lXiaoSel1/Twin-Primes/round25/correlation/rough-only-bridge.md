# R25b · An untruncated return formula for the original pair, with no sign or primality filter in the measurements

**Consequence of [original-rows.md](original-rows.md), with its paper dependencies.** This is a measurement identity at error \(o(H)\), not a bound forcing the desired sign. The arithmetic at the original dyad is not discarded. In particular it would be wrong to treat the two conditional measurements as independent.

## 1. Observables

Keep \(X,L,\ell,H,S,\nu,\eta,Y_k,\mathcal B,M\) from R25a. Put \(Y=Y_1+Y_2+Y_3\), so \(Y(n)=1_{P^-(n)>X^{.265}}\) throughout the argument, as \(n\ll X B_*=X^{1+o(1)}\). Fix a real \(d\in[.265,1/2)\) and restrict the original sample to
\[
        \mathcal C_d=\{X<h\le2X:P^-(h),P^-(h+\nu)>X^d\}.
\]
The multiplier uses the **whole** window set \(\mathcal B\), excluding \(b=1\); write
\[
 W=\sum_{b\in\mathcal B} b^{-1}\sim M,\quad
 \mu=W^{-1}\sum_{b\in\mathcal B}\Omega(b)/b,\quad
 s^2=W^{-1}\sum_{b\in\mathcal B}(\Omega(b)-\mu)^2/b.
\]
These only involve the multiplier list. For either endpoint \(x=h\) or \(h+\nu\), use an independently fixed sign \(\eta=\pm2\) and the observable
\[
 \mathcal A_x(f)=\frac L{S(c_1+c_2+c_3)W}\sum_{b\in\mathcal B}
            \frac{Y(xb+\eta)}{b}\,f(\Omega(xb)).
\]
Here \(c_1,c_2,c_3\) refer to the extension cutoff .265, **not** d. Nothing requires the extended output to be prime. Define
\[
 \Phi(x)=\mathcal A_x\left(\frac{(t-\mu-5/2)^2-s^2-1/4}{2}\right),
 \qquad
 \Psi(x)=\mathcal A_x\left(1-2(t-\mu-2)^2+2s^2\right).
\]
Thus these are centered second moments of total factor counts among extensions. For \(d>1/3\) we may instead use the **linear** scores
\[
           \Phi(x)=\mathcal A_x(2+\mu-t),\qquad
           \Psi(x)=\mathcal A_x(2t-2\mu-3).
\]

For the original twin count \(b_X=H^{-1}\#\{X<h\le2X:h,h+\nu\text{ prime}\}\), write \(N_d=|\mathcal C_d|\). Then
\[
 \begin{split}
  b_X&=H^{-1}\sum_{\mathcal C_d}\Phi(h)\Phi(h+\nu)+O(M^{-1+o(1)}),\\
  H^{-1}\sum_{\mathcal C_d}\lambda(h)\lambda(h+\nu)
       &=H^{-1}\sum_{\mathcal C_d}\Psi(h)\Psi(h+\nu)+O(M^{-1+o(1)}),\\
  H^{-1}\sum_{\mathcal C_d}(\lambda(h)+\lambda(h+\nu))
       &=H^{-1}\sum_{\mathcal C_d}(\Psi(h)+\Psi(h+\nu))+O(M^{-1+o(1)}).   \tag{1}
 \end{split}
\]
Both multipliers in a product are summed **separately**, not constrained to coincide. The estimates hold on every subset of original rows, replacing the left sides by their restrictions. In particular, if \(N_d\gg H\), the equal-parity fraction equals
\(1/2+\sum_{\mathcal C_d}\Psi(h)\Psi(h+\nu)/(2N_d)+O(M^{-1+o(1)})\)
and the fraction of odd endpoints equals
\(1/2-\sum_{\mathcal C_d}(\Psi(h)+\Psi(h+\nu))/(4N_d)+O(M^{-1+o(1)})\).
The [R25 real two-rough lower bounds](../lead/signed-pairs.md) allow e.g. \(d=.35918\) with the linear scores. All sums in the measurement side require only lower cutoffs on least factors, harmonic weights, and ordinary total factor moments. No \(\Omega(b)\)-parity class, parity of either original endpoint, or extension primality label is selected.

## 2. Row error and higher moments

Use \(\sum_{b\in\mathcal B}2^{\Omega(b)}/b\le\prod_{z<p\le y}(1-2/p)^{-1}\ll M^2\). In particular the harmonic probability has \(\mu=O(1+\ell)\), \(s^2=O((1+\ell)^2)\), and the terms with \(\Omega(b)>C_0\ell\) may be omitted from all the scores and harmonic moments at error \(O_A(L^{-A})\) uniformly in x by choosing \(C_0\) sufficiently large (use the trivial \(O(L^2)\) bound for the quadratic and the extra L). For fixed original \(j=\Omega(x)=1,2,3\), apply R25a (1) to the bounded rescaling of \(F(r)=f(j+r)\) on the retained range, paying only \((1+\ell)^{O(1)}\). Use the three possible j separately and sum over output classes. For the second endpoint reverse \(\nu\), changing \(O(1)\) boundary terms of polylogarithmic size. By additivity of \(\Omega\) the harmonic means of the quadratic scores are exactly
\[
          ((j-5/2)^2-1/4)/2,\qquad 1-2(j-2)^2,
\]
which take the values \((1,0,0)\) and \((-1,1,-1)\). For \(d>1/3\) only \(j=1,2\) occur for large X and the linear scores have the same values there. For either endpoint the errors \(e=\Phi-1_{\mathbb P}\) and \(e=\Psi-\lambda\) therefore satisfy
\[
                     H^{-1}\sum_{\mathcal C_d}|e|\ll M^{-1}(1+\ell)^{C_1}.
\]
This does not by itself justify multiplying the unclipped estimates.

For every fixed integer \(r\ge3\),
\[
              H^{-1}\sum_{\mathcal C_d}|\mathcal A_x(1)|^r
                        \ll_r (1+\ell)^{C_r}.                            \tag{2}
\]
To prove this, orient the edge so x is first and expand the power. Terms with repeated multipliers cost \(O_r(L^r/z)\) after normalization by \(|\mathcal C_d|\ll H\), \(\sum b^{-2}\le W/z\). For distinct \(b_i\), upper-sieve the forms \(x,x+\nu,b_i x+\eta\) for \(1\le i\le r\) through \(X^{\delta_r}\) with \(\delta_r=.01/(r+2)\). Here \(\nu\) has the appropriate orientation. The \(r+2\) roots are distinct except at prime divisors of
\[
 2\prod_i b_i(\nu b_i-\eta)\prod_{i<j}(b_i-b_j),
\]
a nonzero integer of size \(X^{o_r(1)}\). As in R25a §2 the total loss on this set is \((1+\ell)^{O_r(1)}\) by splitting at L. If some prime excludes all classes there is no contribution. The Selberg square of level \(X^{.1}\) suffices: the expected log divisor is at most \((.01+o(1))L\), and endpoint errors \(O_r(X^{.2+o(1)})\) are negligible. Thus the count of original x per tuple is \(O_r(X(1+\ell)^{C_r}/L^{r+2})\). Summing the reciprocal weights and multiplying by \((L/W)^r\) proves (2). The same bound, with another log-log power, holds for either error by the truncation at the start of this section.

Interpolate absolute first and r-th moments:
\[
 H^{-1}\sum_{\mathcal C_d}|e|^2
  \ll_r M^{-(r-2)/(r-1)}(1+\ell)^{O_r(1)}
  =O\big(M^{-1+o(1)}\big)
\]
in the sense of a bound \(O_\epsilon(M^{-1+\epsilon})\) for every fixed \(\epsilon>0\), choosing r first. Cross-products of errors are handled by Cauchy; terms with a single error by its first moment since the target functions have modulus at most one. This proves (1) even with arbitrary bounded original-row weights.

## 3. What remains open

A positive limsup of the first **signed product of centered measurements** in (1) is sufficient for infinitely many twins. We do not prove it. Marginal counts, positivity of the uncentered measures, or Cauchy upper bounds do not give such a lower bound. The measurement uses no explicit original sign, but \(\Omega(xb)=\Omega(x)+\Omega(b)\) is precisely how its centered average retains the missing information. Indeed replacing \(Y(xb+\eta)\) by its average scalar \(S(c_1+c_2+c_3)/L\) makes the scores exactly the original labels, pointwise. What is proved is that **genuine** shifted rough measurements have the same joint averages at the stated precision. There is no new prohibition on complete opposite parity of the original rows from that replacement alone.
