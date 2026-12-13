# R77s · What a collision of two zeros buys, with sharp radii

**Scope.** A finite theorem with a conditional application to the actual gap 2. No occurrence of the required root pattern in the arithmetic sample is proved. The optimization is exact for the three specified bounds alone, *not* a claim that every optimizing array can arise from primes.

## 1. Inputs and one phase

Use the dyad, symmetric bilinear form (no conjugation), cutoff \(Y=1_{P^->X^{.265}}\), and the three arithmetic inputs of [R76 §1](../../round76/lead/signed.md). Thus \(Y=P+F+G\) on both ends, classified by \(\Omega=1,2,3\) including repeated factors. In the symmetric table with these row/column labels write
\[
 \begin{pmatrix}B&u&v\\u&d&e\\v&e&h\end{pmatrix}\ge0
 \quad\text{entrywise},\qquad
 T=B+u+v\ge t,\quad U=v+e+h\le g,\quad J=u+v+d+2e+h\le j.                 \tag{1}
\]
For the arithmetic application \(t=.91644309296,\ g=.316254,\ j=3.570733\) work for all sufficiently large \(X\). In particular \(B=[P,P]\) is the true log-free twin count divided by \(H=\mathfrak S_2 X/\log^2 X\). The family of identical weights \(f_z(n)=Y(n)z^{\Omega(n)}\) gives the polynomial
\[
 p(z)=[f_z,f_z]/z^2=B+2uz+(d+2v)z^2+2ez^3+hz^4
\]
continued at zero. **Remove the forced double factor first.** For \(z=\rho e^{i\theta},\ 0<\theta<\pi,\ c=-\cos\theta\), direct rotation gives
\[
 I=\frac{\Im(e^{-4i\theta}[f_z,f_z])}{2\rho^3\sin\theta}
 =cB/\rho-u+\rho^2 e-c\rho^3h
 \le(1+c/\rho)B-a-(1-\rho^2)e-(1+c\rho^3)h,\qquad a=t-g.                \tag{2}
\]
Here \(u=T-B-U+e+h\). Even the **one-sided** unproved condition \(\limsup_X I\ge0\) at \(z=-.64+.48i\) gives \(\limsup B\ge a/2>.30009\). For \(c\le-\rho,\ 0<\rho\le1\), (2) instead excludes every nonreal zero (the disk of diameter \([0,1]\)). At a nonzero *repeated* real root the right-hand identity for \(I\) remains zero by taking the angular limit: both the polynomial and its derivative vanish. This is not so at a general simple real root.

## 2. Finite theorem

Allow any closed bounds (1) with \(g>0,\ 2.85\le t/g\le2.9,\ 11.25\le j/g\le12\). Define
\[
 b=j+2g-t,\quad r_*=\frac{a}{a+b},\quad B_*=\frac{a^2}{t+j},\quad
 R_\infty=\sqrt{t/g},\qquad H_0(r)=\frac{r(t-gr^2)}{1+r}.
\]
Write \(R_0\) for the unique root \(H_0(r)=B_*\) on \([1,R_\infty]\): \(H_0\) decreases there, \(H_0(1.5)\ge.36g\), \(H_0(1.6)<.21g,\ .229g<B_*<.29g\). For \(R_0<r<R_\infty\), let \(K(r)\) be the unique \(x\in(0,t-gr^2)\) with
\[
 M(r,x)=t-x+x/r^2+2g+4r^2g(t-x-gr^2)/x=j.                              \tag{3}
\]
This decreases strictly in \(x\), from infinity to at most \(t+2g\).

Among all tables in (1) for which \(p\) has a **nonreal** zero of modulus at most \(R\), the infimum of \(B\) is
\[
\begin{array}{c|c}
 0\le R\le r_* &\text{infeasible}\\
 r_*< R\le R_0 & B_*\\
 R_0< R<R_\infty & \max(H_0(R),K(R))\\
 R\ge R_\infty & 0 .
\end{array}                                                            \tag{4}
\]
The infimum is attained only in the last row and when \(K>H_0\) in the third. If repeated real roots are allowed as well, the endpoint \(R=r_*\) joins the second row and all feasible infima are attained. Repeated means at least twice; a pair of distinct real roots is not a repeated root. The same statements concern either half-plane since all coefficients are real.

## 3. Small zeros

There are no positive real zeros by (1); if \(B=0\) then zero is simple since \(u\ge a\). For a nonreal zero \(z\) of modulus \(r\le r_*\le1/6\), take the imaginary part divided by \(\Im z\). For a repeated real zero use the derivative. Since \(|\Im z^k/\Im z|\le k r^{k-1}\),
\[
 a-B\le u\le r(d+2v+2e+h)\le r(b+B),
\]
where \(d+2v+2e+h=J-T+B+2v\). Subtracting \(\Re z\) times the same divided difference from the real equation gives
\[
 B=r^2\{d+2v+4e\Re z+(4(\Re z)^2-r^2)h\}\le r^2(b+B).
\]
The two bounds require \((a-rb)/(1+r)\le B\le br^2/(1-r^2)\), hence \(r\ge r_*\). At equality \(B=B_*\), and (2) forces \(c=1\); this excludes a nonreal root. For \(r_*<r\le1\), (2) directly gives \(B\ge ar/(1+r)>B_*\).

Sharpness from the right: \(v=g,\ e=h=0,\ u=a-B,\ d=j-t+B\) gives
\(p=B+2(a-B)z+(b+B)z^2\). At \(B=B_*\) it has the repeated zero \(-r_*\); for \(B=B_*+\epsilon\) its conjugate zeros have modulus tending to \(r_*\) as \(\epsilon\downarrow0\).

A useful sign check: if \(0\le B<B_*\) then
\[
 p(-r_*)\le B(1+r_*)^2-2ar_*+br_*^2<0.
\]
On \([-r_*,0]\), \(p'(x)\ge 2(a-B)-2r_*(b+B)>0\). Thus there is exactly one zero there, possibly zero itself. This does not assert a second real zero in any specified annulus.

## 4. Outer zeros and the cost of the last row

For \(1\le r<R_\infty\), factor out the conjugate pair (or the repeated real root):
\[
 p=(z^2+2crz+r^2)(hz^2+wz+B/r^2).
\]
Then \(w=2e-2crh,\ u=r^2e-cr^3h+cB/r,\ d+2v=(1-4c^2)r^2h+4cre+B/r^2\).
For \(c\ge0\), \(T\le B+cB/r+r^2g\). For \(c<0\), set \(x=-cr\). If \(x\le1\), \(u\le r^2(e+h)\); if \(x>1\), nonnegativity gives \(B/r^2\ge(4x^2-r^2)h\), and \(x(4x^2-r^2)\ge r^2(x-1)\) since \(r\le2\). Again \(u\le r^2(e+h)\). Consequently \(T\le B+r^2g\) in the latter cases. Thus always \(B\ge H_0(r)\), with equality only for \(c=1\). This proves the claimed bounds through \(R_0\).

For \(r>R_0\), it is enough to consider \(0<B\le B_*\) and \(B<t-gr^2\) (the bounds below are strictly smaller than both). In particular \(c>0\). Write
\[
 c_0=r(t-B-gr^2)/B\le c,\qquad v_0(c)=(B+cB/r+r^2g-t)/(r^2-1).
\]
We have \(v\le v_0\) by the formula for \(T\) and \(e+h\le g-v\). Eliminating \(e\) in \(J\) gives exactly
\[
 J=T-B+B/r^2+(4c/r+2/r^2)(T-B-cB/r)
    -(2+4c/r+2/r^2)v+(r^2+1+2cr)h.
\]
Use \(T\ge t,\ v\le v_0,\ h\ge0\). The resulting lower bound is
\(t-B+B/r^2+(4cr+2)g-(4cr+4)v_0\), increasing in \(c\) on \([c_0,1]\): its derivative is
\(4r(g-v_0)-4(c+1/r)B/(r^2-1)>0\), since \(r>1.5,\ B<.29g,\ v_0\le (1+1/r)B/(r^2-1)<.39g\). Taking \(c=c_0\) gives (3), so \(B\ge K(r)\). Both lower bounds decrease strictly with \(r\): for (3) use
\(\partial_r M=-2x/r^3+8rg(t-x-2gr^2)/x<0\). Also \(K(r)<B_*\) since already at \(r=R_0\),
\[
 M(R_0,B_*)=t-B_*+B_*/R_0^2+2g+4R_0g.
\]
This is strictly below \(j\) because
\(t/g\le2.9,\ R_0<1.6,\ (1-1/R_0^2)B_*/g>(5/9)\cdot.229\) and \(j/g\ge11.25\).

All these bounds are feasible in the claimed sense. For \(r=R>R_0,\ r<R_\infty\), choose any \(B\) between \(\max(H_0(r),K(r))\) and \(t-gr^2\), including the lower endpoint, and put
\[
 c=c_0,\quad v=h=0,\quad e=g,\quad u=t-B,\quad d=4crg+B/r^2.
\]
The polynomial factors as above with \(w=2g\); \(J=M(r,B)\le j\). The pair is nonreal exactly if \(B>H_0(r)\). This also proves the stated attainment claims. At \(R_\infty\), \(B=v=d=h=0,\ u=t,\ e=g\) gives \(2z(t+gz^2)\), completing (4). In particular one cannot raise the outer zero-free radius in the zero-\(B\) limit from (1) alone.

## 5. Application and robust version

For the actual inputs the rational checks in [zero_disk.py](zero_disk.py) give
\[
 .15440985343<r_*<.15440985344,\quad .08027920898<B_*<.08027920899,\quad
 1.57571091713<R_0<1.57571091714,\quad
 1.70229466312<R_\infty<1.70229466313.
\]
In the third regime \(K\) first takes over near \(1.62341194555\): \(M(r,H_0(r))=t+2g+4rg-(1-1/r^2)H_0(r)\) increases strictly there (in fact on \([R_0,R_\infty)\), since \(4g-2H_0(r)/r^3>0\)).

Two useful consequences that do **not** require an exact zero.

* If \(B_X\to0\), then nonreal or repeated zeros must have lower limiting modulus at least \(R_\infty\) along every subsequence on which they exist.
* If along unbounded \(X\) two zeros counted with multiplicity approach one another inside \(|z|\le R_0+o(1)\), then \(\liminf B_X\ge B_*\) **along that subsequence**. This also follows from the weaker-to-check hypothesis that some \(z_X\) in the same disk has \(|p_X(z_X)|+|p_X'(z_X)|\to0\). Indeed on any contrary subsequence with \(B_X\le B_*-\epsilon\), all coefficients are bounded by (1); pass to a limit table and a limit point. The polynomial cannot vanish identically since \(T\ge t\); the limit root is repeated by continuity or divided differences, contradicting (4).

A concrete OPEN target is
\[
 \liminf_{X\to\infty}\min_{-6/5\le x\le-1}
      (|p_X(x)|+|p'_X(x)|)=0.                                          \tag{5}
\]
The hypothesis would imply a positive-density subsequence of twin primes, not a full dyadic asymptotic. It is suggested solely by the independent mass model \(p=(1+m_2x+m_3x^2)^2\) with \(m_2=\log(.735/.265)\), \(m_3\) about .0975; its first root lies in the test interval. That model is **not** an input. On this interval the weights need not be globally one-bounded; they are bounded on the two dyads since \(\Omega\le3\) on the support. A single negative value of \(p\), or a critical point alone, is not (5). Replacing the cutoff by .2 introduces a fourth layer and requires a different polynomial. No zero or stationary point required in (5) is established here.
