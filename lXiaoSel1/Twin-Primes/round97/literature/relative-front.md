# R97-L13 · Relative fronts: a signed total-variation law on the individual true prime labels

Fix \(h=+2\) or \(-2\) separately. Use exactly the dyad, normalization \([\,\cdot\,]\), coefficients, slacks, triggers and **raw** corrections of [L12](slope-exchange.md), at \(\gamma=1\) or \(2-e^{-k}\). In particular a label q in this note is a prime **dividing n**; the actual translated test is always \(1_{\mathbb P}(n+h)\). Set
\[
 R=1/50,\quad r=1/2-\log_Xq,\quad
 1600\le T\le k,\quad
 \eta=\sqrt{T/k},\quad r_*=e^{-(1-\eta)k},\quad
 W=T/320,\quad m_0=\lfloor T/10\rfloor.
\]
All limits in X are for k,T fixed. Empty label ranges cost zero. Let \(q\) range over the primes with \(r_*\le r\le R\). For each squarefree index d containing q, let \(t=d/(d,U)=qE\), where \(U=\prod_{3\le p\le P_k}p\) over primes as in L12. Write \(j=\Omega(E)\), \(u=\gamma r-\log_X E\). We now cut at the **relative** depth \(\log(\gamma r/u)\), not L12's absolute \(\log(\gamma R/u)\). Define
\[
 {\cal P}_{\gamma,q}(X)=
  -\sum_{\substack{d\ {\rm admissible},\,q\mid d\\
     j\le m_0,\ u\ge\gamma r e^{-W}}}
  [1_{d\mid n,\ \Omega(n)\ge k+2}\,a_d(n)C_d(n/d)] .
\]
Only squarefree indices are relevant. Our result, with absolute implied constant, is
\[
 \boxed{\displaystyle
 \limsup_X\sum_q\left|{\cal P}_{\gamma,q}(X)+\frac{8r}{q-1}\right|
       \ll (1+k)e^{-T/640}.}                                       \tag{1}
\]
Thus every multiplier \(|\zeta_q|\le1\), even chosen from the actual signed prices, is allowed on this **substatistic**. For instance take \(T=1920\log k\) at sufficiently large k. Labels extend to \(r=\exp(-k+\sqrt{1920k\log k})\) and the limiting total variation error is \(O(k^{-2})\). The total signed price tends to
\[
             -\int_0^R\frac{8r\,dr}{1/2-r}=-4\log(25/24)+4/25
                        =-0.003287978081\ldots
\]
for **both** slopes. This does not say that all the rows with a given q have this cost. We have used only a front at relative depth W and a bounded number of additional core factors. No twin lower bound follows.

## 1. Keep the empty list as a mass

Use the slice densities, tents and coefficients \(b_j(r,y)\) from L12 (4) and the same notation for their absolute values and sources. Put \(u_0=\gamma r,\ u=u_0e^{-w},\ s=u_0-u\). At a **fixed** r, set
\[
 dA_0=(1-4r^2)\delta_0,\qquad
 dA_j(w)=u_0\left(\int b_j(r,y)\,d\mu_j^s(y)\right)dw,\quad j>0.
\]
Let \(dE_j,dG_j,dD_j\) be defined using \(|b_j|,\Delta_y H_r(0),|\Delta_y H_r(0)|\), with the same atom in all four versions. The factor \(u_0\), not u, gives the exact full-square coefficient \(4/u_0\) after using \(ds=u\,dw\). With \(\kappa_l(w)=\int\mathcal W_{1/4}\,d\mu_l^{1-e^{-w}}\) as in L12,
\[
 dA_j=dG_j-\sum_{l=1}^j dA_{j-l}*(\kappa_l\,dw),\qquad
 dE_j\le dD_j+\sum_{l=1}^j dE_{j-l}*(\kappa_l\,dw).                   \tag{2}
\]
Indeed on a parent with slack \(u'\), the removed coordinates sum to \(u'-u\), costing \(K_l(1-u/u')/u'\), and integration in parent mass contributes \(u' dw'\). If the parent is empty the full deletion costs \(b_0 K_j(1-e^{-w})\) in the density, exactly the convolution with the atom.

The absolute estimate is uniform in this relative frame:
\[
 \int_{[0,\infty)}e^{-13w/2}\sum_{j\ge0}(2/5)^j\,dE_j(w)\ll1.           \tag{3}
\]
For the source rescale the coordinates by \(u_0\). The resulting mass variable is \(z=1-e^{-w}\in(0,1)\), the Laplace weight times dw becomes \((1-z)^{11/2}dz\), and the slice's \(u_0^{-1}\) cancels. Bound by the full simplex without that weight. For the smooth term \(-4(r-u_0x)_+^2\) pair at the minimum coordinate m to gain \(O(2^j m)\). For the sharp term the cutoff is \(1/\gamma\ge1/2\). For \(j=1\) a difference requires \(z>1/\gamma\), costing \(O(1)\). For \(j\ge2\) pair at m and denote the maximum by M. Necessarily \(M\ge1/(2j)\). For each surviving pair a subset missing m lies in \((1/\gamma-m,1/\gamma]\). If it contains M, M is restricted to length m. If not, then either \(m\ge1/4\) (all coordinates are bounded away from zero) or some coordinate in this subset is \(\ge1/(4j)\) and restricted to length m with the others fixed. More directly in **either** case \(m<1/4\) one may always use such a subset coordinate as the free slot, without choosing M. This costs at most \(4jm\) in its reciprocal measure. For each choice of paired slot and free slot the others cost \(\log^{j-2}(1/m)\). After multiplying by \(j(j-1)/j!\) and integrating \(dm/m\), this gives \(O(j2^j)\); on \(m\ge1/4\) the crude bound \(2^j(\log4)^j/j!\) suffices. The absolute series at \(2/5\) converges. Applying (2) to nonnegative partial sums and [R97k (5)](../lead/bulk.md) gives (3).

## 2. Integrate through the sharp onset before summing orders

Put \(A_j(w)=\int_{[0,w]}dA_j,\ G_j(w)=\int_{[0,w]}dG_j\), **cumulative** rather than density. A cumulative primitive of the sharp source on nonempty lists has Taylor series at zero
\[
 \sum_{j\ge1}\zeta^j G^{\rm step}_j(w)=
 1_{\{a_*>0\}}\frac{\sin\pi\zeta}{\pi}
       \int_0^{a_*}
       \frac{\gamma a^\zeta\,da}{(1+a)(\gamma-1-a)},
 \qquad a_*=\gamma-1-\gamma e^{-w}.                                  \tag{4}
\]
In fact integrate L12 (8) at \(s=u_0(1-e^{-v})\) from \(v=0\) to w, with \(a=s/r-1\). Its almost-everywhere step formula suffices for **each** fixed r: rescaling by s makes the statement a.e. in the single ratio \(r/s\); as v varies the map to that ratio has nonzero derivative in the interior. The value at the onset itself does not affect a primitive. For \(\gamma=1\) the expression is zero. Otherwise subtract the rational factor at 0 and use the removable pole at \(-1\) as in L12 §4. This gives a continuation through \(|\zeta|\le7/5\), bounded there by
\[
 C(1+w+1_{\{a_*>0\}}a_*^{-2/5}).
\]
The last term is integrable near its only onset (derivative \(\gamma-1\ge1/2\)); for \(w\ge 3\) it is bounded. At \(\zeta=1\) (4) vanishes. The smooth source primitive has bound \(O(1+w)\) on the same disk, by L12's affine subtraction in (8), and at 1 gives \(-8r u_0 w\). Together with the atom at 0 this yields
\[
 G_*(w)=\sum_{j\ge0}G_j(w)=1-4r^2-8r u_0 w,\qquad
 A_*=G_*-A_* *\kappa,\quad
 \kappa(v)=\min(16(1-e^{-v}),4).
                                                                    \tag{5}
\]
Here \(A_*=\sum_{j\ge0}A_j\). To justify all summations, Cauchy at radius \(7/5\) followed by (2) on primitives and R97k (5) gives, at \(\rho_0=4/3\),
\[
  \int_0^\infty e^{-13v/2}\sum_j\rho_0^j(|A_j(v)|+|G_j(v)|)\,dv\ll1 .
\]
At **every** \(w\ge3\), the same sum without the integral is \(O(e^{13w/2})\): apply the displayed Cauchy bound directly for G and then (2) with
\(\sup_v\sum_{j>0}\rho_0^j\kappa_j(v)<\infty\).
For this last estimate, \(1-e^{-v}\le1/4\) leaves only the first order. Otherwise use the same Fourier estimate as R97k (11), with tent radius \(1/4\) and eliminated-slot factor at most 4; it is uniform for total \(\ge1/4\) up to 1. Thus (5) holds in the weighted space and pointwise at the needed endpoint, using the continuous representative of the convolution.

Write \(D=-2r u_0\) (a constant function), \(J=4-\kappa\). The equation for \(A_*-D\) has forcing
\[
                 1-4r^2-D + D\int_0^w J(v)\,dv.
\]
Its derivative is compactly supported and uniformly bounded. The contraction of L12 (10) gives \(\int_0^\infty e^{w/2}|A_*(w)-D|\,dw\ll1\). The same bound holds with the derivative inside by differentiating the equation, since \(\kappa'\) has compact support. Consequently \(|A_*(W)-D|\ll e^{-W/2}\). The truncation at \(m_0\) adds
\(O((4/3)^{-m_0} e^{13W/2})=O(e^{-T/640})\).
The empty-list term \(1-4r^2\) is present in (5) but gives **no constant limit at infinity**. Omitting its descendants instead of taking their signed sum would be incorrect.

## 3. Restore the actual rows in total variation

Take any multipliers \(|\zeta_q|\le1\) at this X. At fixed k,T the slack in the displayed window is at least \(r_*e^{-W}>0\), and all q are among L12's selected primes. Apply L12 §§1–2 through (3) with this restriction and these multipliers. All arithmetic errors were absolute at the d or t index, so are \(o_X(1)\) uniformly in the multipliers. In particular replacing low cofactor terms by **full** \(G_t\) is not free; its missing orders are bounded just below.

For the full square, reciprocal convergence in the E coordinates gives
\[
 \sum_q\left|\sum_{\substack{E:\,qE\ {\rm in\ window}}}
                 a_{qE}(X)G_{qE}
      -\frac{4}{(q-1)u_0}\sum_{j\le m_0} A_j(W)\right|=o_X(1).           \tag{6}
\]
The inner E ranges over squarefree core factors coprime to U and q. To check the norm in (6), remove tiny t-primes at aggregate cost tending to zero by L12 §2; equivalently on the limiting side one can use the compact exhaustion there after integrating also in q. On the remaining compact sets all jumps are on finitely many subset-sum hyperplanes \(y_S=r\) or the cutoff \(\sum y_i=u_0(1-e^{-W})\). Their nonzero normals in the E coordinates are uniform in r, so reciprocal-prime convergence is uniform in each q by partition into fixed small boxes, with uniformly small boundary volume. Off the jumps all other functions are uniformly continuous, and the omitted prime factors \((p-1)/(p-2)\), \(p/(p-1)\) tend to 1. The atom \(j=0\) has no such moving jump. To justify the limiting-side exhaustion even for discrete q, in the rescaling of §1 the small coordinate cutoff becomes at most \(\epsilon/r_*\); the same paired-coordinate argument, also on any sublist in (4) of L12, gives a uniform tail tending to zero. Explicitly the terms with a step jump and a small minimum m use a subset-coordinate \(\ge1/(4j)\) in a strip of length m unless the minimum belongs to a later square; in that square the gain is \(O_{k,T}(m)\) by tent pairing. Smooth terms have the same gain. All j are fixed here. No distribution of q with prescribed signs was assumed. The numerator \(4/u_0\) comes from \(4/u\) in the model times \(ds=u\,dw\), matching precisely the rescaling of the primitives in §1.

The actual cost of missing cofactor orders \(l\ge k+1-j\) uses L12 §5's two-root bound with q as the free prime. After inserting its reciprocal factor as in that proof, retain r as outer variable; relative coordinates use \(s=\sum y_i=u_0-u\) with \(ds=u\,dw\) and the cofactor slice total \(1/2+r-s\ge.48\). At \(\rho=1+\eta/4\), the cofactor bound \(O(u^{-\rho})\) is uniform by Hölder between \(\rho=1,4/3\) (R97k (4),(11), or the same two-tent proof), and the constant in the true two-root bound is absolute since \(v_q\ge.48\). Hence the summed absolute limsup loss is
\[
 \begin{split}
 &\ll \rho^{-k}\int_{r_*}^R\frac{dr}{1/2-r}
       \int_{[0,W]}\frac{u^{1-\rho}}{u_0}
                    \sum_{j\le m_0}\rho^j\,dE_j(w)\\
 &\ll k\rho^{-k} r_*^{1-\rho}(5\rho/2)^{m_0}e^{(13/2+\rho-1)W}
 \ll k e^{-.08T}.
 \end{split}
\]
The first line includes the atom. Use (3) and \(\int_{r_*}^Rr^{-\rho}dr\le k r_*^{1-\rho}\). Indeed \(\log\rho\ge\eta/4-\eta^2/32\), so the combined exponent per T is at most
\(-7/32+\log(25/8)/10+(27/4)/320<-.08\).
Finally insert §2 in (6) and sum \(\sum_q((q-1)u_0)^{-1}=O(k)\) in limsup by Mertens. Since \(4D/u_0=-8r\), this proves (1).

**Do not add this to the absolute-window price.** To compare directly take \(T=k/2\), so \(m_0=\lfloor k/20\rfloor,\ W=k/640\). This front includes all q in the L12 window, but a different family of additional factors. The signed *difference* between L12 and this front tends to \(2/\gamma\). The labels at the outer end must be counted together with their available depths: the width alone does not price the moving edge. In particular the two negative limiting numbers here are not two independent savings.
