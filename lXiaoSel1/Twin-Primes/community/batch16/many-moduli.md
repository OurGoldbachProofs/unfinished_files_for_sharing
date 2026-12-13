# Matching at many primes, including all small prime powers

This strengthens [two-metrics](two-metrics.md). Section numbers of that paper apply unless indicated otherwise. We use the same external input and symbols \(A,X,L,Y_i,B,a,H,\tau,F_\pm,W_\pm,D\). A larger modulus range requires **a restriction on the initial prime**, not just extra characters in the proof.

## 1. Statement

In §§1–6 let Q now be **any** integer \(1\le Q\le L^A\); still \(H=L^A\varphi(Q)\). Put
\[
 V=1_{(N_-(a)N_+(a),Q)=1},\quad
 P_Q=\prod_{\substack{p\mid Q\\p>3}}\frac{p-3}{p-1},\qquad
 G=\prod_{\substack{p\mid Q\\p>3}}\frac{p-1}{p-2}.
\]
By comparison with the product over all integers \(n\ge3\),
\[
       2/3\ \le P_Q G^2=\prod_{\substack{p\mid Q\\p>3}}(1-(p-2)^{-2})
           \le1,\qquad G\ll_A 1+\log L .                           \tag{a}
\]
Use only initial records satisfying \(V=1\) and a chosen sign output prime. They have fraction
\[
                   (1+o_m(1))\frac{P_Q G D}{\log x}                 \tag{b}
\]
among all records. The conclusion (3) of two-metrics holds with the **stronger** count threshold
\[
                         \frac{G n_i n_j}{4\sqrt m\,H L}.            \tag{c}
\]
The constants are uniform for deterministic choices Q in the indicated range. This is not a claim that a single record works for all Q at once.

In particular, fix \(c_0>0\) and take
\[
             Q={\rm lcm}\{1,\ldots,\lfloor c_0\log L\rfloor\}.
\]
Then \(\log Q=(c_0+o(1))\log L\) by the prime number theorem, so take \(A>c_0\). Starting at the minus prime p, new plus primes \(p'\) have \(p'-p\equiv 2\) simultaneously modulo **every integer through** \(\lfloor c_0\log L\rfloor\), in addition to (2) and its full factor \(6bhcQ\). For these choices \(G\asymp\log\log L\) by Mertens. Without V the fraction of initial minus primes even eligible for such plus outputs is only of order \(1/G\): the prime mean without V is \(D+o_m(1)\), and a divisor of Q in the original plus form remains there after the change. The fresh primes are all larger than Q. No assertion of an exact twin follows.

## 2. The permitted residue cells

Use
\[
               F_\pm'=V F_\pm,\quad W_\pm'=V W_\pm,
                    \qquad G_0=DG V .
\]
With all but any one slot fixed, as that prime ranges over units modulo Q the fraction of residues with V=1 is precisely \(P_Q\): at each \(p>3\) dividing Q, the coefficient of the prime is a unit, and the distinct forbidden residues are of opposite sign. Higher powers use every lift, while 2,3 have no forbidden residues. The same result holds when specifying a residue of a itself. The maximal prime Bombieri–Vinogradov estimate in §4 for the single modulus Q at each \(Y_i\), with arbitrarily large **fixed** logarithmic savings, gives
\[
                 \mathbb EV=P_Q+O_{m,A,R}(L^{-R})
\]
for the chosen precision R. This uses no estimate for primes in progressions to power-size moduli at \(Y_i\).

In §2 take \(R>4A+30\), hence \(K=K(A)\) fixed, \(B_0>A+2\) above the given threshold. In (5), inserting V costs at most \(\varphi(Q)\) from character expansion: for each complementary record, expand V in the residue of the active product, a function of the units modulo Q bounded by one. Each coefficient can depend on the external record, which is permitted by the injective complementary map; every added character still splits into individual prime coefficients. Thus for \(|S|=K\)
\[
       \|P_S\{\zeta(a)(F_\pm'-W_\pm')\}\|_1\ll_{m,A} L^{A+3-R}.
\]
No factor Q is needed on the proper powers themselves but would be harmless. From (6)–(8) this gives \(E_S(F_\pm'-W_\pm')=o_m(1)\).

In §4 a cell in one slot either has V identically zero or has **no** excluded residue at any \(p\mid Q\). On the latter cells use the same (9) with D replaced by DG: all \(p>3\) dividing Q lie below w, and their normalized factors have become \(p/(p-1)\) instead of \(p(p-2)/(p-1)^2\). Only use squarefree d coprime to Q in the expansion. The error is now \(O(G\mu/w)+O_{m,A}(L^{-R})\); an extra fixed logarithmic saving in prime Bombieri–Vinogradov pays any occurrence of G. On summing the estimates over the admissible residues in the whole slot we get \(\mathbb E W_\pm'=DG\mathbb EV+o_m(1/G)\). This proves (b) by the preceding transfer and \(\log N_\pm=\log x+O(1)\).

For a single slot, the conditional cell mass is again at most \(C/H\). Formula (7) gives \(E_{\{i\}}(W_\pm'-G_0)=o_m(1)\). Also
\[
     E_{\{i\}}(G_0)\ll D^2G^2\,\mathbb E V\ll1
\]
by (a); in particular the uniform constant survives when Q has many distinct primes. The K-position estimate therefore holds also for \(F_\pm'-G_0\).

## 3. Why there is no extra product over odd primes in the single-position cost

In (10), when \(t'\equiv t\bmod Q\) and \(3<p\mid Q\), the roots from the two copies of the selected sign coincide. Merely applying the old bound would pay a product over these p. Instead include the opposite sign at t **as a forbidden residue** at each such prime, by V. Thus the three exclusions on h are
\[
           h\equiv0,\qquad 6bcth\equiv1,\qquad 6bcth\equiv-1
                          \pmod p .
\]
They are distinct because the multiplier is a unit. These primes all lie below the trial cutoff \(X^{.01}\). The same Selberg square now gives (10) for \(F_\pm'\) with the product restricted to \(p\nmid Q\). Every d in the ensuing expansion is coprime to Q. The argument using moduli Qd, including its tail for \(t\ne t'\), applies with no change since \(\varphi(Qd)=\varphi(Q)\varphi(d)\) and \(H m\tau/\varphi(Q)=1\). The equal-t contribution remains negligible. This proves a uniform limiting bound on \(E_{\{i\}}(F_\pm'-G_0)\) and hence (11) for these errors.

## 4. Restricting the anchor to the thinner initial sample

Given the external variables, among the cells in (12) **at most \(2H P_Q\)** have V=1, since only \(P_Q\varphi(Q)\) of the possible residues of a are allowed. The relevant average is over all records before imposing either the primality or V restriction. On the permitted cells let \(f_{\pm,C}\) again denote the average of the original \(F_\pm\), not the error. Then
\[
 \mathbb E\big[V|f_{\pm,C_*}-DG|\big]
     \le\left(\frac{2P_Q}{m-1}
                 \sum_{j\ne i}E_{\{i,j\}}(F_\pm'-G_0)\right)^{1/2}
     \ll_A \frac{\sqrt{P_Q}}{\sqrt m}+o_m(\sqrt{P_Q}).
\]
The total probability of permitted cells with \(\mu_C<1/(\sqrt m H)\) is at most \(2P_Q/\sqrt m\). The probability of a permitted cell with either average less than G is
\(O_A(\sqrt{P_Q}/(G\sqrt m))+o_m(\sqrt{P_Q}/G)\), since \(D>2\). Thus the bad permitted cells have total mass \(O_A(P_Q/\sqrt m)+o_m(P_Q)\). Their initial-prime weight for either sign has upper bound DG times this mass plus the last absolute error, hence
\(O_A(P_QG/\sqrt m)+o_m(P_QG)\) by (a). Now divide by the weighted mean in (b), i.e. \((1+o_m(1))P_QGD\), and pass to the uniform prime count as in §6. A permitted good cell has the increased lower threshold G for each sign, giving (c) after removing unchanged coordinates. This finishes the proof.

This correction uses the opposite form only at primes of Q. Requiring it to be an actual prime **before** replacing any position is precisely the unavailable step.
