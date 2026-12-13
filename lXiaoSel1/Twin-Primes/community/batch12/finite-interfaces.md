# RV. The least colour fluctuation under four capacities

**Finite problem.** On any finite probability space allow random \(x,y,z,w\in[0,1]\) and \(A,B\ge0\) satisfying pointwise
\[
           A\le(xz+yw)/2,\qquad
           B\le((1-x)(1-w)+(1-y)(1-z))/2.                         \tag{1}
\]
For each \(s\in[0,1]\) determine the minimum of \(\mathbb E(A-B)^2\) subject to \(\mathbb E(A+B)=s\), allowing arbitrary choices of the space and its probabilities. Does imposing \(A+B=s\) pointwise change the answer? Prove the same sharp bounds under the additional requirement \(\mathbb E A=\mathbb E B\). The notation \(\mathbb E(A-B)^2\) here means the expectation **of the square**.

## 1. Pointwise boundary

Write \(S=A+B\). Define
\[
  t_0=2-\sqrt3,\quad s_0=(1+t_0^2)/2=4-2\sqrt3,\qquad
  F(s)=
  \begin{cases}
   0&0\le s\le s_0,\\
   (4t-t^2-1)^2/4,\quad t=\sqrt{2s-1}&s_0<s\le1 .
  \end{cases}
\]
The exact pointwise minimum is \(F(S)\).

To see this put \(u=(x+y)/2,\ v=(z+w)/2,\ d=(x-y)/2,\ e=(z-w)/2\). The bounds in (1) are \(uv+de\) and \((1-u)(1-v)-de\). Let \(r=|u+v-1|\). Then \(S\le uv+(1-u)(1-v)\le(1+r^2)/2\). If \(u+v\ge1\), the constraints on the four proportions imply \(|d|\le1-u,\ |e|\le1-v\), so
\(B\le2(1-u)(1-v)\le(1-r)^2/2\). For \(u+v\le1\) the same bound applies to A by \(|d|\le u,\ |e|\le v\). Thus for \(S>1/2\) we have \(r\ge\sqrt{2S-1}=t\) and
\[
                    |A-B|\ge\max(0,S-(1-t)^2).
\]
This gives F, including the zero region.

For equality when \(S\ge s_0\) take \((x,y,z,w)=(1,t,t,1)\), \(A=t,\ B=(1-t)^2/2\). For smaller S take \(t=t_0\) in the four proportions, then \(A=B=S/2\). To exchange the colours use
\[
         (x,y,z,w;A,B)\longmapsto(1-x,1-y,1-w,1-z;B,A).
\]
Randomizing equally between the original and exchanged data ensures \(\mathbb E A=\mathbb E B\) at no cost even if the sum is required to be constant.

## 2. Random sums

Let \(t_*\) be the unique root in \((1/2,13/25)\) of
\(t^3-2t^2-7t+4=0\), and \(s_*=(1+t_*^2)/2\). The answer with a prescribed **mean** s is
\[
 \Phi(s)=
 \begin{cases}
  F(s)&s\le s_*,\\
  F(s_*)+(s-s_*)\dfrac{1-F(s_*)}{1-s_*}&s\ge s_* .
 \end{cases}                                                       \tag{2}
\]
In particular forcing a constant sum is strictly worse for \(s_*<s<1\).

Here is a verification of the convex part; the cubic decreases on \([0,1]\) and changes sign between the indicated endpoints. On the positive branch,
\[
 F'(s)=t^2-6t+9-2/t,\qquad F''(s)=2-6/t+2/t^3 .
\]
The first derivative vanishes at the junction with the zero branch. The second derivative has the sign of \(t^3-3t^2+1\), decreasing from positive to negative with its unique root above \(13/25\). The tangent-through-endpoint equation is
\[
 4t\{1-F(s)-(1-s)F'(s)\}=(1-t)^2(t^3-2t^2-7t+4).
\]
Thus the line in (2) is tangent and lies strictly below F between \(s_*\) and the inflection point. On the rest of the interval F minus the line is concave and is zero at 1, hence strictly positive in the interior there too. Consequently \(\Phi\) is nondecreasing, convex and below F everywhere. Jensen gives the lower bound. Mixing the equality cases for \(s_*\) and 1 gives equality on the linear segment, and §1 handles the rest. Symmetrize if desired. Only a finite probability space was needed.

## 3. Bounds needed for the arithmetic comparison

At \(s=3/5\), \(t=1/\sqrt5<t_*\) and
\[
        \Phi(3/5)=\frac{(4/\sqrt5-6/5)^2}4,\qquad
        (10/3)^2\Phi(3/5)=4(2\sqrt5/3-1)^2>.96319.                  \tag{3}
\]
For \(s\ge .5997\), monotonicity and direct substitution give \((10/3)^2\Phi(s)>.956\). Use \( .445<t=\sqrt{.1994}<.447\) and sharpen the lower endpoint to .44654 by squaring, or see [rv_check.py](rv_check.py) for rational intervals. If actual A and B exceed the bounds (1) by at most a common \(\xi\ge0\), apply the result to \((A-\xi)_+,(B-\xi)_+\): the sum decreases by at most \(2\xi\), and the absolute difference never increases. One does **not** need equality of the two means for the lower bound.

To use the equally weighted two rectangles of each sign, the two sub-counts may also have to be equal in expectation **within** each sign. This does not change the extremum: in every equality example allocate A in proportion to its two capacities and similarly for B (both zero at zero capacity). Average also with simultaneous exchanges \(x\leftrightarrow y,\ z\leftrightarrow w\). Both pairs of sub-counts are interchanged without changing A or B. Thus merely knowing the four individual first moments at the symmetric point does not beat (3). No arithmetic realization by primes is asserted.
