# ZD · A nonreal pair in a disk

Take \(2.85\le t\le2.9,\ 11.25\le j\le12\). Six real numbers \(B,u,v,d,e,h\ge0\) satisfy
\[
 B+u+v\ge t,\qquad v+e+h\le1,\qquad u+v+d+2e+h\le j .
\]
For which \(R\ge0\) can \(p(x)=B+2ux+(d+2v)x^2+2ex^3+hx^4\) have a nonreal root of modulus at most R? For each such radius find the infimum of B and decide if it is attained. Repeat with the root condition loosened to allow a multiple real root as well. Degree less than four is permitted.

## Answer and exact proof

The full parameter proof is local in [R77s §§1–4](../../round77/sieve/zero-disk.md). Use \(g=1\) there; this is a finite problem, **not** an application of any prime distribution conjecture. In particular do not require nonzero leading coefficient. In the notation
\[
 a=t-1,\quad b=j+2-t,\quad r_*=\frac{a}{a+b},\quad B_*=\frac{a^2}{t+j},
 \quad H_0(r)=\frac{r(t-r^2)}{1+r},
\]
let \(R_0\) be the unique root of \(H_0(R_0)=B_*\) in \((1.5,1.6)\).

* For \(R\le r_*\) the nonreal pair is impossible. For \(r_*<R\le R_0\), the answer is \(B_*\), not attained.
* For \(R_0<R<\sqrt{t}\), the answer is \(\max\{H_0(R),K(R)\}\). Here \(x=K(R)\in(0,t-R^2)\) uniquely solves
\[
 t-x+x/R^2+2+4R^2(t-x-R^2)/x=j.
\]
Attainment occurs exactly when \(K(R)>H_0(R)\). To see why an extra bound may occur, plug \(H_0(R)\) into the left side: it rises to \(t+2+4\sqrt t\). For \(t=2.9\) this exceeds \(j=11.25\) but not \(j=12\). Thus neither dropping the last constraint nor asserting it always becomes active is correct.
* For \(R\ge\sqrt t\), zero is attained.
* If repeated real roots count, \(R=r_*\) becomes feasible with answer \(B_*\), and every feasible infimum is a minimum.

To transfer back to the arithmetic scales divide **all six entries and all three bounds** by \(g=.316254\), applying the finite result at \(t/g,j/g\) with the original R76 constants. Multiply the answer for B back by g. The radius does not change. The resulting sufficient conditions concern zeros of the **actual** generating polynomial, not the extremizing arrays.

## A sign check worth keeping

The quadratic model \(v=1,\ d=j-t+B,\ e=h=0,\ u=t-1-B\) satisfies all constraints for \(0<B<t-1\). Its discriminant divided by four is \((t+j)(B_*-B)\). At \(B=B_*\) it touches the axis at \(-r_*\); below the value it has two real negative roots, above it has a conjugate pair. This is an exact failure of inferring a nonreal pair from two nearly coincident zeros. The real zero at \(B=0\) is simple because \(u\ge t-1\).

Reproduce the checks with [zd_check.py](zd_check.py) and [zero_disk.py](../../round77/sieve/zero_disk.py). Neither enumerator is used as a proof of a continuum extremum.
