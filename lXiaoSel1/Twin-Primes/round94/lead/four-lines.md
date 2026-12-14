# R94c-II · Four additive lines: an exact test with two levels of exceptional carries

**Paper proposition, pending review.** Work over any finite field \( \mathbb F_q\) of characteristic p. Use \(\psi=e_p\circ\operatorname{Tr}_{q/p}\), \(k=\overline{\mathbb F}_p\), and \(\wp U=U^p-U\). Let \(a\in\mathbb F_q\setminus\{0,1\}\),
\[
     (\ell_1,\ell_2,\ell_3,\ell_4)=(x,y,z,w)=(x,y,x+y,x+ay).
\]
For \(F=P/Q\) over \(\mathbb F_q\) of numerator and denominator total degrees at most \(H\ge1\), \(Q\ne0\), the question is whether on the two extra lines **some bounded-complexity trace multipliers** can defeat square-root normalization. A standard rational ridge test alone is insufficient, even with the order-\(p^2\) linear carries of [R94a](carry.md).

## 1. Explicit list and operator statement

Form the following polynomials; every formal division by p or 4 in a carry polynomial takes place **over the integers first**, before reducing and substituting the arguments. Put
\[
 D_p(R)=\frac{\sum_i R_i^p-(\sum_i R_i)^p}{p},\qquad C_p(s,t)=D_p(s,t,0,0).
\]
Take this homogeneous list \(\mathcal D_a\) (only degrees \(\le H\) are needed):

1. \(C_p(x,y), C_p(x,ay)\) of degree p; **keep just the first** when \(p=2\).
2. For \(m=1+p^r,\ r\ge0,\ p\nmid m,\ a^{p^r}=a\), include the degree-pm polynomial
\[
 D_{p,m}=D_p\left((b_i\ell_i^m)_i\right),\qquad
 b=(a-1,a(1-a),-a,1).
\]
3. At \(p=2\) only, include one quartic. Set \(b=\sqrt a,\ c=(b+1,a+b,b,1)\), \(R_i=c_i\ell_i\). Then \(D_2(R)\) is a linear combination of \(x^2,y^2\). Take \(S=(d_xx^2,d_yy^2,0,0)\) such that \(\sum S_i=-D_2(R)\), and put
\[
 D_*=
 \frac{\sum R_i^4-(\sum R_i)^4+
        2\left(\sum S_i^2-(\sum S_i+D_2(R))^2\right)}4\pmod 2 .
\]

Use the test
\[
 \boxed{ F\ \in\
        \sum_{i=1}^4 k(\ell_i)+\mathrm{span}_k\mathcal D_a+\wp k(x,y)
                     \quad ? }                                        \tag{1}
\]
The overall sum is additive, not k-linear. Incorporate the desired nonzero additive frequency into F before testing.

**No:** for arbitrary ordinary constructible sheaves \(L_j,L_j^\dagger\) on the affine line mixed of weights \(\le0\) with conjugate traces, \(j=3,4\), one has the counting-norm bound
\[
 \left\|\left(q^{-1/2}1_{Q\ne0}\psi(F(x,y))
          t_{L_3}(z)t_{L_4}(w)\right)_{x,y\in\mathbb F_q}\right\|
      \ll (1+H)^4\prod_{j=3,4}\sqrt{c(L_j)c(L_j^\dagger)}.                \tag{2}
\]
As in R94a, either one of the two multiplier pairs may instead consist of complexes of class \(\mathscr C\) from [R92b §2](../../round92/lead/iteration.md), **omitting** \(q^{-1/2}\) in that version. Use the coefficient, weight and quantitative sheaf conventions there and in R94a. The implied constant is absolute.

**Yes:** there are ordinary trace multipliers of complexity \(O_H(1)\), rank one on their lisse opens, with orders dividing \(p^2\) for odd p and 8 for \(p=2\), giving norm at least \((q-H)/\sqrt q\) with the displayed normalization. The list is irredundant modulo rational ridges and \(\wp\); in characteristic two \(D_*\) cannot even come from four geometric characters of order dividing four. This is not a claim about arbitrary functions on a finite grid, nor an estimate for integer primes.

## 2. Translating a character relation

By [R94c-I](heisenberg.md) the obstruction to generic top vanishing in either input is exactly
\[
                       [F]=\sum_i\alpha_i(\ell_i)                       \tag{3}
\]
with \(\alpha_i\) finite p-primary characters over k. For the other input interchange the roles of 1 and 2 in the coinvariant statement; its proof uses the same four restrictions. We now compute all classes of the left side of (3). Write \(\lambda_i=p\alpha_i\), so \(\sum_i\lambda_i(\ell_i)=0\).

Translate the plane by a constant vector along the kernel of one of the four forms, and subtract the relation. The other three directions give a zero relation of finite characters; after rescaling coordinates the start of [R94a §3](carry.md) says each character is linear Artin–Schreier. Vary the translation. For each i this gives in one variable
\[
             \lambda_i(t+h)-\lambda_i(t)=[c_h t]\quad(h\in k).           \tag{4}
\]
As a result the finite ramification set on the affine line is translation invariant and hence empty. The character \(p\lambda_i\) is translation invariant, hence linear Artin–Schreier. Here are details of the last implication to avoid an inference from pointwise specialization alone. A translation-invariant finite p-primary character \(\xi\) on the affine line has a highest nonzero p-multiple of order p if it is nonzero. That multiple equals \([A]\) for a reduced polynomial with all positive degrees prime to p. The invariance for every h forces A linear: \(t^{j-1}h\) for degree \(j>1\) cannot disappear after reduction in t (see below). If \(\xi\) has order greater than p there is a translation-invariant character of order \(p^2\) lifting a nonzero \([ct]\) under multiplication by p. It is \(B_c(t)+[A(t)]\), where \(B_c\) is the length-two Witt lift from R94a §3 and A is a reduced polynomial by the Artin–Schreier sequence on the affine line. Its difference is
\[
             [-c^p C_p(t,h)+A(t+h)-A(t)] .                              \tag{5}
\]
The term \(t^{p-1}h\) contributed by the carry cannot disappear. This excludes order \(>p\).

To justify both noncancellations, discard constant-in-t terms and consider monomials \(t^u h^v,\ u,v>0\) in (5). All have at least one exponent prime to p, as the degrees from A are prime to p and those from the carry have \(0<u,v<p\). A term with \(u=p^d u'\), \(p\nmid u'\), reduces in t to a multiple of \(t^{u'} h^{v/p^d}\). Two different original terms cannot give the same pair of reduced exponents, since the original pairs are primitive under simultaneous division by p. A finite sum of distinct powers of h of this form cannot vanish for every \(h\in k\) (clear all p-denominators in the exponents by replacing h by a p-power). Reduced nonzero positive-degree terms are nontrivial Artin–Schreier classes.

Apply this reasoning now to \(\lambda_i\) itself. By the preceding paragraph it is \(B_{c_i}(t)+[A_i(t)]\), with the carry absent if \(p\lambda_i=0\). Its differences (5) are allowed to be **linear** by (4), not necessarily zero. For \(p>2\), \(p-1>1\), so the carry coefficient must vanish. For \(p=2\) it may survive. For all p, any degree \(j>1\) in \(A_i\) contributes \(t^{j-1}h\) with nonzero coefficient. Necessarily \(j-1\) is a power of p. Thus
\[
 \lambda_i=B_{c_i}(t)+[A_i(t)],\qquad
 A_i\in\mathrm{span}_k\{t,\ t^{1+p^r}:r\ge0,\ p\nmid(1+p^r)\},\qquad
 c_i=0\ \ (p>2).                                                        \tag{6}
\]
These are finite polynomial sums. No assumption on p relative to the degrees has entered.

## 3. The unique possible order-four relation in characteristic two

For odd p skip to §4. Assume \(p=2\). Multiplying \(\sum\lambda_i(\ell_i)=0\) by 2 gives \(\sum c_i\ell_i=0\) as a polynomial, so \(c_1=c_3+c_4,\ c_2=c_3+ac_4\). Adding in length-two Witt coordinates now gives
\[
                     [\sum_i A_i(\ell_i)+D_2((c_i\ell_i)_i)]=0.
\]
The \(xy\) coefficient in the carry is \(c_3^2+a c_4^2\) (use the two linear relations). It must vanish: the terms of degree above two from (6) have odd degrees and must sum to zero degree by degree, and squares in degree two reduce to pure linear terms. Thus \((c_i)_i=d\,c\) for the vector c of §1 and \(d=c_4\). In particular \(D_2(R)\) there has just the asserted pure terms.

We give the length-three Witt calculation explicitly. Write \(\mathcal B_j(V)\) for the finite character attached to an additive Witt vector V of length j, using \(\mathrm{Fr}-1\) and compatible primitive characters of its kernel. Thus \(\mathcal B_1(t)=[t]\) and \(\mathcal B_2(ct,0)=B_c(t)\). For length three at 2 the sum of inputs \((R_i,S_i,T_i)\) is
\[
       (\sum R_i,\ \sum S_i+D_2(R),\ \sum T_i+D_*(R,S)),
\]
where the last expression uses the formal quartic formula of §1 before substitution. It has integral coefficients: with \(C=D_2(R)\), expand \((\sum R_i)^2=\sum R_i^2-2C\); modulo four the numerator is
\(-2\sum_{i<j}R_i^2R_j^2-2C^2=0\).
The formulas add the three ghost polynomials \(r,\ r^2+2s,\ r^4+2s^2+4t\) over the rationals, hence give associative, commutative addition after reduction; inverses follow recursively. Coordinatewise squaring is an endomorphism. Doubling gives \((0,r^2,s^2)\) modulo 2, by the two-input formula. Thus \(\mathrm{Fr}-1\) is a finite étale cover (successive ordinary Artin–Schreier equations) with cyclic kernel of order eight generated by \((1,0,0)\). The character with \(1\mapsto e(1/8)\) in complex exponential notation restricts to the corresponding length-two and length-one characters on the shifted subgroups. In particular
\[
       2\mathcal B_3(r,s,t)=\mathcal B_2(r,s),\qquad
          \mathcal B_3(0,0,t)=[t].
\]
Indeed projection on the first two coordinates induces reduction modulo four on the cyclic kernel. Sign conventions may be chosen compatibly throughout.

In the notation of §1, \(\sum_i(dR_i,d^2 S_i)=0\) **as a Witt vector**. Subtract the four characters \(\mathcal B_3(dR_i,d^2 S_i,0)\) respectively from the \(\alpha_i(\ell_i)\) in (3). These are one-variable characters since \(S_i=0\) for \(i=3,4\). Their sum is \([d^4D_*]\). The new \(\lambda_i\) are order-dividing-two characters in (6) with zero \(c_i\), because subtracting the lifts of the same first coordinates leaves only the second coordinates, whose extra pure squares reduce to linear terms. The exceptional degree four is now accounted for.

## 4. Linear dependencies and their lifted prices

In every characteristic we are reduced to \(\lambda_i=[A_i]\) with the indicated degrees. The polynomial \(\sum A_i(\ell_i)\) must vanish exactly, since nonzero terms would have top degree prime to p and no constant is present. Linear dependencies are generated by \((-1,-1,1,0)\) and \((-1,-a,0,1)\). For degree \(m=1+p^r\), with \(p\nmid m\), expansion of \((x+ay)^m\) gives a relation only for \(a^{p^r}=a\); then the kernel has basis b of §1. Indeed for \(r>0\) the two mixed coefficients from z and w have ratios \(a,a^{p^r}\), and for \(r=0\) the single mixed coefficient has factor \(2\ne0\).

For each component of each dependency separately, lift \([R_i]\) to \(\mathcal B_2(R_i,0)\). Its p-fold multiple is \([R_i]\), and for \(\sum R_i=0\) the four lifts sum to \([D_p(R)]\). Scaling the dependency by d scales the carry by \(d^p\). These are the second family in §1. For the two linear dependencies the carry at odd p is respectively \(-C_p(x,y)\) and \(-C_p(x,ay)\); at 2 it equals the corresponding carry modulo pure squares. At 2 those carries are proportional. The \(\alpha_i\) left after subtraction are order-dividing-p characters of the individual fields and hence Artin–Schreier classes of rational functions in their respective coordinates. This proves (1) from (3). Conversely the same lifts realize every listed coefficient over k and all other summands are immediate. The computation is independent of the ranks in (2).

## 5. Uniqueness and finite-field descent

Use [R94a §4](carry.md) to normalize the four one-variable summands by partial fractions. The finite poles belong to four disjoint families of prime divisors, and each reduced order is prime to p. Such poles cannot occur in a zero relation modulo \(\wp\); in a representation of F each belongs to Q with at least that order. For the polynomial parts (degrees prime to p) at each degree j keep only a fixed maximal independent subset of \(\{\ell_i^j\}_i\), chosen in the indicated order. These choices are defined over \(\mathbb F_q\).

All carries have degrees divisible by p. At each such degree every nonzero combination in the list has some monomial not a p-th power. To see this:

* In degree p use \(x^{p-1}y\) and \(x^{p-2}y^2\) for odd p; their two rows are independent since \(a\ne0,1\). At 2 use \(xy\).
* At degree pm differentiate the formal integer carry before specialization, or apply its integral derivative to the substituted entries. Because the sum of entries is zero modulo p, the result is
\[
    \partial_x D_{p,m}
     =m\big((a-1)^p x^{pm-1}-a^p(x+y)^{pm-1}
                                  +(x+ay)^{pm-1}\big)
\]
with the usual interpretation of signs in characteristic two. The linear-in-y coefficient is nonzero if \(a^p\ne a\). Otherwise \(p>2\) and \(\binom{pm-1}2=1\bmod p\), so the quadratic-in-y coefficient is nonzero since \(a^2\ne a\).
* For the quartic at 2 the formal derivative after substitution is \(\partial_y D_*=\sum_i R_i^3\partial_yR_i+\sum_i S_i\partial_y S_i\), since the aggregate first two coordinates vanish. The coefficient of \(x^3\) is \(b^4+a=a^2+a\ne0\). Here the second family has \(m\ge5\) since \(a\notin\mathbb F_2\), so there is no other carry at degree four.

Thus the highest remaining homogeneous part of a nonzero normalized expression cannot equal the leading part of \(\wp U\) for a polynomial U. For a relation without affine poles U must be polynomial. This proves uniqueness. For a representation of F the same test at generic infinity \(x=T,y=tT\) gives the upper degree bound H: at degree divisible by p a non-p-th-power homogeneous polynomial gives a non-p-th-power coefficient in \(k(t)\); at other degrees the pole order already suffices. This proves the asserted truncation of the carry list and bounds the polynomial parts by H. In particular the quartic cannot come from characters of order dividing four, since they have no nonzero \(c_i\) at §3.

Uniqueness gives q-Frobenius descent of the normalized expression. The remaining \(\wp\)-difference descends up to a constant in \(\mathbb F_q\), exactly as in R94a §4. All coefficient roots used in realizing the carries lie in the same finite field by perfection. At \(Q\ne0\) every one-variable summand is regular, and the adjusted U is regular by integral closedness. The inverse trace multipliers on the last two coordinates and unitary phase changes on the first two therefore produce the matrix \(q^{-1/2}1_{Q\ne0}\) up to a constant of modulus one. This uses the actual character identities over the finite field: the trace of a Witt character is read off by summing the Frobenius orbit of its right side in Witt addition, by telescoping \(\mathrm{Fr}-1\). There are at most Hq omitted entries, proving the lower bound by constant vectors. If any carry survives then \(p\le H\), so the covers have bounded degrees and complexity in terms of H; otherwise use only ordinary Artin–Schreier functions of bounded degree. The complexity argument is the one in R94a §4. The criterion is finite: pole divisors, orders and polynomial degrees are bounded as above, and for U one can use denominator Q and a numerator of degree \(\le2H\), allowing a constant remainder.

## 6. Small-norm conclusion

For a no in (1) the first assertion of [R94c-I](heisenberg.md) fails, for F or \(-F\). Hence with arbitrary ordinary factors on the input and on the two extra lines the geometric generic top compact cohomology in the input is zero (top cohomology equals coinvariants up to twist). This applies also to the transposed adjoint. Constructibility gives only finitely many exceptional output parameters, with no uniform count needed. Apply the iteration in R92b §§1–2 as in R94a §5: for ordinary legs use the normalized shift \([1] (1/2)\) each way; with one complex leg use no shift and no twist. In the latter case the single additional ordinary factor causes no change, since its weight is at most zero and cohomological degree zero; the only possibly generic degree-zero term has indices \((2,-1,-1)\) from the pushforward, input state and complex leg. This is exactly the top term just excluded. The two linear pullbacks are uniformly bounded families of morphisms, so [quantitative sheaf theory](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf), Theorem 6.8, Proposition 6.19 and Corollary 7.7 give the per-step cost \(O((1+H)^4)c(L_3)c(L_4)\) and its adjoint counterpart. Alternating and taking even roots at fixed q proves (2).

**Boundary.** At \(H<p\) only the ordinary ridge test remains. For \(a\in\mathbb F_p,\ p>2\), the quadratic dependency always yields a new obstruction at degree \(2p\). In characteristic two \(xy\) is already a linear carry and the genuine new lowest exceptional layer is at degree four. The four-line test does not classify five or more additive directions.
