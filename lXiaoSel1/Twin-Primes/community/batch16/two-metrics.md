# Two positions, two notions of closeness, one genuine starting prime

**Local paper result with external input.** We use [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed, **not** any proposed change to the operator proof. We also use the usual maximal prime Bombieri–Vinogradov theorem, the elementary Selberg upper bound recalled below and Mertens' estimate. The argument is not an independent check of the preprint. The exact twin-prime statement stays open.

## 1. Statement and quantifiers

Fix any \(A>0\). Fix a sufficiently large integer m in terms of A before letting \(X\to\infty\) through integers. Put
\[
 L=\log X,\quad B=X^{1/3},\qquad Y_i=\exp(16^{i-1}L^{1/m})\quad(1\le i\le m),
 \qquad Q=2^{\lfloor A\log_2 L\rfloor},\quad H=L^A\varphi(Q),\quad
 \tau=\frac1{m L^A}.
\]
The letters in each record are independent uniform primes
\[
 b\in(B,1.05B],\qquad h\in(X,1.1X],\qquad
 t_i\in(Y_i,(1+.01/m)Y_i].
\]
There are no congruence requirements on these primes. Write \(n_i\) for the size of the i-th small prime set, \(a=\prod_i t_i\), \(N_\pm(a)=6abh\pm1\), \(F_\pm=\Phi(N_\pm(a))\) where \(\Phi(n)=(\log n)1_{\mathbb P}(n)\). Put
\[
 D=3\prod_{p>3}(1-(p-1)^{-2})\ge9/4.
\]
Here and below an \(o_m(1)\) is taken as X tends to infinity with m, A fixed. All constants in the **limiting** estimates below are independent of m for m sufficiently large.

Either sign may be used to select the **initial** records with that output prime. These records have fraction \((D+o_m(1))/\log x\), where \(x=6BX\prod_iY_i\). Each initial prime determines its record uniquely by factorization. Take the uniform distribution on these records and fix any i. Call j, \(j\ne i\), available if the following holds **for each sign separately**: at least
\[
                   \frac{n_i n_j}{4\sqrt m\,H L}                      \tag{1}
\]
different primes \(N_\pm(a')\) can be obtained by replacing \(t_i,t_j\), changing **both** entries and no others, with
\[
             a'\equiv a\pmod Q,\qquad |\log(a'/a)|\le\tau .           \tag{2}
\]
The same replacement is not required to give both signs. We prove
\[
    \limsup_X\max_i\mathbb E_{\rm initial}
           \frac{\#\{j\ne i:\ j\ \text{unavailable}\}}{m-1}
                                   \ll_A m^{-1/2}.                   \tag{3}
\]
In particular for all but \(O_A(m^{-1/4})+o_m(1)\) of the initial primes, at most that same **order of fraction** of the \(\binom m2\) pairs are unavailable. Choices from different changed pairs give different outputs for a given sign. When the initial prime is \(p=N_-(a)\) and the new one \(p'=N_+(a')\),
\[
       p'-p=2+6bh(a'-a),\qquad p'-p\equiv2\bmod (6bhcQ),\quad
             c=a/(t_i t_j).
\]
Indeed \((c,Q)=1\). We have \(|(p'-p)-2|\le 2\tau(p+1)\) eventually, yet \(|p'-p|\ge6bhcQ-2\): these are **not** exact twins. In particular no orientation \(p'>p\) is being imposed.

## 2. Why the short slots have this size

Let \(L_x=\log x\asymp L\). Use Hughes Theorem 36 with band ratio parameter \(c_0=2\), \(\vartheta=1/4,\kappa=1/10\), and precision \(R>2A+20\), giving a fixed number K of slots and fixed lower-start and model exponents. We can take \(K\ge3\) for the following argument: if necessary enlarge by fixing any superset and using that its projection is a contraction on the smaller-slot projection. Fix \(B_0\) above the model threshold and let \(w=L_x^{B_0}\),
\[
 W_\pm=1_{P^-(N_\pm(a))>w}\prod_{p\le w}(1-1/p)^{-1}.
\]
Take m larger than K and 11. The start \(L^{1/m}\) is above any fixed multiple of \(\log L_x\) and below \(L_x^{1/10}\), and all m slots lie within the first m bands since \(2\cdot16^{m-1}L^{1/m}=o_m(L_x^{1/4})\). The support is in \(x<N_\pm\le 2x\) for X sufficiently large: the lower edge is protected by the first prime \(h>X\) with X integral. The number of records is
\[
               \asymp_m \frac{x}{L^3},
        \qquad \prod_{i=1}^m\log Y_i=16^{m(m-1)/2}L.                \tag{4}
\]
This loses only three powers of L even when m is chosen after the precision. In return, \(\tau^{-1},Q,w\) are only fixed powers of **each** \(\log Y_i\) in the X limit.

Let \(\zeta(a)=\chi(a)a^{is}\) with any character modulo Q and any real s. Write \(P_S\) for conditional expectation over the small primes indexed by S; b,h are never averaged out by this operator. For every K-subset S,
\[
   \big\|P_S\{\zeta(a)(F_\pm-W_\pm)\}\big\|_1\ll_{m,A} L^{3-R}.        \tag{5}
\]
In fact, on each selected band take the short interval indicator times \(\chi(t)t^{is}\) as the individual prime coefficient. Aggregate the other slots, b,h and **the factor 6** in the complementary integer \(n=6bh\prod_{i\notin S}t_i\). This inclusion is injective. Thus the unrestricted complementary coefficient can encode a separate phase for each external record, including its own part of \(\zeta\). Apply the second estimate in (2.2) there with multiplier 1 and shift \(+1\) for \(F_-\), \(-1\) for \(F_+\); these choices have common admissible constants. Proper powers cost \(O(x^{1/2}\log^2 x)\) by injectivity. Dividing by (4) and choosing phases gives (5). Uniformity here uses no smoothness in s.

For a position i, every fixed choice of b,h and the other primes has
\(\mathbb E_{t_i} W_\pm=D+o_m(1)\); the more precise interval version is given in §4. Thus taking \(\zeta=1\) above proves the mean assertion, because all output logarithms are \(\log x+O(1)\).

## 3. A common partition for real and binary proximity

Translate a grid of width \(\tau\) on \(\log a\) by a uniform offset \(u\in[0,\tau)\). The cells also specify the odd residue of a modulo Q. For two products a and a' their chance of lying in the same cell, multiplied by H, equals
\[
 K_H(a,a')= H\,1_{a\equiv a'(Q)}
                         (1-|\log(a/a')|/\tau)_+
             =\int \zeta(a)\overline{\zeta(a')}\,d\nu(\zeta).         \tag{6}
\]
Use the uniform probability on the characters, an independent frequency with density
\(\frac{\tau}{2\pi}(\frac{\sin(\tau s/2)}{\tau s/2})^2\,ds\), and multiply their product measure by H. Positivity, total mass H and multiplicativity on each selected slot are all important.

For any function G of a record set
\[
 E_S(G)=\int\|P_S(\zeta G)\|_2^2\,d\nu.
\]
Holding the other entries fixed, let \(\mu_C\) be the conditional probability of cell C when resampling S, \(G_C\) the corresponding conditional mean. Ignore empty cells. Then
\[
 E_S(G)= H\,\mathbb E_{\rm outside,\,u}
                            \sum_C\mu_C^2|G_C|^2.                    \tag{7}
\]
The equality follows by opening the square and using (6). From (5), \(\|F_\pm-W_\pm\|_\infty\ll L\) and \(H\le L^{2A}\),
\[
             E_S(F_\pm-W_\pm)=o_m(1)\qquad (|S|=K).                 \tag{8}
\]
The difficulty is to keep the **single** position cost bounded as H grows.

## 4. A single short interval in a prescribed residue

In one slot write \(Y=Y_i\), \(J=(Y,(1+.01/m)Y]\), \(T=\#(\mathbb P\cap J)\asymp Y/(m\log Y)\), and use t for its prime. In this and the next section **all limiting constants** in this comparison may be absolute since the ratio \(T/(.01Y/(m\log Y))\) tends to one for fixed m. For any subinterval \(J'\subseteq J\) and odd residue r modulo Q, and any fixed external record, put
\[
 \mu=\mathbb P(t\in J',\ t\equiv r\bmod Q).
\]
Then
\[
 \mathbb E_t 1_{\{t\in J',t\equiv r(Q)\}}(W_\pm-D)
                           =O(\mu/w)+O_{m,A}(L^{-R}),                \tag{9}
\]
uniformly, even for very short pieces. Here the fixed precision R may also enter the implicit constants. To prove (9) put \(c=a/t\), so the linear form is \(6bcht\pm1\). The primes 2,3 never remove a point. All factors b,c,h are greater than w or products of such primes. For each \(3<p\le w\) exactly one unit t residue is forbidden. In the progression modulo Q, truncate the survival indicator at adjacent even and odd orders around \(C_R\log L\). Each selected squarefree d gives exactly one reduced class modulo Qd; these moduli are distinct for fixed Q and
\[
            Qw^{C_R\log L+3}=\exp(O_{A,R,B_0}((\log L)^2))
                                    =Y^{o_m(1)} .
\]
Maximal prime Bombieri–Vinogradov at \(2Y\) therefore gives errors, summed over d before normalization, bounded by \(O_N(Y/(\log Y)^N)\) for any fixed N. For example use \(N>m(R+10)\); this is sufficient after dividing by T and multiplying the model normalizer \(O(\log L)\). The two main terms differ by less than \(L^{-R-2}\) after normalization by taking \(C_R\) sufficiently large, since \(\sum_{3<p\le w}1/(p-1)=O_{B_0}(1+\log\log L)\), using the exponential series tail. Completing the product gives
\[
  3\prod_{3<p\le w}\frac p{p-1}\left(1-\frac1{p-1}\right)=D+O(1/w).
\]
The progression count without the exclusions has the same approximation to the interval integral divided by \(\varphi(Q)T\), with error \(O_{m,A}(L^{-R})\), proving (9). For the **unrestricted** mean stated in §2, omit the congruence from this argument (use modulus 1 instead).

If \(\log J'\) has length at most \(2\tau\), the same prime estimate without the exclusions gives \(\mu\le C/H\) eventually. The interval length is \(O(\tau Y)\), so the factor m from T is canceled by the \(1/m\) in \(\tau\). With S a single slot each cell in (7) is exactly a progression segment of this type, and there are at most \(2H\) nonempty cells eventually. In (7) use (9) in the form
\[
 \mu_C |(W_\pm-D)_C|\ll\mu_C/w+O_{m,A}(L^{-R}).
\]
Squaring and summing gives \(E_{\{i\}}(W_\pm-D)\ll w^{-2}+O_{m,A}(H^2L^{-2R})=o_m(1)\). Enlarging a projection set can only decrease its energy. Also \(E_{\{i\}}(1)=O(1)\), with an absolute limiting bound.

## 5. The true prime energy in one position

We show \(\limsup_X E_{\{i\}}(F_\pm)\ll1\). Open (6) with independent primes \(t,t'\) in J, same b,c,h. The diagonal costs \(O(HL^2/T)=o_m(1)\). For \(t\ne t'\), average first over h. The three forms
\[
            h,\qquad 6bcth\pm1,\qquad 6bct'h\pm1
\]
have three distinct forbidden roots at all \(p>3\) not dividing \(bctt'(t-t')\), with the **same sign** on the two outputs. Thus
\[
       \mathbb E_h F_\pm(t)F_\pm(t')
                 \ll \prod_{\substack{p>3\\p\mid t-t'}}(1+C/p).     \tag{10}
\]
For detail use [the elementary Selberg square](../batch14/adjacent-rows.md) §4 on h, omitting the exceptional primes and 2,3. With cutoff \(X^{1/10}\), trial primes through \(X^{.01}\), the logarithmic first moment of the trial divisor is at most \(.03L+O(1)\); at least half the mass remains. Floor errors cost \(O(X^{.2+o(1)})\) since there are at most \(3^{\omega([d,e])}\) residues. The main count is \(O(X/L^3)\) times the lost-root product. Dividing by \(\asymp X/L\) possible primes h and paying at most \(4L^2\) for the logs proves (10), since the product of the penalties at primes dividing \(bctt'\) is \(1+o_m(1)\).

It remains to average (10) with weight \(K_H\le H\) on (2). Fix t and expand the product in (10) on squarefree \(d\mid t-t'\), \((d,6)=1\), with coefficients \(C^{\omega(d)}/d\). For \(d>Y^{.35}\) the total weighted tail at distinct t,t' is
\[
       \ll H Y^{-.35}(1+C)^{\omega(|t-t'|)}=o_m(1)
\]
by \(|t-t'|\le Y\) and \(H=Y^{o_m(1)}\). For \(d\le Y^{.35}\) allow equality in the upper bound and require
\[
    t'\in J\cap[t e^{-\tau},t e^\tau],\qquad t'\equiv t\bmod Qd .
\]
Here t is a unit and \(Qd\le Y^{.4}\) eventually. Maximal prime Bombieri–Vinogradov again pays the sum of the errors: \(C^{\omega(d)}/d\) is bounded and the factor \(H/T\) costs only fixed logarithmic powers at this Y. The normalized main terms total at most
\[
      \ll \frac{H\,m\,\tau}{\varphi(Q)}
            \sum_{(d,6)=1}\frac{C^{\omega(d)}}{d\varphi(d)}\ll1.
\]
There is no factor depending on a set of increasing odd prime divisors of Q in this argument; here Q is a **power of 2**. This proves the assertion. In particular there is an absolute limiting bound on every \(E_{\{i\}}(F_\pm-D)\), whereas (8)–(9) give \(E_S(F_\pm-D)=o_m(1)\) for every \(|S|=K\).

## 6. Returning to the original prime, not a freely chosen external row

Fix i. By [ST (3)](finite-interfaces.md), applied separately to each sign,
\[
     \limsup_X\sum_{j\ne i} E_{\{i,j\}}(F_\pm-D)\ll_A1 .              \tag{11}
\]
Having finitely many K-subsets for fixed m is essential: every one of their errors is taken to zero **before** increasing m.

Choose a partner j uniformly and use the random partition of §3. Given the outside record, a cell now prescribes the residue and the log interval of the **product** of two fresh primes. There are at most \(2H\) such cells, since the log support has length at most \(.02/m\). Do not presume the cells are equally likely. Let \(C_*\) be the cell of the initial record and write \(f_{\pm,C}\) for the within-cell means of \(F_\pm\). Before restricting the initial record to a prime, (7), (11) and Cauchy give
\[
 \mathbb E|f_{\pm,C_*}-D|
 =\mathbb E_{\rm outside,\,j,u}\sum_C\mu_C|f_{\pm,C}-D|
 \le \left(\frac{2}{m-1}\sum_{j\ne i}E_{\{i,j\}}(F_\pm-D)\right)^{1/2}
 \ll_A m^{-1/2}+o_m(1).                                             \tag{12}
\]
The probability of a cell of mass less than \(1/(\sqrt m H)\) is at most \(2/\sqrt m\). Call a cell bad if this happens or if either conditional average is below 1. As \(D\ge9/4\), the aggregate bad probability is \(O_A(m^{-1/2})+o_m(1)\). To restrict to genuine initial primes with chosen sign \(\sigma\), observe that badness is determined by j, u, the outside record and the cell. Therefore
\[
 \mathbb E[F_\sigma 1_{\rm bad}]
    =\mathbb E[f_{\sigma,C_*}1_{\rm bad}]
    \le D\,\mathbb P({\rm bad})+\mathbb E|f_{\sigma,C_*}-D|.
\]
Divide by the mean of \(F_\sigma\); conditioning on the prime indicator instead has an \(O(1/L)\) cost by the output log range. This is why the result retains a genuine starting prime.

On a good cell there are at least \(n_i n_j/(2\sqrt m H L)\) successful replacements for each sign, since each prime contributes at most \(2L\). Remove the at most \(n_i+n_j\) choices leaving either small entry unchanged. This loses at most half the displayed number eventually. The others satisfy (2) by construction and give distinct primes by unique factorization. Unavailability is consequently bounded by badness **for every grid offset**, so the random offset has disappeared from (3). This proves the claim, and Markov after averaging i gives its last fraction assertion.

The argument requires two distinct replacement positions. The level missing only one coordinate in the projection decomposition remains uncontrolled for a single replacement. Nor is the exact equality \(a'=a\) contained in (1).
