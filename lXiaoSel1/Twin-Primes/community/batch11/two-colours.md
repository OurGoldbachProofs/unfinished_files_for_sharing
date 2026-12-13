# A conditional probability test on pairs of composites

**Local paper note.** The comparison and numerical bounds below do not settle (DT). They need only the ordinary half level. The question has neither primality at a specified shifted input nor a normalized twin-prime count in its statement. Its consequence would nevertheless be a positive upper-limit order of magnitude for twin primes.

## 1. Question and implication

For an integer X tending to infinity take all ordered pairs \((n,n+2)\) with \(X<n\le 2X\), **both entries composite**, and both least prime factors \(>X^{1/22}\). Call a surviving entry high (+) if its least prime factor is \(>X^{1/12}\), low (−) otherwise. On this list let
\[
 G_X=\Pr(\text{right +}\mid\text{left +})-
      \Pr(\text{right +}\mid\text{left −})
\]
using actual proportions. Define the difference as zero if either row is empty. This convention is eventually irrelevant. The local research question is
\[
                         \limsup_X G_X\ \ge -1/140.                 \tag{DT}
\]
Prove or disprove this one-sided bound for the actual adjacent integers. The two proportions use **the same X**. It is not an independence conjecture or a statement about a random matching.

Write \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\) and \([U,V]=H^{-1}\sum_{X<n\le2X}U(n)V(n+2)\). Here p runs over primes. Write P for the prime indicator and \(b=[P,P]\). The implication proved below is
\[
                \text{(DT)}\quad\Longrightarrow\quad\limsup_X b>.04401.
\]
In particular (DT) would imply infinitely many twin primes. The converse is not asserted. The tolerance matters: a nonnegative upper limit of the difference would already force \(\limsup b>.97064\).

## 2. Linear comparisons

Use reciprocal subscripts: \(Y_i=1_{\{P^->X^{1/i}\}},\ C_i=Y_i-P\), for \(i=12,22\). Thus \(C_{12}\) indicates the high composites, \(C_{22}-C_{12}\) the low ones. For any of \(E=P,C_{12},C_{22},C_{22}-C_{12}\) put \(c(E)=\lim(L/X)\sum_{X<n\le 2X}E(n)\), respectively
\(1,c_{12},c_{22},c_{22}-c_{12}\), where \(c_i=i\omega(i)-1\) and \(\omega\) is Buchstab's function. Set
\[
 V_j=2((j/2)\omega(j/2)-\rho(j/2-1)),\qquad
 U_j=2((j/2)\omega(j/2)+\rho(j/2-1)),
\]
with \(\rho\) Dickman's function. We use only the true linear inequalities
\[
       c(E)V_j-o(1)\le [E,Y_j],\ [Y_j,E]\le c(E)U_j+o(1)             \tag{1}
\]
where both bounds apply to both orientations.

Here are the inputs and checks. PNT and the fixed-cutoff Buchstab formula give the stated masses. For (1) the tested sequence is \(m\pm2\) for m of type E; translating the dyad by 2 costs \(O(1/H)\). Inputs are odd and, at a squarefree odd modulus d, use the single reduced residue \(\mp2\) with density \(1/\varphi(d)\). The sum of absolute errors to \(X^{1/2-\epsilon}\) for fixed \(\epsilon>0\) saves any fixed logarithmic power on a fixed smooth dyad. For primes this is ordinary Bombieri–Vinogradov. Otherwise use the [bounded-factor argument in R31 §2](../../round31/repository/signed-second.md), including its conductor split, as follows:

* Count labelled products of \(k\ge2\) primes all \(>X^{1/i}\), dividing by \(k!\). The length is at most 22 for large X. To count low entries restrict the least prime to \((X^{1/22},X^{1/12}]\), a finite disjoint choice of interval labels. Order need not be imposed inside any box. A repeated large prime costs \(O(X^{1-1/22})\) in the terminal count alone; there is no need to multiply this loss by the level.
* Group one prime vs the remaining product. Both lengths exceed a fixed power of X on the support. The first axis permits Siegel–Walfisz and the second has bounded multiplicity. At primitive conductor \(r\asymp R\) above a sufficiently large power of L, with \(d=rt\), the Cauchy and multiplicative large-sieve estimate in that proof has size \(L^{O(1)}(X/R+\sqrt{X(M_1+M_2)}+\sqrt X R)/\varphi(t)\) for dyadic lengths \(M_1,M_2\). It is summable at this level. Replacing coprime by unrestricted means costs \(O(XL X^{-1/22})\) by charging each prime of the input with \(\sum_{p\mid d,\ d\le X}1/\varphi(d)\ll L/(p-1)\). No disjointness of the input and sieve prime ranges is needed.
* Apply the ordinary dimension-one linear sieve to \(X^{1/j}\) with \(s=j(1/2-\epsilon)\), then take \(\epsilon\downarrow0\). The Mertens factor is \(\prod_{2<p\le X^{1/j}}(1-1/(p-1))\sim \mathfrak S j e^{-\gamma}/L\). Hence the prices are \(j e^{-\gamma}f(j/2)\) and \(j e^{-\gamma}F(j/2)\), giving (1) by the [delay identities of R35 §3](../../round35/lead/caps.md). In particular the Dickman argument is \(j/2-1\), not \(j/2\). Smooth positive lower and upper dyad envelopes tending to the sharp dyad give the result, separately for each nonnegative E. Only fixed cutoffs and the half level are used.

## 3. The two-by-two table and the price of the tolerance

Write
\[
 T=[C_{22},C_{22}],\quad B'=[C_{12},C_{12}],\quad
 C=[C_{12},C_{22}],\quad D=[C_{22},C_{12}].
\]
In units H the actual table is
\[
             \begin{pmatrix} B'&C-B'\\D-B'&T-C-D+B'\end{pmatrix}.
\]
By bilinearity \([C_i,C_j]-b=[C_i,Y_j]-[Y_i,P]\); one may also use \([Y_i,C_j]-[P,Y_j]\). Use **the smaller composite input** in both off-diagonal comparisons. Thus, up to errors tending to zero, we have
\[
 A_0\le T-b\le A,\quad B_0\le B'-b\le B,\quad C_0\le C-b,D-b\le C_1,       \tag{2}
\]
with **both** bounds in the last pair. Here
\[
\begin{array}{lll}
 A_0=c_{22}^- V_{22}^- -U_{22}^+,& A=c_{22}^+U_{22}^+-V_{22}^-,\\
 B_0=c_{12}^- V_{12}^- -U_{12}^+,& B=c_{12}^+U_{12}^+-V_{12}^-,\\
 C_0=c_{12}^- V_{22}^- -U_{12}^+,& C_1=c_{12}^+U_{22}^+-V_{12}^- .
\end{array}
\]
Superscripts denote the exact outward rational approximations in price.py; they are not the rounded table below. For orientation the three intervals lie inside
\[
    (127.86877,127.87198),\quad(31.91384,31.92431),\quad(64.13136,64.13440).
\]
In particular \(C,T-C>0\) eventually. One has
\[
              G_X=\frac{B'T-CD}{C(T-C)}.
\]
Take an unbounded sequence on which \(G_X\ge-g-o(1)\), \(g\ge0\) fixed. Pass to a subsequence with \(b\to t\), possible since \(b\le [P,Y_{12}]\ll1\). By (2),
\[
  0\le(B+t)(A+t)-(C_0+t)^2+g(C_1+t)(A-C_0).
\]
The quadratic terms cancel. Consequently
\[
 t\ \ge\ \frac{C_0^2-AB-g(A-C_0)C_1}{A+B-2C_0+g(A-C_0)}.                 \tag{3}
\]
The denominator is positive. The two claims of §1 use \(g=1/140\) and \(0\). Conversely on any sequence with \(b\to0\), the difference has upper limit at most \(-(C_0^2-AB)/(C_1(A-C_0))<-.00748\). No subtraction of upper limits was used.

The script encloses \(x\omega(x)\) and \(\rho(x)\) on the mesh \(1/N,\ N=10^5\), in units \(10^{-14}\). From \((x\omega(x))'=\omega(x-1)\) for \(x>2\), the delayed **numerator** is nondecreasing, so one uses its left (right) bound with the right (left) denominator for a lower (upper) step. From \(x\rho'(x)=-\rho(x-1)\) for \(x>1\) the positive subtracted integrand is decreasing. All operations round out; arrays use only nonnegative values much smaller than \(2^{63}\), and assertion arithmetic after the arrays is rational.

## 4. Stress tests and a companion observable (not a second ticket)

A product benchmark assigns masses \(1,c_{12},c_{22}-c_{12}\) to prime, high, low, and uses their outer product. It gives \(b=1,\ G=0\). For \(0\le t\le1\) change this three-by-three model by \(t-1\) at prime/prime and high/high, and by \(1-t\) at prime/high and high/prime. Every entry remains nonnegative. All inputs in (1) keep their exact product values, since both rough sets contain prime and high. But at \(t=0\)
\[
                G=-\frac{c_{22}-c_{12}}{(c_{22}c_{12}-1)c_{22}}<-.00770 .
\]
Thus (1) alone is compatible with either answer to (DT). This is not a construction of artificial integers or a claim about all local information.

Alternatively use \(Z=2C_{12}-C_{22}, W=2Y_{12}-Y_{22}=Z+P\). Then
\([Z,Z]-b=[Z,W]-[P,W]\).
Put \(l=2V_{12}^- -U_{22}^+,\ u=2U_{12}^+ -V_{22}^-\), both positive. Applying (1) separately to high, low and prime bounds the last difference between
\[
 c_{12}^- l-(c_{22}^+-c_{12}^-)u-u,\qquad
 c_{12}^+ u-(c_{22}^--c_{12}^+)l-l
\]
up to vanishing errors. These lie between \(-1.00441\) and \(-.96538\). Therefore if \(b\to0\), all limit points of the raw agreement fraction \((1+[Z,Z]/T)/2\) lie in \((.4960725,.4962252)\). A limsup at least .497 would imply \(\limsup b>.19697\); the independent benchmark is in \((.5000585,.5000588)\). This variant is more sensitive to the imbalance of the two colours, hence we prefer (DT). Neither observable is being estimated here from fictional independent draws; the displayed exclusions are for the actual arithmetic data.
