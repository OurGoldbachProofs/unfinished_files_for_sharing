# R97-L46 · Single odd orders and the first harmonic on a much wider rim

**Scope.** This uses [Hughes v1, Theorem 12 second display and the
Theorem 36 starts](https://arxiv.org/html/2612.15815v1#S10) as in
[L31 §§2–3](occupied.md) and [L43](rim-phase.md), not as a reproof of
that preprint. We use only marks **below** exponent \(1/2\) on the log scale,
even if the rim exponent is close to 1. This is an absolute obstruction
for the sharp test A, not a price for the different smooth square in R97y.

## 1. Claims, orders and support

As in L43 let \(h=\pm2\) separately, \(L=\log X,\ \ell=\log L\),
\(H=\mathfrak S_2X/L^2,\ [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n)\),
\(A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d)\), \(A_\pm=(|A|\pm A)/2\) and
\(v=\log(\sqrt n/P^+(n))\). Now let
\[
 0<\alpha<\theta<\min(1/2,\beta),\quad \beta<1,\qquad
 U=L^\alpha,\quad T_0=L^\theta,\quad T=L^\beta,\quad
 Y=e^U,\quad Z_0=e^{T_0},\quad Z=e^T,\quad R=T/U,\quad S=L/(2T).
\]
Define
\[
 a=4/\pi,\quad \lambda_0=a/2,\quad \nu=a-1,\quad
 d_0=\log(T_0/U),\quad d_1=\log(T/T_0),\quad b=\log S,\quad
 \Lambda=a(d_0+d_1)+b.
\]
All three of \(d_0,d_1,b\) are positive constant multiples of \(\ell\)
up to \(O(1)\), once X is large. Take a fixed nonzero \(W\ge0\) smooth
compactly supported in \((0,1)\). On \(Y<p\le Z\) take
\[
 \chi(p)=\frac{\overline{1-e^{-ix}}}{|1-e^{-ix}|},\qquad x=\log p/U,
\]
with value i at a zero. Use
\(\zeta(n)=e^{-iv/U}\prod_{Y<p\le Z,\ p\mid n}\chi(p)\).
Use the same convergent \(c_0=\int_1^\infty(2|\sin(t/2)|-a)\,dt/t\) as L43,
and put
\[
 C_W=\frac{4e^{c_0-\gamma(1+\lambda_0)}}{\Gamma(\lambda_0)}
                 \int_0^1W(u)u^{\lambda_0-1}du>0 .
\]
Require \(\mu^2(n)=1,\ P^-(n)>Y,\ 0<v<T\).
Let \(\mathcal C=\mathcal C(j_0,j_1,k)\) additionally record **exactly**
\(j_0,j_1,k+1\) prime factors in \((Y,Z_0],(Z_0,Z],(Z,\infty)\)
respectively, where
\[
 j_i=a d_i+O(\sqrt\ell),\qquad k=b+O(\sqrt\ell),\qquad
 m=j_0+j_1+k\ \text{even}.
\]
Thus \(\Omega(n)=m+1\) is odd. Write
\[
 L_{\mathcal C}=\frac1{RS}
       \frac{(a d_0)^{j_0}}{j_0!}\frac{(a d_1)^{j_1}}{j_1!}\frac{b^k}{k!}.
\]
For **each** fixed integer r, uniformly over those orders with a fixed
constant in the O terms,
\[
 \boxed{\quad
 \frac{[1_{\mathcal C} A W(v/T)\zeta(n)^r]}{L_{\mathcal C}}
   = i C_W(1_{r=1}-1_{r=-1})+o(1),\qquad
 [1_{\mathcal C} A W(v/T)]\ll_{W,N}L^{-N}\quad(N>0).
 \quad}                                                           \tag{1}
\]
Constants may depend on fixed exponents, h and order-window constants.
The layer size here is \(L_{\mathcal C}\asymp R^\nu/\ell^{3/2}\)
by Stirling. For either sign,
\[
 \liminf_X\frac{[1_{\mathcal C} A_\pm W(v/T)]}{L_{\mathcal C}}
 \ \ge\ \frac{2}{\pi} C_W.                                          \tag{2}
\]
The liminf applies to any such sequence of order triples. In particular
for each even \(m=\Lambda+O(\sqrt\ell)\), **without** prespecifying the
three counts, and for each \(0\le u_0<u_1\le1\), let \(\mathcal A_m\)
mean \(\mu^2(n)=1,\ P^-(n)>Y,\ \Omega(n)=m+1,\ u_0<v/T<u_1\).
Then
\[
 \boxed{\liminf_X
 \frac{[1_{\mathcal A_m}A_\pm]}{\Lambda^m/(RS\,m!)}
 \ \ge\
 \frac{8 e^{c_0-\gamma(1+\lambda_0)}}{\pi\Gamma(\lambda_0)}
       \frac{u_1^{\lambda_0}-u_0^{\lambda_0}}{\lambda_0}.}              \tag{3}
\]
This is \(\gg R^\nu/\sqrt\ell\) **per order**, and summing over a central
window gives \(\gg R^\nu\) at every fixed \(\beta<1\). Thus one obtains
any power of L strictly below \(4/\pi-1=.27323954\ldots\).
We do **not** use a signed estimate on the complement of the displayed
order triples when deriving (3). In particular (3) is not a claim of
arbitrary log saving for the whole unstratified layer.

## 2. Last large prime, and transfer only through the low band

On \(\mathcal C\) the prime d with \(v=\log(\sqrt n/d)\in(0,T)\) is
unique and automatically largest. Indeed \(k\ge3\) eventually. If another
prime \(d'\ge d\) divided n, then \(n/(dd')\le e^{2v}<Z^2\), whereas
it contains at least \(k-1\) primes \(>Z\). Conversely one can mark **any**
prime d in that rim without a correction. With \(N=n/d,\ \mu(N)=1\)
and \(y_i=\log p_i/T\) for the \(j=j_0+j_1\) middle labels, complementing
the divisors of N gives exactly
\[
 A(n)=-2 D_{\mathbf y}(u),\qquad
 D_{\mathbf y}(u)=\sum_{I\subseteq[j]}(-1)^{|I|}1_{y_I<u},\quad
 u=v/T,\quad y_I=\sum_{i\in I}y_i.                                  \tag{4}
\]
Here the unselected divisors on one side have reciprocal complement below
\(N/\sqrt n=e^v\); equality cannot occur on a squarefree n. Each divisor
below \(e^v\) uses middle primes only. This prevents the \(T^2/L\) overlap
cost in [L39 §4](rim.md), which would not suffice in the present range.

Define \(I_0=(1/R,T_0/T]\), \(I_1=(T_0/T,1]\), let
\(d\mu=\prod_{i=1}^{j}dy_i/y_i\,(j_0!j_1!)^{-1}\)
on \(I_0^{j_0}\times I_1^{j_1}\), and put
\[
 J_k(t)=\frac1{k!}\int_{x_i>1,\ \sum x_i=t}
                 \frac{dx_1\cdots dx_{k-1}}{\prod_i x_i}.
\]
Writing \(\chi_0(x)=\overline{1-e^{-ix}}/|1-e^{-ix}|\) with the same
convention, the numerator in (1) equals, up to \(O_N(L^{-N})\),
\[
 -2\int_X^{2X}\!\frac{dt}{X}\,\frac{L}{\log(t+h)}
 \int_0^1 W(u)e^{-irRu}\frac{L}{\tfrac12\log t-Tu}
 \int D_{\mathbf y}(u)\prod_i\chi_0(Ry_i)^r\,
 J_k\left(S+u+\frac{\log(t/X)}{2T}-\sum_i y_i\right)d\mu\,du .          \tag{5}
\]
Here are details of the uniformity needed from the earlier transfer.

* Take \(0<\kappa<\min(\alpha,(1-2\theta)/3)\) and the four starting points
  \(2^{-i}L^\kappa,\ i=0,1,2,3\), as in [L37 §2](prime-peak.md).
  Use complete log octaves **inside \((U,T_0]\) only**. They cover all
  but end pieces of bounded harmonic mass. Fix a desired saving and
  then \(K_0\) as in L31 §2. Failure to find \(K_0\) occupied octaves
  in any one family puts all \(j_0\) low labels into a set of reciprocal
  mass \(O_{K_0}(1)\), with \(O_{K_0}((1+\ell)^{4K_0})\) choices.
  On both the integers and the model the cost is
  \(L^{O(1)}O_{K_0}(1)^{j_0}/j_0!=O_N(L^{-N})\): use
  \(1_{n\sim X}\le 2X/n\), \(2^j\) for (4), and the remaining
  \((O(\ell))^{j_1+k}/(j_1!k!)\), with d harmonic. This works because
  \(j_0\) has a positive linear coefficient of \(\ell\).
* Select the first qualifying family and its first \(K_0\) occupied
  octaves. In \(n=gP_*\) average one prime per such octave. The weight
  \(1/\prod(1+\omega_i(g))\), exact counts after adding these primes,
  selection checks, and all possible d's are external on g; the four
  octave families are disjoint as log intervals. A repeated selected
  prime costs \(O(X/Y)\) times log powers. Separate the inequality
  \(\log(de)<\frac12\log n\) for a selected divisor e in (4) at a
  common width \(L^{-D_0}\) and Fourier-expand the smooth \(\log n\)
  factors as in L31 §2. The transition zone has at most
  \(O(XL^{1-D_0}+\sqrt X)\) divisor pairs times fixed powers of L.
  A selected prime then has weight \(\chi(p)^r p^{it_i}\) for a
  common frequency in each selected band, depending only on band,
  Fourier variables and whether it goes into e. No individual
  frequency is chosen after observing the marked primes. The cost
  \(\ell^{O(K_0)}2^{K_0}\) is subpolynomial in L for fixed \(K_0\);
  the \(L^{O(1)}\) external assignment and smoothing costs are fixed
  before \(K_0\). The second display of Hughes Theorem 12 with shift
  \(-h\) (same endpoint adjustment as L31) therefore replaces
  \(P(n+h)\) by \(\Lambda_z(n+h)/\log(n+h)\),
  \(\Lambda_z(m)=1_{P^-(m)>z}\prod_{p\le z}(1-1/p)^{-1}\), for sufficiently
  large fixed \(z=L^{B_0}\). Undo cutoff smoothing on that model.
* Restore the whole model by the same sparse bound. Use the unscaled
  log boxes of [L31 §3](occupied.md), with d distinguished and one
  large prime free for BV. All coordinates have log \(\ge U\);
  even the modulus \(z^{O(\ell^2)}\) is admissible. The resulting
  local factor is \(2\prod_{2<p\le z}(1-1/(p-1)^2)=\mathfrak S_2+O(1/z)\).
  There are \(O(R)\) jumps of each middle phase; split there, paying
  at most polynomially many boundary planes as in L31. All other
  test variations and \(2^j\) cost a fixed log power. A sufficiently
  fine inverse-log mesh and arbitrary PNT/BV precision give the error
  above. For the Jacobian use total log \(\log t\) and
  \(\log d=(\log t)/2-Tu\): the free large label contributes \(1/T\)
  on the simplex and d contributes \(T\,du/(\frac12\log t-Tu)\).
  The two factors L come from dividing by H. There is no extra k
  or \(k+1\) since d is already distinguished, leaving \(1/k!\).

## 3. The large-label simplex

On \(t\asymp S\) we have uniformly for any integer l fixed,
\[
 |J_k^{(l)}(t)|\ll_l S^{-1-l} b^k/k!\quad(l\ge0),\qquad
 J_k(S)\sim e^{-\gamma}\,S^{-1} b^k/k!.                              \tag{6}
\]
In fact split \(t=\sum x_i\) in \(tJ_k(t)\). Symmetry gives
\[
 tJ_k(t)=\frac1{(k-1)!}\int_{x_i>1,\ \sum_{i<k}x_i\le t-1}
                        \prod_{i<k}\frac{dx_i}{x_i}.
\]
This both gives the bound at l=0 and gives
\((tJ_k(t))'=J_{k-1}(t-1)\) for \(k\ge2,t>k\).
Iterate using \(k/b=1+o(1)\); all needed arguments remain far above k.
At \(t=S\) divide by \(b^{k-1}/(k-1)!\). The probability is that
\(k-1\) independent variables of density \(dx/(b x)\) on \((1/S,1]\)
sum to at most \(1-1/S\). Their sum tends in law to the Poisson sum with
intensity \(dx/x\), by raising
\(1+b^{-1}\int_{1/S}^1(e^{itx}-1)\,dx/x\) to the power \(k-1\).
As calculated in [L43 §3](rim-phase.md) its distribution function on
\([0,1]\) is \(e^{-\gamma}x\), continuous at 1. This proves (6).

Taylor-expand \(J_k\) in (5) about S to any fixed order \(l_0-1\).
The remainder costs
\[
 \ll_{l_0} S^{-1} b^k/k!\, (C\ell/S)^{l_0}
                   \,2^j\,d_0^{j_0}d_1^{j_1}/(j_0!j_1!).
\]
For each requested N choose \(l_0\) sufficiently large to make this
\(O_N(L^{-N})\), since \(1-\beta>0\).
Each term reduces to the next calculation with a multiplier
\((\sum_i y_i)^l\), a smooth weight on the same compact interval
and the same large-label factor times \(O(S^{-l'})\), where \(l'\)
is the Taylor degree and \(0\le l\le l'\).
The weight and all fixed derivatives are bounded uniformly in t.

## 4. Middle harmonics

Let \(W_0\) be any such weight. Normalize the middle integral by
\(P_j=(a d_0)^{j_0}(a d_1)^{j_1}/(j_0!j_1!)\).
For \(r\ne0\), integrating \(W_0(u)e^{-irRu}\) from \(y_I\)
to infinity gives first term \(W_0(y_I)e^{-irRy_I}/(irR)\).
Continue any fixed number of times with the successive derivatives of
\(W_0\). The remainder is negligible to arbitrary log precision against
\(2^j d_0^{j_0}d_1^{j_1}/(j_0!j_1!)\) by taking enough steps since
\(\beta>\alpha\). In the first term Fourier inversion, convention
\(\widehat W_0(t)=\int W_0(u)e^{-itu}\,du\), yields
\[
 \frac{P_j}{irR}\int_{\mathbb R}\frac{\widehat W_0(t)}{2\pi}
 \left.(i^{-1}\partial_s)^l
       \prod_{i=0,1}\left(\frac{K_{i,r}(s,t)}{a d_i}\right)^{j_i}
 \right|_{s=0}dt,\quad
 K_{i,r}(s,t)=\int_{I_i}\chi_0(Ry)^r e^{isy}
                 (1-e^{-irRy+ity})\frac{dy}{y}.                      \tag{7}
\]
For every fixed nonzero r, at \(s=t=0\),
\(K_{i,r}=a_r d_i+O_r(1)\), where \(a_r=0\) for even r and
\(a_r=4i(-i)^r/(\pi r)\) otherwise. This follows on one period
\(0<x<2\pi\) from \(\chi_0(x)=-i e^{ix/2}\) and hence
\(\chi_0(x)^r(1-e^{-irx})=2i(-i)^r\sin(rx/2)\). In particular
\(a_{1}=a_{-1}=a\), and \(|a_r|<a\) for all other nonzero r.
The t perturbation is at most \(C+2\log(2+|t|)\) in modulus;
each positive s derivative of each kernel is bounded by 2.
Since \(j_i/(a d_i)\to1\), all normalized integrands before the
Schwartz factor are bounded by a fixed polynomial in \(2+|t|\),
also with the finitely many derivatives. They tend to zero for
\(|r|\ge2\). Thus only the first Taylor and first integration terms
can survive at scale \(P_j/R\).

For \(r=1,l=0\), the two normalized powers together tend to
\[
 \exp\left(c_0+\lambda_0\int_0^1(e^{ity}-1)\frac{dy}{y}\right).
\]
Indeed the combined constant after subtracting \(a(d_0+d_1)\)
at \(t=0\) is the truncated defining integral for \(c_0\).
For the t correction use
\(-\chi_0(x)e^{-ix}=\overline{\chi_0(x)}\), whose periodic mean
is \(2/\pi\), against the continuous function \((e^{ity}-1)/y\).
The individual corrections are bounded for fixed t, so each power
may be exponentiated at first order. Fourier inversion using the
Poisson sum of intensity \(\lambda_0\,dy/y\) gives
\[
  \frac{P_j}{iR}\,
  \frac{e^{c_0-\gamma\lambda_0}}{\Gamma(\lambda_0)}
           \int W_0(u) u^{\lambda_0-1}\,du+o(P_j/R).
\]
The exterior coefficient in (5) tends smoothly to \(-4\) before
multiplying by \(J_k(S)\). This proves the r=1 assertion; conjugation
gives r=−1.

For r=0 write \(W_0(u)=e^{-u}(e^u W_0(u))\) and Fourier-invert the
parenthesis. Integrating from \(y_I\) gives an extra \(1/(1-it)\),
and kernels \(\int_{I_i}e^{isy}(1-e^{-(1-it)y})dy/y\) before taking
the same derivatives, **without** any \(1/R\) claim.
Their moduli at s=0 are \(\le C+2\log(2+|t|)\) and their positive
derivatives bounded by 2. For any fixed \(D>1\) use
\(u^k/k!\le D^{-k}e^{Du}\) in the two unnormalized powers divided
by their factorials, reducing the exponents by at most l under differentiation.
This gives \(O_{D,l}(D^{-j}(2+|t|)^{O(D)})\) before the Schwartz weight.
Since \(j\gg\ell\), take D large enough for every prescribed saving.
Together with (5) and (6) this completes (1).

## 5. Testing the signs and summing the three counts

For fixed n write \(\zeta(n)=e^{it}\). The Fejér sum of order N of
\(\operatorname{sgn}(\sin t)\) is bounded by 1 in absolute value by
positivity of the Fejér kernel and has first sine coefficient
\((4/\pi)(1-1/(N+1))\). Test A against this *fixed finite polynomial*.
By (1) all higher harmonics are negligible in this normalization;
take the liminf in X before \(N\to\infty\). It follows that
\(\liminf[1_{\mathcal C}|A|W]/L_{\mathcal C}\ge(4/\pi)C_W\).
The r=0 assertion gives (2). This does not assert weak convergence of
a family of signed measures of possibly unbounded variation.

At fixed m the sum of \(L_{\mathcal C}\) over all nonnegative triples
is \(\Lambda^m/(RS\,m!)\). The fractions are the multinomial probabilities
with cell probabilities \((a d_0,a d_1,b)/\Lambda\).
If \(m=\Lambda+O(\sqrt\ell)\), each count differs from its stated center
by \(O(\sqrt\ell)\) in expectation with variance \(O(\ell)\).
A sufficiently wide fixed multiple of \(\sqrt\ell\) therefore captures
arbitrarily close to full weight by Chebyshev, uniformly in m in that
window. Use (2) on those triples only and nonnegativity on the rest,
then enlarge the window and exhaust the target interval by
\(0\le W\le1\). This proves (3), by Stirling using
\(e^\Lambda/(RS)=R^\nu\). The argument also applies on every fixed
open interval of normalized v strictly away from 0; it does not count
an endpoint atom.

Finite identities and coefficient checks: layer-phase97.py. No finite
statistic is used to infer the sign asymptotic.
