# R92s.4 · One exception set for all six legs inside a translated class

Use [R91b chirp §§1–2](../../round91/lead/chirp.md), with the same notation: \(p\) an odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m,\ \xi\) primitive, \(c\ne0\),
\[
 \mathcal T=\sum_{i,j\in\Gamma}g_c(i-j)a_i b_j f_{Ai+Bj},
 \qquad g_c(i)=p^{-1/2}\sum_{v\in\Gamma}e_m(iv)e_p(c\xi^v).
\]
Use the counting unit ball on each vector; unitary Fourier signs \(+,-,-\) respectively. Write \(C=A+B\).

**Claim.** Given \(0<\epsilon\le .01\), put \(\lambda=\min(\epsilon/200,\delta/5)\) with \(\delta\) from [R91 sidon (1)](../../round91/lead/sidon.md). Put \(\kappa=\lambda/1000\). Fix any slope with
\(\max_{U=A,B,C}(U,m)\le p^\kappa\).
For any \(R\mid m,\ T=t_0+R\Gamma,\ |T|\ge p^\epsilon,\ (t_0,R)\le p^\kappa\), there is an exceptional set inside T of size
\(O_\epsilon(|T|p^{-\kappa/2})\).
For each remaining t, if any one of \(a,b,f,\widehat a,\widehat b,\widehat f\) is \(m^{-1/2}e_m(t x^2+l x)\), then
\[
                     |\mathcal T|\ll_\epsilon p^{1/4-\lambda/24}.        \tag{1}
\]
The exception is simultaneous in the six choices, every l, every nonzero c, and both free vectors. It is for one prescribed slope, not the union over a growing number of slopes. The point over R91b is a power saving **within each such class**, even when its size is far smaller than the old global allowance for exceptions. This includes all unit offsets. It does not give every individual curvature. All inputs below are paper results in this project.

## 1. A positive lifted moment estimate

Use \(M=Dm\), \(S_D(K,l)=\sum_{v\bmod M}e_M(Kv^2+lv)e_p(c\xi^v)\) and \(G_D(K,l)=\sum_{v\bmod M} e_M(Kv^2+lv)g_c(v)\). For
\[
  D\le 20p^{13\kappa},\quad B_0\mid m,\quad m/B_0\ge p^\epsilon,\quad
   (K_0,B_0)\le 10p^{6\kappa}
\]
we prove
\[
   \boxed{\quad
   \mathbb E_{K\bmod M:\ K\equiv K_0\ (B_0)}
             \sum_{l\bmod M}|S_D(K,l)|^6
                  \ll_\epsilon D^6p^{9/2-\lambda}.\quad}               \tag{2}
\]
The sixth moment is independent of c by translation. First partition into congruence classes modulo \(B_1=[D,B_0]\); in each one fix \(g=(D,2K)\), \(e=D/g\). Writing \(w=2K/g\bmod m\), w now runs uniformly over a class \(w_0+a\Gamma\), where
\[
 a=(2B_1/g,m),\quad n=m/a\ge m/(2D B_0)\ge p^{\epsilon/2},\qquad
 d=(w_0,a)\le2(K,B_1)\le 2D(K_0,B_0)\le p^{1/4-\epsilon/2}.
\]
Here and below estimates involving large p can absorb a fixed initial range.

Expand the moment at fixed K as in R91 §1, with four variables \(h_1,h_2,x,y\bmod M\), \(h_3=-h_1-h_2\). The l-sum supplies M. The common translate contributes
\(D(p1_{F=0}-1)\), where
\[
  F=(\xi^{h_1}-1)\xi^x+(\xi^{h_2}-1)\xi^y+\xi^{-h_1-h_2}-1 .
\]
All lifts of \(x,y\) above their old residues sum to zero unless \(D\mid 2Kh_1,2Kh_2\), since F does not change. In that case the lifts supply \(D^2\), and \(h_j=e v_j\), \(v_j\) modulo \(gm\). After factoring out e in the phase, each \(v_j\) need only be taken modulo m, giving \(g^2\). Precisely, with \(v=(v_1,v_2),\,h=e v\) and \(X_0=(-h_1,-h_1-h_2)\),
\[
  \sum_l|S_D(K,l)|^6
   =D^4g^2m\sum_{v,X=(x,y)\in\Gamma^2}
                (p1_{F=0}-1)e_m(w v\cdot (X-X_0)).                    \tag{3}
\]
The term from \(-1\) for each v is nonpositive by orthogonality. The increments with \(h_1h_2\) having a zero factor or \(h_1+h_2=0\) (in the sense that at least one of the three increments vanishes, not a zero-divisor test) contribute in absolute value at most \(O(p e^2m^2)\) inside the outer factor in (3): at most \(e^2\) all-zero pairs have \(m^2\) solutions, and \(O(em)\) single-zero pairs have m solutions each. This cost is \(O(D^6p^4)\).

For every other v, the solutions are the points of the log curve \(\mathcal P\) of [progressions (8)](progressions.md) with \(X-X_0=P-P_0,\ (P_0-P_1)^\perp=h=e v\). The notation and sign are as there; the identity for \(P-P_0\) does not require division by e. Average over K before taking absolute values.

* If \(n<p^{.51}\), [translate §3](translate.md) applies literally with the parameter \(\epsilon/2\) and the uniform class \(w=w_0+a t\), \(t\bmod n\). That argument uses only \((w_0/d,a/d)=1\), not that \(w_0\) or a are even. The averaged inner P-sum after division by \(\sqrt p\) is bounded by the maximum normalized Fourier coefficient in t of the Jacobi factor \(J_w(v)\); the extra factor \(e_m(-w v\cdot P_0)\) is a constant times a t-character. In summing this upper bound we may enlarge to **all** \(v\in\Gamma^2\). Equation (4) there and the preceding Jacobi errors give \(O_\epsilon(m^2\sqrt p\,p^{-\epsilon/200})\) for the whole sum before the factor p.
* If \(n\ge p^{.51}\), the t-average has modulus \(1_{v\cdot(P-P_0)=0\bmod n}\). Enlarge to the condition \(2h\cdot(P-P_0)=0\bmod n\), and count **all** \(h\in\Gamma^2\) once with exterior multiplicity at most \(e^2\). By [powers (1),(3)](../literature/powers.md) the sum of these counts is
\[
 \ll p^{5/2-\delta/5}+\frac{m^2}p\sum_{h\in\Gamma^2}
                   \frac{(2h_1,2h_2,n)}n
 \ll p^{5/2-\delta/5}+p^{3+o(1)}/n.
\]
Indeed the gcd sum without \(1/n\) is at most \(4m^2\sum_{r\mid n}1/r\) by expanding divisibility. We have **added back** the centering term here; we could not afford it at small n.

Multiplying by the exterior factors gives (2) in both cases, since \(g^2 e^2=D^2\). This addresses the mismatch of the two different increments v and h in a lifted class.

## 2. Simultaneous direct and inverse images

Choose the one lift of the slope in [chirp §2](../../round91/lead/chirp.md) once and for all. Its D satisfies \(D\le2p^{3\kappa}\), and \(ABC/D\) is a unit modulo m. On each of the six lines of that table the transformed curvature modulo M is K, with
\[
       K\bmod m = U t,\qquad  (U,m)\le p^{5\kappa}.
\]
Here U is a product of at most five slope factors times a unit, with a possible minus sign. This gives both \((K,R)\le p^{6\kappa}\) and fibres over any fixed K of size at most \(p^{5\kappa}\). Fix a choice of each lift in the table; even allowing all lifts to \(M\) the same preimage bound holds for fixed K. For the three \(S_D\) tests the t-image is contained in \(K\equiv Ut_0\bmod R\), a class of size \(D|T|\). By (2) and Markov the number of t giving any
\[
              |S_D(K,l)|>p^{3/4-\lambda/12}
\]
is \(O_\epsilon(|T|p^{5\kappa}D^7p^{-\lambda/2})\).

For the three \(G_D\) tests remove first \((t,m)>p^{2\kappa}\). This costs at most \(\tau(m)|T|p^{-\kappa}\): for each divisor \(r_0\mid m\), the fraction with \(r_0\mid t\) is zero or \((r_0,R)/r_0\), where in the latter case \((r_0,R)\mid t_0\). Hence
\[
 r=(2K,M)\le2D p^{7\kappa}\le4p^{10\kappa},\qquad N=M/r>1 .
\]
Fix r and put \(R'=R/(R,r)\); then \(R'\mid N\). The integer \(s=2K/r\) is a unit modulo N, and its class modulo \(R'\) is fixed on this r-piece: for two representatives the difference of the doubled K's is divisible by both r and R. Its inverse \(s'\bmod N\) therefore has fixed residue modulo \(R'\). Formula (4) of R91b yields
\[
 |G_D(K,l)|\le (rD)^{-1/2}\max_j |S_{D'}(K',j)|,\qquad
 D'=2rD,\quad K'=-s(s')^2D^2 .
\]
There is no inversion of a nonunit. In particular \(K'\equiv-D^2s'\bmod N\), so the whole r-piece lies in **one** residue class modulo \(R'\) with gcd at most \(D^2\), eligible for (2). Its full class in modulus \(D'm\) has size
\(D'(R,r)|T|\le D'r|T|\).
Over a fixed output \(K'\) in this piece there are at most \(2D^2 p^{5\kappa}\) original t values: the residue of \(D^2s'\) allows at most \(D^2\) choices of \(s'\bmod N\), each determining \(2K\bmod M\) and thus at most two K. This counting does not require a special choice of inverse lift.

Apply (2) with \(D'\le16p^{13\kappa}\) before taking the union over \(r\mid M\). The number of t for which any inverse test exceeds \(p^{3/4-\lambda/12}\), beyond the preliminary gcd exception, is
\[
 \ll_\epsilon \tau(M)\,|T|\, p^{(6+5+7\cdot13+10)\kappa-\lambda/2}
       \ll_\epsilon |T|p^{-\kappa}.
\]
The direct tests cost less. This exceptional count is taken inside the original T, not relative to the ambient group. Union over the six lines, then use the \(2p^\kappa\) graph degree with the factors \(1/(D\sqrt p)\) or \(1/(D\sqrt m)\) of R91b §2. This proves (1), since \(\lambda/12-\kappa>\lambda/24\).

Thus dense signed matching tests in one such curvature class can use the same free-leg and convex clipping interfaces as R91b §3, with the new exponents. This does not bound a prescribed exceptional curvature, the unweighted dense remainder, or the actual fixed-gap prime count.

Finite checks: [legs_check.py](legs_check.py) verifies (3), the two sorts of conditional class images, and the inverse multiplicities in splitting fields and integer residue groups; no asymptotic bound follows from them.
