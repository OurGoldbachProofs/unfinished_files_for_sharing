# R97-L11 · Sharp cost of nonnegative prime-mark packets, without a square hypothesis

This is a **local limitation** for the [L10](sloping-large.md) design, not a negative result on twin primes. It also gives a test for candidate signed replacements. The parity idea is classical: compare the Selberg example recorded by [Ford–Maynard, §1, p.2](https://arxiv.org/pdf/2407.14368v1#page=2). We use the opposite sign and an odd arithmetic weight to match \(1/\phi(e)\), then [Maynard I v2, Thm 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) to obtain a statement about genuine shifted primes. No historical priority is asserted.

## 1. Actual statement and the role of the sign

Keep either fixed \(h=\pm2\), \(X<n\le2X\), \(L=\log X,\ H=\mathfrak S_2 X/L^2,\ [g]=H^{-1}\sum_n 1_{\mathbb P}(n+h)g(n)\), and \(c_X=[1]\sim L/\mathfrak S_2\). Let \(k\ge4\) be fixed. Write
\[
 r_q=\tfrac12-\log_X q,\quad \mathcal Q=\{q\ \text{prime}: e^{-k}\le r_q\le1/50\},
 \qquad t_q=\lambda r_q,\qquad 0<\lambda<2.
\]
Here \(\lambda\) is fixed in each X limit and may depend on k. Consider any real packets
\[
 U_q(m)=\sum_{e\mid m} u_q(e),\quad u_q(1)=1,\quad
 u_q(e)=0\ \text{unless e is odd squarefree and }e\le X^{t_q},
 \quad |u_q(e)|\le C_k\tau(e)^{C_k}.
\]
They may depend jointly on X and q, even a posteriori within these bounds. Suppose \(U_q(m)\ge0\) on odd integers m. In fact it suffices that this hold on odd n in the dyad divisible by q, **without** a primality condition on \(n+h\). Then
\[
 \boxed{\displaystyle
   \sum_{q\in\mathcal Q}
    \left(\frac{2}{t_q\phi(q)}
                   -[1_{q\mid n}U_q(n)]\right)_+=o_X(1).}            \tag{1}
\]
Equality of the prices in total variation up to \(o_X(1)\) is attained by the L9 square with radius \(X^{t_q/2}\). This is an all-order statement, with no order cutoff on the cofactor. Thus
\[
 \liminf_X\sum_{q\in\mathcal Q}
        [1_{q\mid n}U_q(n)]\ \ge\
 \frac4\lambda\left(k+\log\frac{1/2-e^{-k}}{24}\right).             \tag{2}
\]
The constant is sharp on the stated window. It does not assume square weights, monotonicity in the exponent, or independence of the cofactor primes on an actual row.

In particular if \(\lambda=2-O(1/k)\) with \(\lambda<2\), removing rows where q is least still leaves \(\ge 2k-O(1)\) in liminf. Among tests with an additional **proved** \(O(\sqrt k)\) bound in limsup for this window’s price on \(\Omega(n)\ge k+2\), that gives \(\ge2k-O(\sqrt k)\) even on the low orders with q not least. The latter hypothesis holds for the specific L10 square by L9 §§4–5. We do **not** assume it for arbitrary packets. In the L10 scheme high and low have the same leading charge; nonnegativity and the prescribed transfer with a small discarded-order cost leave no room to decrease that leading coefficient just by optimizing the polynomial.

## 2. A weighted parity dual

For odd m define
\[
 c(m)=\prod_{p\mid m}\frac{p-1}{p-2},\qquad
 b(d)=\mu^2(d)\prod_{p\mid d}(p-2)^{-1}\quad(d\ {\rm odd}),\qquad
 \lambda_L(m)=(-1)^{\Omega(m)} .
\]
Choose fixed \(0<\epsilon<1/20\) and set \(Y_q=X^{t_q+\epsilon}\). For each odd squarefree \(e\le X^{t_q}\) and each fixed A,
\[
 \frac{\mathfrak S_2}{Y_q}
 \sum_{\substack{Y_q<m\le2Y_q\\m\text{ odd}\\ e\mid m}}
 c(m)(1-\lambda_L(m))
 =\frac1{\phi(e)}+
   O_{A,\epsilon}\left(\frac{c(e)}{e L^A}\right).                    \tag{3}
\]
Indeed write \(m=ej\), \(M=Y_q/e\ge X^\epsilon\). We have
\(c(ej)=c(e)\sum_{d\mid j,(d,e)=1}b(d)\) for odd j. The unsigned sum has main term
\[
  \frac{c(e)M}{2}\prod_{p\nmid 2e}
      \left(1+\frac1{p(p-2)}\right)
          =\frac{Y_q}{\mathfrak S_2\,\phi(e)}.
\]
The product over all odd primes is \(2/\mathfrak S_2\); removing a prime in e gives the multiplier
\((p-1)/(p-2)\cdot(1+1/(p(p-2)))^{-1}=p/(p-1)\).
The total boundary and omitted-tail error is \(O(c(e)\sqrt M)\) since \(\sum_{d\ {\rm odd}} b(d)/\sqrt d<\infty\) by the Euler product. For the signed sum use complete multiplicativity of \(\lambda_L\) after the same expansion. At \(d\le\sqrt M\) use the classical arbitrary log-power saving for the Liouville sum up to \(M/d\) or \(2M/d\) restricted to odd integers. This follows from the corresponding PNT estimate for Möbius sums by \(\lambda_L(v)=\sum_{a^2\mid v}\mu(v/a^2)\), splitting at \(a=(M/d)^{1/4}\), then subtracting even v using \(\lambda_L(2v)=-\lambda_L(v)\). At \(d>\sqrt M\) the absolute bound is \(O(c(e)M^{3/4})\) by the same convergent product. This proves (3).

Summing (3) against \(u_q(e)\) gives, uniformly in the permitted family and q,
\[
 M_q:=\sum_e\frac{u_q(e)}{\phi(e)}
 =\frac{\mathfrak S_2}{Y_q}\sum_{\substack{Y_q<m\le2Y_q\\m\text{ odd}}}
       c(m)(1-\lambda_L(m))U_q(m)+O_{k,\epsilon}(L^{-3}).             \tag{4}
\]
Indeed \(c(e)\le\tau(e)\) and \(\sum_{e\le X}\tau(e)^J/e\ll_J L^{2^J}\) for fixed integer J, so one first takes A sufficiently large. All estimates are in the X limit with k fixed.

On these artificial inputs U is nonnegative under either sign hypothesis in §1. For the dyad-only hypothesis choose a prime s in \((X/(qm),2X/(qm)]\). Such a prime exists by Bertrand's postulate for X sufficiently large and is \(>X^{t_q}\), since \(1-\log_X q-2t_q-\epsilon>.36\). Thus \(n=qms\) is odd in the dyad and \(U_q(n)=U_q(m)\); we do **not** claim \(n+h\) prime here. On every prime m in the dual interval, \(U_q(m)=1\). Keeping just these terms in (4) gives
\[
           M_q\ \ge\ \frac{2\mathfrak S_2}{(t_q+\epsilon)L}
                                  +o_{k,\lambda,\epsilon}(1/L) .    \tag{5}
\]
Here the 2 is from \(\lambda_L(m)=-1\) on primes. The use of a larger scale \(Y_q\) than the support is essential; no PNT estimate at a bounded quotient was used.

## 3. Transfer and sharpness

On the actual shifted-prime sample, the moduli are qe with q the unique largest prime. The budget is \(\log_X e+2\log_X q\le1-(2-\lambda)e^{-k}\); the other two budgets are at most 3.84 and 9.92, respectively. The argument of [L10 §2](sloping-large.md) applies to these coefficients with any fixed divisor-power loss by increasing the logarithmic saving. At the common two endpoints it gives
\[
     \sum_{q\in\mathcal Q}\left|
         [1_{q\mid n}U_q(n)]-\frac{c_X M_q}{\phi(q)}\right|=o_X(1).  \tag{6}
\]
No model replacement of a low-order prime count is needed. Insert (5) in (6). The limiting total of \(\sum_{q\in\mathcal Q}1/\phi(q)\) is finite and \(t_q\ge\lambda e^{-k}\). First send X to infinity, then \(\epsilon\downarrow0\), proving (1). With the L9 square, \(M_q=1/S(X^{t_q/2})=2\mathfrak S_2/(t_q L)+O_{k,\lambda}(L^{-2})\), proving sharpness. Mertens gives the limiting sum of the comparison prices as \(\int_{e^{-k}}^{1/50}2\,dr/(\lambda r(1/2-r))\), equal to (2). If q is least then \(U_q(n)=1\), and all such n in the window have \(P^-(n)\ge X^{.48}\); each has only one least prime. The two-root upper estimate on \(n,n+h\) through \(X^{1/1024}\) thus removes at most \(O(1)\) uniformly, as claimed.

For **signed** candidates keep the following explicit defect term, where \(u_-=\max(-u,0)\):
\[
 \mathcal E_q(\epsilon)=
 \frac{c_X\mathfrak S_2}{Y_q\phi(q)}
   \sum_{\substack{Y_q<m\le2Y_q\\m\text{ odd}}}
       c(m)(1-\lambda_L(m))(U_q(m))_- .
\]
The same proof, retaining the negative terms in (4), gives
\[
 \sum_{q\in\mathcal Q}
  \left(\frac2{(t_q+\epsilon)\phi(q)}
           -[1_{q\mid n}U_q(n)]-\mathcal E_q(\epsilon)\right)_+
                   =o_X(1).
\]
Thus to improve the true full packet price one must locate a matching negative charge on **odd-order composite** parity-dual inputs, or change the support/normalization; a sign change on even orders alone is invisible. This says nothing against joint cancellation between different labels that does not satisfy the packetwise sign condition. Nor is it an impossibility result for a test bounded only on the actual prime-shift rows.

[packet_floor97.py](packet_floor97.py) checks the divisor-density products, exact finite double counts and a signed-defect test; it is not a finite proof of any PNT error term.
