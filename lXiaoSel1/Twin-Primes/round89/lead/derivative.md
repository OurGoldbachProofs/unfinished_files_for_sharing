# R89a · Localization by a sixth moment of multiplicative derivatives

**Paper candidate.** In this note every norm on a vector is a counting norm and \(S_j\) on a matrix means its Schatten j-norm. The proof combines a new derivative exposure and localization argument with [R87c §1](../../round87/lead/six-cycle.md) and [R87d](../../round87/lead/affine.md); the imported inputs and scope are stated below. This is not a claim of novelty, a bound for the full binary-prime correlation or a formal verification.

## 1. Statements

Let p be an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m\), and let \(\chi\) generate the multiplicative characters of \(\mathbf F_p^\times\). Put
\[
 g(x)=p^{-1/2}\sum_{v\ne0}e_p(v)\chi^x(v),\qquad
 D_{ji}=\sqrt p\,g(i-j)/m.
\]
Thus D is unitary. Replacing \(e_p(v)\) by \(e_p(cv)\) for any \(c\ne0\) conjugates by diagonal unitary matrices. For \(S\subset\Gamma\) and a function w supported on S with \(|w|\le1\) put \(K(w)_{ji}=D_{ji}w(i+j)\). Phases are arbitrary **per product matching**, not per edge.

**Proposition A.** For all sufficiently small absolute \(\kappa>0\) and sufficiently large p depending on \(\kappa\), every \(S\) of size at most \(p^{1/2+\kappa}\) admits two sets \(U,V\subset\Gamma\), depending on S but **not on w or either vector**, such that
\[
\begin{split}
 |U|+|V|&\le p^{1/2+O(\kappa)},\\
 \|1_V D 1_U\|_{\rm op}&\le p^{-2\kappa},\\
 \sup_w\big(\|K(w)1_{\Gamma\setminus U}\|_{\rm op}
      +\|1_{\Gamma\setminus V}K(w)\|_{\rm op}\big)&\le 2p^{-\kappa}.
\end{split}                                                         \tag{1}
\]
Here \(1_U\) as a matrix denotes a diagonal projection. Each set is a union of at most \(p^{O(\kappa)}\) disjoint pieces of difference-set size at most \(p^{1/2+O(\kappa)}\) and cardinality at least \(p^{1/2-O(\kappa)}\). The same sets work in every nonzero frequency c. Equivalently, outside one independently negligible *whole* rectangle, one can even sum absolute values of individual product-matching scalars on S. In particular
\[
 \sum_{s\in S}\left|
 \sum_{\substack{i+j=s\\ (j,i)\notin V\times U}}
 D_{ji}a_i\overline{b_j}\right|\le 2p^{-\kappa}\|a\|_2\|b\|_2.
                                                                    \tag{2}
\]
The size of the omitted rectangle is at most \(p^{1+O(\kappa)}\), versus \(m|S|\) prescribed edges when \(|S|\) is near \(\sqrt p\). Counting intersections this way is not a substitute for (1).

**Proposition B.** For every fixed \(0<\delta<1/2\) and sufficiently small \(\kappa=\kappa(\delta)>0\), the rectangle exclusion in (2) can be dropped if the two vectors have norm at most 1 and
\[
              \min\big(\sum|a_i|^4,\sum|b_j|^4\big)\le p^{-1/2-\delta}.
                                                                    \tag{3}
\]
The conclusion is the absolute bound \(p^{-\kappa}\), without the vector factors. The same statement holds for Hilbert-space valued vectors replacing \(a_i\bar b_j\) by an inner product and absolute components by norms. This sufficiency is conditional on (3), which is **not** assumed of all prime rows.

Neither statement follows by stripping a collar off [R88b](../../round88/lead/multislant.md). The new elements here are the positive lift of a signed test, an averaged sixth moment where the constant character has to be removed, and an exhaustion by disjoint axis projections *uniform in all matching phases*. We gain both localization and an unconditional estimate off the rectangle, but have not estimated its intersection with the prescribed set, nor extended the proof to arbitrary simultaneous orientations of the matching equations.

## 2. The derivative sixth moment

Write \(\widehat W(z)=m^{-1}\sum_s W(s)\chi^{-s}(z)\) on \(z\in\mathbf F_p^\times\). Denote the sum of its absolute values by J and the maximum by \(\alpha\). For \(h\ne0\) in \(\Gamma\) set
\[
     M_h(W)_{ji}=p^{-1/2}W(i+j)\,g(i-j)\overline{g(i-j+h)}.
\]
**Lemma.** Uniformly for complex W,
\[
           \sum_{h\ne0}\|M_h(W)\|_{S_6}^6
           \ll p^2\alpha^3J^3+p\alpha^2J^4+\alpha J^5.                \tag{4}
\]

**Derivation.** Extend every character by zero at zero. For \(h\ne0\), dividing the two Gauss variables gives
\[
  g(x)\overline{g(x+h)}
       =p^{-1/2}g(-h)\sum_{v\ne0}\chi^x(v)\chi^h(v-1).
\]
In the orthonormal character basis on \(\mathbf F_p^\times\) the matrix \(M_h(W)\) is therefore \(m g(-h)/p\) times
\[
             R_h=\sum_z\widehat W(z)\rho_h(z),\qquad
       \rho_h(z)F(v)=\chi^h(zv-1)\,F(z^2v).
\]
Indeed the substitution \(v\mapsto zv\) in the matrix coefficient gives exactly \(\chi^{i+j}(z)\). The factor in front has modulus at most 1. The operator \(\rho_h(z)\) may kill one coordinate; it must not be treated as a unitary there.

Fix a primitive root and partition the z's into eight half-open arcs of width \(1/8\) in discrete logarithm divided by m. By the triangle inequality and the sixth power inequality with eight terms, it suffices to prove (4) using the restricted coefficients in one arc, with \(\alpha,J\) still the original bounds. In the trace of \((R_h^*R_h)^3\), take six z's in that arc, with the odd positions adjointed. Put
\[
 Z_0=1,\quad Z_j=\prod_{\ell\le j}z_\ell^{(-1)^\ell},\qquad
 y_j=Z_{j-1}Z_j.
\]
Closure requires \(Z_6^2=1\); in this arc \(Z_6=1\), since the alternating sum of the six normalized logarithms has absolute value below \(3/8\). Starting the trace at v, the successive arguments of the character are \(y_jv-1\): at an adjoint step the old input is divided by \(z_j^2\). The unit v is inadmissible if any argument vanishes. For the others the product phase is \(\chi^h(A(v)/B(v))\), where
\[
 A(v)=\prod_{j\ {\rm even}}(y_jv-1),\qquad
 B(v)=\prod_{j\ {\rm odd}}(y_jv-1).
\]
Because \(Z_6=1\), the products of the odd and even y's agree. Thus both constant and cubic coefficients of \(A-B\) vanish. Summing first over nonzero h and admissible v gives exactly
\[
  m\,\#\{v\text{ admissible}: A(v)=B(v)\}
       -\#\{v\text{ admissible}\}.                                    \tag{5}
\]
The subtraction is essential. We now bound absolute values **after** this operation; the z-coefficients need not be positive.

* If the two y-multisets agree, use \(O(p^2)\) for (5). For each pairing, scan positions in order. At the first appearance of each pair sum its z-coefficient freely (cost J); at the second the previously determined y-entry prescribes its z uniquely, since the \(Z_{j-1}\) are then known (cost \(\alpha\)). This gives \(O(p^2 J^3\alpha^3)\), including all repetitions.
* For unequal multisets there is at most one admissible root and (5) is \(O(p)\). Count specially the choices having either one common y across the two multisets or one of the linear and quadratic coefficients zero. Their total absolute coefficient is \(O(J^4\alpha^2)\). Indeed a common entry \(y_i=y_j\), \(i<j<6\), determines \(z_j\) given the previous z's, and closure fixes \(z_6\). For a pair meeting position 6, cyclically rotate by an even number of steps to avoid it; such rotations divide all y's by a common factor and preserve closure, the arc and absolute coefficient. For the linear coefficient the equation is equality of sums of y's. With \(z_1,\ldots,z_4\) fixed, \(y_5=Z_4 Z_5,\ y_6=Z_5\). If \(Z_4\ne1\) the equation fixes \(Z_5\); otherwise \(z_4\) was already forced and \(z_5\) may be free. Closure fixes \(z_6\) in either case. The quadratic coefficient is treated by the sums of reciprocals, since the leading products coincide.
* In every remaining case \(A-B=bv+dv^2,\ bd\ne0\), and its nonzero root is admissible (no common y). The absolute value of (5) is now at most 6. Closure alone bounds total coefficient by \(\alpha J^5\).

This proves (4), without a character-sum estimate and without a positivity assumption on the Fourier coefficients. The arc split is before forming the trace, not after taking individual absolute values. ∎

## 3. Positive exposure, and a finite list of derivative tests

We use two imported facts. First, [R87c (1)](../../round87/lead/six-cycle.md), using the numerical Katz bound in [Xi, v1, pp.4–6](https://arxiv.org/pdf/1809.04286v1#page=4), gives
\[
       \|K(w)\|_{\rm op}^6\ll r^3/p^2+E_3(S)/p^{5/2},\qquad
           E_3(S)\le r^2 E_2(S),\quad r=|S|.
\]
Here \(E_j\) counts equal sums of two ordered j-tuples in S. Second, we use the symmetric probability version of [weighted BSG, Tao, Lemma 1](https://terrytao.wordpress.com/2012/01/13/254b-notes-4-the-bourgain-gamburd-expansion-machine/), as in [R87d §1](../../round87/lead/affine.md): if \(\nu=\tilde\nu\) is a probability on \(\Gamma\) with \(\|\nu*\nu\|_2\ge K^{-1}\|\nu\|_2,\ K\ge2\), there is a translate of a symmetric approximate group H with
\[
 |H|\ll K^{O(1)}\|\nu\|_2^{-2},\qquad
 |H+H|\ll K^{O(1)}|H|,\qquad \nu(x+H)\gg K^{-O(1)}.
\]
In the rest of this proof all constants multiplying \(\kappa\) in exponents are absolute (a bounded number of uses of polynomial BSG). Take \(\kappa\) sufficiently small after fixing these constants. Polynomially many pieces always means \(p^{O(\kappa)}\), not \(O_\kappa(1)\).

**List fixed by S only.** While the remainder \(S'\) has \(E_3(S')\ge p^{5/2-20\kappa}\), apply BSG to \((1_{S'}+1_{-S'})/(2|S'|)\). Indeed \(r'=|S'|\ge p^{1/2-4\kappa}\) by \(E_3\le(r')^5\), \(E_2(S')\ge p^{3/2-22\kappa}\), and the squared convolution norm is at least \(E_2/(16(r')^4)\). As the squared norm is at most \(1/r'\), the loss K is at most \(p^{O(\kappa)}\). Take a translate, negating it if necessary, and remove the part T of \(S'\) lying in it. Thus
\[
 |T|\ge p^{1/2-O(\kappa)},\qquad |T+T|\le p^{1/2+O(\kappa)}.
\]
There are at most \(p^{O(\kappa)}\) such steps. The remainder permits arbitrary matching phases at cost \(O(p^{-3\kappa})\) by R87c. For each T fix
\[
 W(s)=|T|^{-1}\sum_{t\in T}1_{T+T}(s+t).
\]
This lies in \([0,1]\), equals 1 on T, and satisfies \(J\le\sqrt{|T+T|/|T|}\) by Cauchy–Parseval, \(\alpha\le |T+T|/m\). Hence for the whole fixed list \(\mathcal W\)
\[
             \sum_{W\in\mathcal W}\sum_{h\ne0}
                       \|M_h(W)\|_{S_6}^6\le p^{1/2+O(\kappa)}.       \tag{6}
\]

**Action on vectors.** For Hilbert-valued a,b with norms at most 1 (inner product linear in the first variable), put
\[
 x_s=\sum_{i+j=s}g(i-j)\langle a_i,b_j\rangle,\quad
 A_d^2=\sum_i\|a_i\|^2\|a_{i+d}\|^2,\quad
 B_d^2=\sum_j\|b_j\|^2\|b_{j-d}\|^2 .
\]
Write \(\Lambda_S(a,b)=(\sqrt p/m)\sum_{s\in S}|x_s|\). If this is at least \(p^{-\kappa}/4\), some T in the list satisfies
\[
              \sum_s W(s)|x_s|^2\ge p^{1/2-O(\kappa)}.                \tag{7}
\]
Indeed the R87c remainder bound works for vectors by tensoring with the identity and selecting the matching phases. Use pigeonhole over the list and Cauchy on T with \(|T|\le p^{1/2+\kappa}\). This is the point where positivity is legitimate: we dominate a **square**, not a signed subtotal.

If a is supported on I and b on J' (any sets), expansion in the difference d of the two input indices gives
\[
 \sum_s W(s)|x_s|^2
 \ \le\ 2+\sqrt p\sum_{2d\ne0}
          A_d B_d\,\|1_{J'}M_{2d}(W)1_I\|_{\rm op}.                  \tag{8}
\]
Indeed the tensor vectors are \(a_i\otimes\bar a_{i+d}\) and \(b_j\otimes\bar b_{j-d}\); the Gauss exponents are \(i-j\) and \(i-j+2d\). Each of at most two exceptions \(2d=0\) costs 1 by the two Cauchy inequalities in i,j and \(0\le W\le1\). For the others Hölder with exponents \(3,2,6\), and \(\sum B_d^2\le1\), give, from (7),(8),
\[
 p^{-O(\kappa)}\le
       \left(\sum_d A_d^3\right)^{1/3}
       \left(2\sum_{h\ne0}\|1_{J'}M_h(W)1_I\|_{S_6}^6\right)^{1/6}.     \tag{9}
\]
One may use B in place of A. The factor 2 is the multiplicity in \(2d=h\); we do not treat doubling as bijective. Since \(\sum A_d^3\le \max A_d\le(\sum\|a_i\|^4)^{1/2}\), (6),(9) already prove Proposition B. They even suffice under \(\sum A_d^3\le p^{-1/4-\delta}\) on either leg. These same inequalities with constants depending on a fixed C still hold if the original lower threshold is \(p^{-C\kappa}\) **on the union of the removed T's only**: in that case use (7) directly without visiting the remainder. This distinction keeps the list fixed throughout the next step.

## 4. Disjoint localization of every exceptional direction

We construct U on the input side first. Suppose some unit vectors with a supported outside the current U have \(\Lambda_S(a,b)>p^{-\kappa}\). Discard coordinates with \(\|a_i\|^2>p^{-1/2+8\kappa}\). Their number is at most \(p^{1/2-8\kappa}\), so the absolute cost is at most \(O(p^{-7\kappa/2})\) by the Hilbert–Schmidt bound for the S edges on these columns. Equivalently, for every choice of matching phases the squared matrix cost is at most \((p/m^2)p^{1/2-8\kappa}|S|\). The new a need not be renormalized. Restrict attention to \(S_0=\bigcup T\), since the remainder costs \(O(p^{-3\kappa})\).

**Extraction from this particular direction.** As long as \(\Lambda_{S_0}(a,b)>p^{-\kappa}/4\) for the current restriction of a, (6),(9) yield
\[
 \sum A_d^3\ge p^{-1/4-O(\kappa)},\qquad
 \|\mu*\tilde\mu\|_2^2=\sum A_d^4\ge p^{-1/2-O(\kappa)},\qquad
       \mu(i)=\|a_i\|^2 ,
\]
using \(\sum A_d^2\le1\). The latter inequality, Young and \(\max\mu\le p^{-1/2+8\kappa}\) imply \(\|\mu\|_1\ge p^{-O(\kappa)}\). For the symmetric probability \(\nu=(\mu+\tilde\mu)/(2\|\mu\|_1)\) the squared convolution norm is \(\ge p^{-1/2-O(\kappa)}\), and \(\|\nu\|_2^2\le p^{-1/2+O(\kappa)}\). BSG gives, up to negation and translation, a subset I of the current support with
\[
       \mu(I)\ge p^{-O(\kappa)},\quad |I|\ge p^{1/2-O(\kappa)},\quad
                  |I-I|\le p^{1/2+O(\kappa)}.
\]
Here \(\|\nu\|_2^2\ge\|\nu*\nu\|_2^2\) supplies the required upper bound on H. Remove I from this vector and continue. Each step spends \(\mu\)-mass bounded below as stated, so there are at most \(p^{O(\kappa)}\) steps. Initially the \(S_0\)-value is at least \(p^{-\kappa}/2\) for large p. By subadditivity, **at least one** extracted I satisfies \(\Lambda_{S_0}(1_Ia,b)\ge p^{-O(\kappa)}\), with a now referring to the truncated starting vector. No lower bound on the pairing of an arbitrary BSG piece is used.

For this one I, apply (9) on \(S_0\) as at the end of §3. Now use the retained amplitude bound to obtain \(\sum A_d^3\le p^{-1/4+4\kappa}\). It follows that I has to spend a fixed-list budget
\[
             \sum_{W\in\mathcal W}\sum_{h\ne0}
                        \|M_h(W)1_I\|_{S_6}^6\ge p^{1/2-O(\kappa)}.  \tag{10}
\]
Crucially, the list did **not** depend on a,b, phases or I.

**Exhaust all directions.** Enlarge U by this one I and, if there is another bad pair outside U, repeat from scratch with its own vectors. For any disjoint \(I_\ell\),
\[
              \sum_\ell\|M1_{I_\ell}\|_{S_6}^6\le \|M\|_{S_6}^6 .
\]
Indeed, the left side is at most the cube of the \(S_3\)-norm of the pinching of \(M^*M\) by these blocks and their complement. Pinching is averaging unitary sign conjugations. Thus (6),(10) restrict the total number of steps to \(p^{O(\kappa)}\) no matter how the bad vectors were chosen. This proves the input estimate in (1). The same proof, restarted independently on the output side with \(MM^*\), produces V.

**The whole rectangle.** For each extracted I the taper
\[
            u_I(x)=|I|^{-1}\sum_{y\in I}1_{I-I}(x-y)
\]
equals one on I, with Wiener norm \(\le p^{O(\kappa)}\) and Fourier maximum \(\le p^{-1/2+O(\kappa)}\). The two-axis proposition [R87d §2](../../round87/lead/affine.md) therefore gives an operator cost \(O(p^{-\sigma})\), for a fixed positive \(\sigma\), for every pair of tapers by taking \(\kappa\) sufficiently small (use Fourier threshold \(p^{-1/4}\)). Restrict to the actual axes and sum over \(p^{O(\kappa)}\) pairs. This gives the second line of (1). Finally decompose the complement of the rectangle as columns outside U and then rows outside V with columns in U. The two remaining estimates of (1) give (2) by choosing each phase to align its own matching. All the chosen sets work for every c by diagonal conjugation. ∎
