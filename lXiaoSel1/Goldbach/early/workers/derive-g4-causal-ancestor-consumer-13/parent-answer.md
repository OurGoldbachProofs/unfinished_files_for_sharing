## 1. Construct the rank-three ancestor first

Choose the first-three-coordinate box, independently of the last three coordinates,
\[
C_3=\prod_{i=1}^3
\left[\frac{500a_i-2}{400000},\frac{500a_i+2}{400000}\right],
\qquad (a_1,a_2,a_3)=(153,135,61).
\]
Thus
\[
t^-=\frac{(76498,67498,30498)}{400000},\qquad
t^+=\frac{(76502,67502,30502)}{400000}.
\]
Every coordinate has width
\[
\chi=\frac1{100000}.
\]
It lies strictly inside the three published bins, and
\[
t_1^+<\frac{25}{128}<\frac{19}{96}.
\]

On \(C_3\), the six displayed third-envelope candidates satisfy
\[
\begin{aligned}
v(t_1+t_2)&<\frac{353}{1000},&
v(t_1+t_3)&<\frac{491}{1000},\\
v(t_2+t_3)&<\frac{525}{1000},&
v(S_3)&<\frac{237}{1000},\\
\Lambda_{\rm cap}-\frac{3t_3}{8}&<\frac{57}{100},
\end{aligned}
\]
whereas
\[
v(t_1)=\frac{1+t_1}{2}
\in\left[\frac{238249}{400000},\frac{238251}{400000}\right].
\]
Hence the envelope is exactly \(E_3(t)=v(t_1)\), whether or not the other candidates are licensed.

For the selected branch \(I=\{1\}\),
\[
G_{\rm full},G_{\{1\}}\le \frac{211506}{400000}.
\]
Choose
\[
e=\frac1{8000}>\frac{\chi}{10},\qquad
\Gamma_3=\inf_{C_3}E_3=\frac{238249}{400000},
\]
and use the source construction
\[
\lambda_3=\Gamma_3-2e=\frac{238149}{400000}.
\]
Then
\[
\frac12,\frac{211506}{400000}<\lambda_3
<\frac{238249}{400000}\le v(t_1).
\]
This is a genuine branch licence, not merely a low cap. Moreover,
\[
0\le E_3-\lambda_3\le\frac{102}{400000}
<\frac{224}{400000}=4e+6\chi.
\]
The odd tests pass:
\[
3t_1\le\frac{229506}{400000}<\lambda_3,\qquad
S_2+3t_3\le\frac{235510}{400000}<\lambda_3.
\]

## 2. Extend causally and choose INHERIT at ranks four and five

Now choose the six-dimensional extension
\[
B=\prod_{i=1}^6
\left[\frac{500a_i-2}{400000},\frac{500a_i+2}{400000}\right],
\quad
a=(153,135,61,31,23,21),
\]
so the last-three endpoints are
\[
\frac{(15498,11498,10498)}{400000},
\qquad
\frac{(15502,11502,10502)}{400000}.
\]
No ancestor constant or label was chosen from these last three coordinates.

Choose INHERIT at ranks four and five. This is permitted by the source clause “an inherited region keeps its parent's decision.” There is therefore no positive rank-four replacement in this newly constructed policy; demanding one would be a different ledger. Rank four is nevertheless harmless because “At an even prefix a change of cap is made after admitting the prefix; it introduces no exclusion at that rank.”

The fifth test passes already at the ancestral cap:
\[
S_4+3t_5\le
\frac{76502+67502+30502+15502+3(11502)}{400000}
=\frac{224514}{400000}<\lambda_3.
\]
Thus choosing INHERIT leaves the physical cap
\[
L=\lambda_3.
\]

More strongly, consider any legal rank-four/five continuation of this constructed ancestor. Rank-four candidates “exceed[] the inherited third cap,” and rank-five replacement only increases the inherited cap. Hence, by induction,
\[
L\ge\lambda_3.
\]
The source’s exact fifth-envelope clause gives
\[
L\le R_5(t)=
\max\left\{\Lambda_{\rm cap}-\frac{3t_3}{8},
v(b_J):\varnothing\ne J\subseteq\{1,\ldots,5\}\right\}.
\]
Since \(R_5\) includes \(v(t_1)\ge\Gamma_3>\lambda_3\), this also covers the INHERIT case. Thus the missing rank-four/five cap array is unnecessary for every legal continuation of *our* rank-three label.

For the frozen midpoint majorant, no subset sum \(b_J\) equals \(25/128=156.25/800\), so the constant plane \(153/256\) is never selected. The closest subset sums are \(153/800\) and \(158/800\), giving
\[
U_5(\text{midpoint})=\frac{953}{1600}
=\frac{238250}{400000}.
\]
A selected affine tent plane varies by at most
\[
\frac32\cdot5\cdot\frac1{200000}
=\frac{15}{400000};
\]
the three-slot plane is below \(57/100\). Therefore, uniformly on \(B\),
\[
U_5(t)\le\overline U:=\frac{238265}{400000}.
\]

## 3. Licensed rank-six improvement and positive raw density

The published mask is \(I=\{2,6\}\). Upper-endpoint calculation gives
\[
G_{\rm full}\le\frac{222514}{400000},\qquad
G_{\{2,6\}}\le\frac{231008}{400000}.
\]
Also
\[
b=t_2+t_6\in
\left[\frac{77996}{400000},\frac{78004}{400000}\right]
<\frac{25}{128},
\]
so
\[
M=v(b)\ge\frac{238998}{400000}.
\]
Choose the physical rank-six cap
\[
\lambda_6=\frac{1909}{3200}=\frac{238625}{400000}.
\]
Then
\[
\max\left\{\frac12,G_{\rm full},G_{\{2,6\}}\right\}
\le\frac{231008}{400000}
<\lambda_6
<\frac{238998}{400000}\le M,
\]
and
\[
\overline U=\frac{238265}{400000}<\lambda_6.
\]
Thus the rank-six branch is licensed throughout \(B\).

The source’s fifth-cube implication is explicit:
\[
\lambda_3-S_6\ge\frac{26137}{400000}
>\frac{12494}{400000}
=2t_5^- -t_6^+
>\frac{10502}{400000}=t_6^+.
\]
Furthermore,
\[
\lambda_6-S_6\le\frac{26637}{400000}
<\frac{31494}{400000}=3t_6^-.
\]
Hence
\[
1<\frac{L-S_6}{t_6}
<\frac{\lambda_6-S_6}{t_6}<3
\]
for every legal inherited \(L\in[\lambda_3,\overline U]\). The raw comparison is therefore
\[
\frac{4(\lambda_6-L)}
 {(L-S_6)(\lambda_6-S_6)\prod_{i=1}^6t_i}.
\]
It decreases with \(L\), so on \(B\) it is at least
\[
\frac{1440\,400000^7}
{26253\cdot26613\cdot
76498\cdot67498\cdot30498\cdot15498\cdot11498\cdot10498}>0.
\]
Since \(\operatorname{vol}(B)=100000^{-6}\), multiplication by the volume gives a strictly positive local contribution. This is only the constructed subbox contribution, not the published whole-cube floor.

## 4. One-scale medium chart

Take \(N=x\), \(q_0=\alpha_0=1\), \(U=x^{1/4}\), \(\vartheta=7/32\), and choose
\[
\ell=\frac{1911}{3200}>\lambda_6,\qquad
\zeta=\frac1{8000},\qquad
\sigma=\frac1{16000000}.
\]
Then
\[
\Theta_{\rm cov}=\frac{9559}{16000},\qquad
v_0=\frac{1559}{8000},
\]
and
\[
u_0=\min\left\{\frac{139199}{544000},\frac{4691}{24000}\right\}
=\frac{4691}{24000}.
\]
For \(I=\{2,6\}\),
\[
b_I^{\rm upper}=\frac{78004}{400000}.
\]
The exact ordering is
\[
v_0=\frac{1559}{8000}
<\frac{78004}{400000}
<\frac{4691}{24000}=u_0.
\]
Also
\[
G_{\rm full}^{\rm upper},G_I^{\rm upper}
<\ell=\frac{238875}{400000}.
\]

Thus
\[
A=x^{1999/8000},\qquad
D=x^{1911/3200},\qquad
C=x^{60921/400000}.
\]
The whole-slot partition
\[
G_1=\{1\},\qquad G_2=\{2,6\},\qquad G_3=\{3,4,5\}
\]
passes. Choose
\[
\eta=\frac1{64000000},\qquad \rho=\frac1{16000},
\]
and, after absorbing fixed dyadic constants asymptotically, take
\[
Q_1=x^{1999/8000+\eta},\quad
Q_2=x^{78004/400000+\eta},\quad
Q_3=x^{60921/400000+\rho+\eta}.
\]
The four right-minus-left exponent margins are respectively
\[
\frac{7995}{64000000},\quad
\frac{16605}{64000000},\quad
\frac{25503}{16000000},\quad
\frac{2074018}{16000000},
\]
all positive.

## 5. Coefficient interpretation and audit boundary

The earlier decisions remain fixed, and the rank-six change occurs at an even prefix after admission. The source states that “The earlier membership decisions are retained” and that an even-prefix change “introduces no exclusion at that rank.” Consequently all first exclusions in the continuation occur at odd full rank. The quoted first-exit identity then gives
\[
\sum_{d\in\mathcal T}\mu(d)\xi(d)
=\prod_p(1-\xi(p))
+\sum_{e\ {\rm first\ exit}}\xi(e)
 \prod_{p<p_{\rm last}(e)}(1-\xi(p)),
\]
so its upper divisor sum is nonnegative. The descendant-square inequality
\[
S_{j-1}+2t_j\le S_{j-2}+3t_{j-1}<\lambda
\]
preserves the required squares.

For the sign-selected small-prime coefficient, disjoint small/rough supports and unique factorization give
\[
|(\gamma_3*b^+)(q_3)|\le1.
\]
This certifies only that modulus weight. The bound on \(\beta_m\) supplies no convolution modulus norm; the other two weights, residue-unit restrictions, repeated-label factorials, and squarefree removal remain separate.

**Audit.** The boxes, caps, INHERIT labels, \(\overline U\), density bound, and medium constants are independently constructed. The bins, mask, hashes, and witness fields are published row data. For a newly constructed valid policy, there is no local ancestry gap. To identify the *published replacement ledger*, however, one must additionally know that its actual rank-three parent label/cap is the ancestor constructed here; the proposition begins “Fix such a finite admissible policy,” and the supplied row does not identify that policy. The published floor, a common policy through all 22 terms, all medium lengths, and the global error parameter require separate evidence.
