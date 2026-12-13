## Verdict

The newly constructed **local causal policy through rank six is valid after two repairs**:

1. the rank-six density estimate in the candidate uses the wrong monotonic corners and is not a valid lower bound;
2. the medium-chart \(Q_i\) are not admissible actual dyadic lengths when set equal to capacity exponents plus positive slack.

The rank-three ancestor, its INHERIT continuation, and the rank-six licence are otherwise sound. This does **not** identify the construction with the published rank-three ancestor or with any of the 22 published saving terms.

## 1. Rank-three ancestor and approximation rule

The box endpoints and width are correct:
\[
t^-=\frac{(76498,67498,30498)}{400000},\qquad
t^+=\frac{(76502,67502,30502)}{400000},\qquad
\chi=\frac1{100000}.
\]
It is ordered and lies below \(\mu_0=25/128\). The bounds on the other third-envelope candidates are correct, and
\[
E_3(t)=v(t_1)=\frac{1+t_1}{2}
\]
throughout \(C_3\). For \(I=\{1\}\),
\[
G_{\rm full},G_{\{1\}}\le \frac{211506}{400000}.
\]
Thus
\[
\Gamma_3=\frac{238249}{400000},\qquad
\lambda_3=\Gamma_3-\frac1{4000}
=\frac{238149}{400000}
\]
satisfies
\[
\frac12,\frac{211506}{400000}
<\lambda_3
<\frac{238249}{400000}
\le v(t_1).
\]

The candidate writes \(e>\chi/10\), but the source condition is
\[
\chi<\frac e{10}.
\]
The actual values do satisfy it:
\[
\frac1{100000}<\frac1{80000}.
\]
Moreover,
\[
0\le E_3-\lambda_3\le \frac{102}{400000}
<\frac{224}{400000}=4e+6\chi.
\]
The two odd tests pass:
\[
3t_1^+\le\frac{229506}{400000},\qquad
S_2^++3t_3^+\le\frac{235510}{400000},
\]
both below \(\lambda_3\). Since \(E_3=v(t_1)\) exactly, the numerical cap can in fact be chosen from the \(t_1\)-cell alone; there is no hidden dependence on \(t_4,t_5,t_6\).

## 2. Ranks four and five

Choosing INHERIT at rank four is legal: rank four is even, so no odd cube is imposed and no exclusion is introduced by retaining the cap. At rank five,
\[
S_4^++3t_5^+
=\frac{224514}{400000}
<\lambda_3,
\]
so the fifth prefix is retained at the inherited cap. Hence, for the explicitly constructed policy,
\[
L=\lambda_3
\]
at rank six.

The universal upper bound on legal rank-four/five continuations is valid:
\[
L\le R_5(t)\le U_5(t)\le \overline U
=\frac{238265}{400000}.
\]
The midpoint majorant calculation is correct:
\[
U_5(t_{\rm mid})=\frac{953}{1600}
=\frac{238250}{400000},
\]
and each chosen tent plane varies by at most \(15/400000\). The three-slot plane is smaller.

The stronger statement
\[
\lambda_3\le L\le\overline U
\]
should be limited to continuations whose cap changes are upward. The source explicitly says rank-four candidates exceed the inherited cap, but the rank-five wording speaks of the “smaller” and “larger” caps rather than explicitly stating that every admissible rank-five replacement is monotone upward. The constructed INHERIT path itself needs no such quantifier.

## 3. Rank-six branch

For the six-dimensional box,
\[
G_{\rm full}\le\frac{222514}{400000},\qquad
G_{\{2,6\}}\le\frac{231008}{400000},
\]
and
\[
b=t_2+t_6\le\frac{78004}{400000}
<\frac{25}{128}.
\]
Therefore the raw selected endpoint is
\[
v(b)\ge\frac{238998}{400000}.
\]
The physical cap
\[
\lambda_6=\frac{1909}{3200}
=\frac{238625}{400000}
\]
satisfies
\[
\frac12,\frac{222514}{400000},
\frac{231008}{400000}
<\lambda_6
<\frac{238998}{400000}\le v(b),
\]
and
\[
\overline U=\frac{238265}{400000}<\lambda_6.
\]

The density comparison should use the physical new cap \(M_6=\lambda_6\), not the raw licence endpoint \(v(b)\). The latter is only used to license the cap.

The rank-six cap can also be put in the source approximation form. Take
\[
\Gamma_6=\inf_Bv(t_2+t_6)=\frac{238998}{400000},
\qquad
e_6=\frac{373}{800000}.
\]
Then
\[
\lambda_6=\Gamma_6-2e_6,\qquad
\chi<\frac{e_6}{10},
\]
and
\[
0\le v(t_2+t_6)-\lambda_6
\le\frac{377}{400000}
<\frac{770}{400000}=4e_6+6\chi.
\]
If the source intends one common approximation parameter \(e\), one may instead use this \(e_6\) globally and replace \(\lambda_3\) by
\[
\Gamma_3-2e_6=\frac{237876}{400000};
\]
the support, rank-three odd, and rank-five inequalities still pass.

The source range check is exact:
\[
\lambda_3-S_6^+\ge\frac{26137}{400000}
>\frac{12494}{400000}
=2t_5^- -t_6^+
>\frac{10502}{400000}=t_6^+,
\]
and
\[
\lambda_6-S_6^-\le\frac{26637}{400000}
<\frac{31494}{400000}=3t_6^-.
\]
Thus the rank-six change is a legitimate even-prefix change after a retained fifth cube.

## 4. Corrected positive rank-six integral

The candidate's displayed estimate is invalid. It uses
\[
26253=\overline U-S_6^+,\qquad
26613=\lambda_6-S_6^+,
\]
but these are lower bounds for the two positive gaps. Since they occur in the denominator, the source lower enclosure requires whole-region **upper** bounds. Likewise, the product in the denominator must be bounded above, not below.

Here
\[
S_6^-=\frac{211988}{400000},\qquad
S_6^+=\frac{212012}{400000}.
\]
Hence valid whole-box upper bounds are
\[
\overline U-S_6\le
\frac{238265-211988}{400000}
=\frac{26277}{400000},
\]
\[
\lambda_6-S_6\le
\frac{238625-211988}{400000}
=\frac{26637}{400000},
\]
and
\[
\prod_{i=1}^6t_i\le
\frac{
76502\cdot67502\cdot30502\cdot15502\cdot11502\cdot10502
}{400000^6}.
\]
Since
\[
(\lambda_6-U_5)_+
\ge \lambda_6-\overline U
=\frac{360}{400000},
\]
the source's sixth-lower bound gives
\[
\boxed{
\Delta_6(B)\ge
\frac{1440\,400000^7}
{26277\cdot26637\cdot
76502\cdot67502\cdot30502\cdot15502\cdot11502\cdot10502}
\cdot\frac1{100000^6}>0.
}
\]
This is the requested conservative correction; no shrinking of the box is needed.

## 5. Medium chart: fatal proof gap as written

The basic identities
\[
\Theta_{\rm cov}=\ell+2\zeta,\qquad
v_0=2\Theta_{\rm cov}-1,\qquad
u_0=\frac23\left(\frac{57}{64}-\Theta_{\rm cov}\right)
\]
and the ordering
\[
v_0<\frac{78004}{400000}<u_0
\]
are correct. The displayed support inequalities also pass.

The error is the interpretation of \(Q_i\). The exponents
\[
a=\frac{1999}{8000},\qquad
b=\frac{78004}{400000},\qquad
c=\frac{60921}{400000}
\]
are capacity/support bounds, with \(a+b+c=\ell\). Setting
\[
\log_xQ_1=a+\eta,\qquad
\log_xQ_2=b+\eta,\qquad
\log_xQ_3=c+\rho+\eta
\]
exceeds those capacities:
\[
\log_xQ_1-a=\eta>0,
\]
\[
\log_xQ_3-c=\rho+\eta>0,
\]
and
\[
\log_x(Q_1Q_2Q_3)-\ell=\rho+3\eta>0.
\]
Thus the four displayed “margins” are evaluated at inadmissible dyadic lengths and do not instantiate the medium theorem.

For the stated whole-slot partition, the actual upper slot-group exponents are
\[
\kappa_1=\frac{76502}{400000},
\qquad
\kappa_2=\frac{78004}{400000},
\qquad
\kappa_3=\frac{57506}{400000}.
\]
With the prescribed rough-factor shift on \(G_3\), \(\rho=25/400000\), a support-respecting dyadic choice is
\[
\log_xQ_1^*=\frac{76502}{400000}+\eta,
\]
\[
\log_xQ_2^*=\frac{78004}{400000}+\eta,
\]
\[
\log_xQ_3^*=\frac{57531}{400000}+\eta.
\]
The exact capacity margins are
\[
a-\log_xQ_1^*
=\frac{3751679}{64000000}>0,
\]
\[
\log_xQ_2^*-v_0
=\frac{8641}{64000000}>0,
\qquad
u_0-\log_xQ_2^*
=\frac{86077}{192000000}>0,
\]
\[
c-\log_xQ_3^*
=\frac{542399}{64000000}>0,
\]
and
\[
\ell-\log_x(Q_1^*Q_2^*Q_3^*)
=\frac{4294077}{64000000}>0.
\]
These repair the capacity interpretation. However, the supplied source lines do not state the four analytic medium-theorem inequalities themselves, so the candidate's four claimed theorem margins cannot honestly be certified from the supplied source. The medium chart therefore remains **unproved as written**, even though its basic constants are consistent.

## 6. Coefficient and audit boundary

Given the stated PAPER-PASS result, the unmarked rational-wall box has the required ordered/squarefree coefficient realization, and the small/rough factorization supplies the asserted one-bounded \(\gamma_3*b\) modulus factor. There is no generic local objection from “missing other gamma norms,” provided the gates checked above are used.

This still does not supply:

- marked coefficients or descendants outside the box licence;
- the actual published rank-three parent label/cap;
- a common policy through all 22 terms or all rows;
- all-scale medium charts or every HB chart at \(U=x^{1/4}\);
- the full signed-distribution and finite-realization error choices;
- the published cube floor.

**Required summary:** the newly constructed local causal policy succeeds through rank six, with the corrected positive integral above. Its medium-chart section fails as a proof because its \(Q_i\) misuse support capacities. No published ancestry, all-22-term ledger, new \(G(a)\), or published cube floor is established.
