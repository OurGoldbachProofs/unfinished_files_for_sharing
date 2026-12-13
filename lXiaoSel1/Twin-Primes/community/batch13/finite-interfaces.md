# CC. Four directed capacities with a common cutoff

For \(0\le t\le1\) and \(u_1,\ldots,u_4\in[0,1]\), put \(u_5=u_1\) and \(c_i=u_i(1-u_{i+1})\). Find
\[
               M(t)=\max_u\sum_{i=1}^4\min(t,c_i).
\]
Give an extremizer for every t and decide whether equal variables or just zero-one variables suffice. Equivalently, if each edge demands t, the least combined shortage is \(4t-M(t)\). This is a sum of individual shortages, not the shortage after summing uncapped capacities.

## 1. Answer

With \(t_+=(3-\sqrt5)/2\), the sharp answer is
\[
 M(t)=
 \begin{cases}
   4t,&0\le t\le 1/4,\\
   3t+(1-t/(1-\sqrt t))^2,&1/4<t<t_+,\\
   1+t^2,&t_+\le t\le1 .
 \end{cases}                                                        \tag{1}
\]
Respective maximizers are
\[
 \begin{array}{ll}
 (1/2,1/2,1/2,1/2),\\
 (t/(1-s),\,s,\,1-s,\,1-t/(1-s)),&s=\sqrt t,\\
 (0,1,1-t,t).
 \end{array}
\]
At the upper junction \(s=1-t\), the middle value is \(3t\) and \(1+t^2=3t\). At the lower junction both give 1. The best equal-variable value is \(\min(4t,1)\). The best zero-one value is \(2t\), since only transitions from 1 to 0 pay at all. In particular neither restriction works on \(1/4<t<1\).

## 2. Boundary and structural reduction

The low range is immediate. Now \(1/4<t<1\), the endpoint 1 following by continuity. Compactness gives a maximum. If a coordinate is 0 or 1, use cyclic rotation and reversal with simultaneous complementation to assume \(u_1=0\). Increasing \(u_2\) to 1 costs nothing. We can take \(u_4=t\): below t its contribution grows with slope 1 while edge 3 can lose at rate at most 1; above t reducing it is harmless. Then \(u_3=1-t\) suffices, since below that edge 2 is capped and increasing \(u_3\) helps edge 3, while above it edge 2 loses at rate 1 and edge 3 gains at most \(1-t\). Thus the boundary optimum is \(2t+\min(t,(1-t)^2)\).

Call an edge tight when \(c_i=t\), not merely when its contribution is t. All four cannot be tight or above the cutoff since
\(\prod_i c_i=\prod_i u_i(1-u_i)\le4^{-4}<t^4\).
If some maximizer is on the boundary the previous calculation accounts for it. Otherwise take an interior maximizer with as many tight edges as possible. Every vertex touches a tight edge: if not, its coordinate can move within an open interval on which the sum is affine, hence constant by maximality. Move to an endpoint, gaining a tight edge or a boundary maximizer without losing an existing tight edge. Consequently an interior case to analyze has either three tight edges or two opposite tight edges.

## 3. Three tight edges

Rotate so that \(c_1=c_2=c_3=t\). Set \(v=u_2,w=1-u_3\), so \(vw=t\), \(v,w\le1-t\) and
\[
       c_4=\left(1-\frac{t}{1-v}\right)
            \left(1-\frac{t}{1-w}\right)
         =\frac{(1-t)^2-(1-t)(v+w)+t}{1-(v+w)+t}.
\]
This is feasible only if \(\sqrt t\le1-t\), i.e. \(t\le t_+\). As a function of \(v+w\) the derivative has numerator \(t(2t-1)<0\). Its maximum is therefore at \(v=w=\sqrt t\). This gives the middle value in (1). For comparison the middle value exceeds 1 by \(s^2(2s-1)^2/(1-s)^2\) with \(s=\sqrt t\), and is at least the boundary value \(3t\) here.

## 4. Two opposite tight edges

Rotate so \(c_1=c_3=t\). Write \(a=u_1,b=u_3\); then \(u_2=1-t/a,\ u_4=1-t/b\) and \(t<a,b<1\). We may assume \(a\ge b\) by rotating twice. Of the two remaining capacities,
\[
              c_2=(1-t/a)(1-b)\ \ge\ c_4=(1-t/b)(1-a).
\]
If \(c_2>t\) then \(c_4<t\) and slightly decreasing a improves edge 4 while retaining the cap on edge 2 and both tight edges. This contradicts maximality. The case \(c_2=t\) was treated already.

Suppose \(c_2<t\). For \(S=a+b,\ P=ab\) the sum of these remaining edges is
\[
              2-S-2t-\frac{tS(1-S)}P .
\]
If \(S\le1\), the sum is maximized at fixed S by \(P=S^2/4\); with \(x=S/2\) it is at most \(2(1-x)(1-t/x)\le1-2t\) because \(x\le1/2<\sqrt t\). Thus the total is at most 1, below the exhibited optimum. If \(S>1\), slightly increase a and decrease b by the same amount. This decreases P strictly even if \(a=b\), and improves the objective since both remaining edges stay below t. This again contradicts maximality, completing the proof.

The geometric link is the following: a bipartite graph split into two classes per side with alternating desired signs has four matching-colour rectangles. If \(x,y\) and \(z,w\) are the proportions of one colour at its vertices by class, take \(u=(x,1-z,y,1-w)\). The four capacities are exactly \(xz,(1-z)(1-y),yw,(1-w)(1-x)\). Their product alone detects a violation when the common requirement exceeds \(1/4\), but does not give the sharp aggregate loss (1).
