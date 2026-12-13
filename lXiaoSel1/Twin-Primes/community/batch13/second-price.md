# SQ. The entire square-cost curve of the four directed capacities

**A separate finite extremal problem.** For \(u_i\in[0,1]\), indices read modulo four, let \(0\le z_i\le u_i(1-u_{i+1})\). Write
\[
                  S=\sum_i z_i,\qquad Q=\sum_i z_i^2 .
\]
Find the least Q for each possible S and the least \(\mathbb E Q\) for prescribed \(\mathbb E S\) on arbitrary finite probability spaces. In particular find the largest C such that
\[
                        Q\ge\tfrac14+C(S-1) .                           \tag{1}
\]
The conjectured contact point for (1) and an independent subdivision approach came from the repository lane, R46. Below is an analytic solution for the full curve, using no subdivision certificate. The random-sum answer remains sharp if all four individual means are required to be equal.

## 1. Every feasible vector admits exact capacities

First assume each \(u_i<1\). Starting at \(v^{(0)}=0\), iterate
\[
                    v_i^{(k+1)}=z_i/(1-v_{i+1}^{(k)}).
\]
The update is coordinatewise nondecreasing, maps the box \([0,u]\) into itself, and is continuous there. The increasing sequence has a limit v with \(z_i=v_i(1-v_{i+1})\). For arbitrary u first replace each \(u_i\) by \(\epsilon+(1-2\epsilon)u_i\) for \(0<\epsilon<1/2\), and replace \(z_i\) by its minimum with the new capacity. Let \(\epsilon\downarrow0\), extracting a convergent subsequence of the realizing vectors v. This proves the assertion, including all zero cases.

Hence assume \(z_i=u_i(1-u_{i+1})\). If \(x=(u_1+u_3)/2,\ y=(u_2+u_4)/2\), then \(S=2(x+y-2xy)\in[0,2]\). For \(0\le S\le1\) the sharp answer is \(F(S)=S^2/4\): take all \(u_i\) equal with \(u_i(1-u_i)=S/4\).

## 2. Exact minimum for \(S=1+t^2\), \(0<t\le1\)

Put
\[
 R_t=\min\{(1-t)^2,\ \max(0,4t-1-t^2)\}.
\]
The answer is
\[
        4 F(1+t^2)=(1+t^2)^2+4t^2+2(1+t^2-4t)R_t+R_t^2 .              \tag{2}
\]
Indeed, after rotating once if necessary write
\[
  u_1,u_3=(1+a\pm r)/2,\qquad u_2,u_4=(1-b\pm s)/2,\quad
  a,b>0,\quad ab=t^2,\quad |r|\le1-a,\quad |s|\le1-b ,
\]
with the first sign for the first subscript. This is possible since \(S-1=(2x-1)(1-2y)>0\). Set \(p=ab,\ \sigma=a+b,\ R=|rs|,\ \chi=\sqrt{(1-p)^2+\sigma^2}\). Expansion gives
\[
\begin{split}
 4Q&=(1+p)^2+\sigma^2+(1+b^2)r^2+(1+a^2)s^2-4\sigma rs+r^2s^2\\
   &\ge (1+p)^2+\sigma^2+2(\chi-2\sigma)R+R^2,\qquad 0\le R\le1+p-\sigma ,
\end{split}
\]
using \((1+a^2)(1+b^2)=\chi^2\). Minimize this relaxed expression over R. Its minimizer is \(2\sigma-\chi\) clipped to the displayed interval.

For fixed p the resulting minimum is nondecreasing in \(\sigma\in[2\sqrt p,1+p]\). At the lower clip its derivative is \(2\sigma\). At an interior minimum it is
\[
         2\sigma-2(2\sigma-\chi)(2-\sigma/\chi)
                     =4(\chi-\sigma)^2/\chi\ge0 .
\]
At the upper clip the partial derivative at fixed R is no smaller, since R is smaller than the unconstrained minimizer; the additional derivative from the moving endpoint is nonnegative because both the derivative in R and the derivative of the endpoint are nonpositive. These continuous branches have only finitely many junctions (the unconstrained minimizer increases and the upper endpoint decreases). For \(p=1\) the interval is a point.

Thus it suffices to take \(\sigma=2t\), attained at \(a=b=t\). Taking \(r=s=\sqrt{R_t}\) realizes the optimizing R and makes all inequalities equalities. This proves (2) and feasibility on the full range. In particular reducing the problem to symmetric axis **means** is legitimate, but setting the within-axis deviations both to zero would lose part of the curve.

## 3. Sharp line and random means

Set \(t_-=2-\sqrt3,\ t_+=(3-\sqrt5)/2\). The ratio \((F(1+t^2)-1/4)/t^2\) equals respectively
\[
    \frac{6+t^2}{4},\qquad
    2t-3+\frac2t-\frac1{4t^2},\qquad
    2+\frac{(1-t)^4-1/4}{t^2}                                      \tag{3}
\]
on the three successive intervals cut by \(t_-,t_+\). In the middle interval the derivative has the sign of \(4t^3-4t+1\), decreasing throughout, so its minimum is at an endpoint. The first ratio is at least \(3/2\); the last attains its minimum at the unique solution
\[
                (1+t_*)(1-t_*)^3=1/4,\qquad .44<t_*<.45 ,
\]
since its derivative equals \(2(1/4-(1+t)(1-t)^3)/t^3\). This minimum is at most its value \(5/4\) at \(t=1/2\). Hence the best C in (1) is
\[
                 C_*=2+\frac{(1-t_*)^4-1/4}{t_*^2}=1.21657\ldots .
\]
For \(S<1\) the slope \((F(S)-1/4)/(S-1)=(S+1)/4\le1/2\) does not obstruct the lower bound. At contact the vector z is a rotation of \((t_*,(1-t_*)^2,t_*,0)\).

Finally let \(S_*=1+t_*^2\). For a prescribed mean \(s_0=\mathbb E S\) the sharp lower envelope for \(\mathbb E Q\) is
\[
  \begin{cases}
      F(s_0),&0\le s_0\le1\ \text{or}\ S_*\le s_0\le2,\\
      1/4+C_*(s_0-1),&1\le s_0\le S_* .
  \end{cases}
\]
Indeed the displayed function lies below F and is convex: at 1 its left slope is \(1/2<C_*\), at \(S_*\) the line is tangent, and beyond that point the derivative of \(F(1+t^2)=2t^2+(1-t)^4\) **with respect to S** is \(2-2(1-t)^3/t\), increasing. Jensen proves the bound and mixing extremizers of totals 1 and \(S_*\) proves sharpness on the linear part. Uniform cyclic rotation makes all four individual means equal without changing either objective.

The role differs from [CC](finite-interfaces.md): CC charges every edge falling below a fixed demand, whereas SQ bounds a second moment when only the combined mean is retained. A pointwise lower bound on each edge must not be inferred from (1).
