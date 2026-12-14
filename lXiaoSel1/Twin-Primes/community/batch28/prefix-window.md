# A prefix window for the two-free-bin placement test

**Scope.** This is a finite, real-variable test motivated by [R85e](../../round85/lead/second-bridge.md). It concerns placing exponents, not establishing a distribution theorem. No numerical increment is claimed. In particular, the test used in §1 deliberately fills the full formal level; a finite sieve suffix need not fill it. A failure of the test does not rule out another placement.

## 1. The exact up-front certificate

Fix \(3/5<D<5/8\), direction parameter \(u\in[0,1/3]\), followed by finitely many nonnegative marked sizes of sum \(D-d\), \(d\ge0\). Three available capacities \(x,y,z\) are nonnegative, sum to D, and satisfy
\[
 x\le u,\qquad 2u+y+2z\le1,\qquad 2u+5y+2z\le2.                \tag{1}
\]
An allocation of the initial marks has loads \(L,M,R\), in that order, each at most the corresponding capacity. The **up-front** certificate requires one of the capacities to equal its load. Thus all of the remaining capacity d lies in just two bins. This condition is independent of the suffix.

Write \(a=2D-1,\ b=(2-2D)/3,\ w=u-x,\ g(y)=\min((y-a)/2,3(b-y)/2)\).
For this allocation the feasible u are exactly the union of the following closed intervals, intersected with \([0,1/3]\); ignore any with a reversed endpoint:
1. \(L+[0,\min\{(M+d-a)/2,3(b-M)/2,3(b-a)/8\}]\);
2. \(L+[0,d+g(M)]\) **only when** \(M\in[a,b]\);
3. \(L+[\max(0,M+d-b),\min(d,M+d-a)]\).

Indeed (1) is equivalent to \(0\le w\le g(y)\), apart from nonnegativity and the sum and load constraints. For \(x=L\), one needs the closed intervals \([M,M+d]\) and \([a+2w,b-2w/3]\) to intersect, giving item 1. For \(y=M\), one may take any \(x\in[L,L+d]\) and \(w\in[0,g(M)]\), giving item 2. For \(z=R\), both inequalities improve as x increases up to \(\min(u,L+d)\). The portion with \(x=u\) gives item 3; otherwise \(x=L+d\) forces \(y=M\), which was already covered. Take the union over all labelled allocations, including empty bins and one marked group in full. This is a necessary and sufficient finite interval algorithm for that exact certificate, not for every imaginable packing.

If a finite decreasing suffix \(v_1\ge\cdots\ge v_k>0\) satisfies
\[
  2v_i+\sum_{j<i}v_j\le d\qquad(1\le i\le k),                \tag{2}
\]
it now fits. The larger free capacity is always at least half the remaining total. The proof works at equality and allows an empty list.

## 2. A strictly larger certificate

Permit choosing the sealed bin after seeing some of the suffix. Set \(u\ge L\) and \(v_1\le r\) when the suffix is nonempty. Define
\[
 I=[a-M,b-M],\qquad J=[D-u-R-b,D-u-R-a],
 \quad T=[0,D-u-M-R].
\]
Suppose \((I\cup J)\cap T\) contains some \([A,B]\) with
\(0\le A\le B,\ B\ge\max(r,2A)\).
These assumptions need only hold on the u not already covered by §1, using an allocation allowed to depend on u.

Take the shortest prefix of the suffix reaching mass A. If \(A=0\), take the empty prefix. Its mass t is at most r if it contains a single term; otherwise it is less than \(2A\), since the last term is no larger than the preceding sum. Thus \(t\in I\cup J\). Set \(x=u\). If \(t\in I\), place this entire prefix into bin 2 and set \(y=M+t\). If \(t\in J\), place it into bin 3 and set \(z=R+t\). The T constraint ensures the other two loads fit, and \(a\le y\le b\) gives (1). The two free residual capacities sum to \(d-t\) and the unused suffix still satisfies (2) for that total. If the original suffix never reaches A, use t=A to determine the capacities. Put the entire list into the selected bin, allowing unused room. No virtual prime need be introduced.

This argument passes to arbitrarily many initial marks. On each fixed load assignment, interval overlap, truncation by T, and the two endpoint comparisons are piecewise affine in u. Thus requiring either §1 or §2 for **all** u is again a finite test: each possible connected component is one clipped interval or the union of two touching clipped intervals. A component \([c,e]\) qualifies iff \(e\ge r\) and \(e\ge2c\). Test affine endpoints and the open pieces between their crossings. This is sufficient, not claimed necessary, for adaptive placement.

## 3. Separation on an actual third-mark scale

Take
\[
 D=.611,\qquad .19510\le p\le .19512,\qquad
 .12999\le q\le .13001,\qquad .09499\le r\le .09501,
 \qquad d=D-p-q-r .
\]
The three marked sizes are \(p,q,r\); r also bounds the first suffix size. Here \(a=.222,\ b=.259333\ldots,\ v=1-D-p\).
We have \(2r<d\le v<p\), \(t=q+r\in(a,b)\), and \(D-t>1/3\). All inequalities below have margin throughout this box unless explicitly closed.

* For \(u\le d\) or \(u\ge p\) take capacities \((u,t,D-t-u)\), put q,r in bin 2, p in 3 or 1 respectively.
* For \(d<u\le v\) take \((u,D-p-u,p)\) and put r,q,p in order.
* For \(v<u<p\) choose \(L=q,M=p,R=r\). The two windows have \(I\) starting below .027 and ending above .064. The start of J is between .061 and .063; its end exceeds .098. The T endpoint exceeds .125. Hence \([.027,.096]\) is contained in the union after clipping. The first-passage rule works because \(.096>\max(r,2\cdot.027)\).

The last interval of u really is absent in §1, even if all assignments are allowed. Mark p cannot fit into bin 1 because \(x\le u<p\). If it is in bin 3 then \(a+2w\le y\le D-u+w-p\), forcing \(u\le v\). If p is in bin 2, then \(M=p\) because \(p+r>b\); this bin cannot seal since \(p<a\). Sealing bin 1 requires \(w=u-L\le5/8-D=.014\). Yet \(L\le q\) because \(q+r>u\), so \(w>.063\). Sealing bin 3 requires \(R\ge D-u-b>.156\), hence \(R=q+r\); it then requires \(u\le D-R-a<.165\), impossible.

This box also has \(p+t+2r=p+q+3r>.61006\) except that the closed lower corner gives equality with .61006. Both old bridge offers \(1-2p\) and \((5-3(p-q))/8\) are strictly below it. The R76c third positions using p have \(1-1.5(p+r)<.565\), and the option with the other two marks fails \(2p+t<\theta(t)\). Old deeper savings with guard \(p+q+3r<.6\) cannot occur here. Thus this is not just a different assignment on an already paid cell. The new residual is \(d>2r\), and \(d/r<3\).

## 4. What has not been counted

R85c uses asymptotic strict capacity tests with a small presieve. The finite test above concerns the limiting capacities only. The placements in §3 always use \(x=u\). To allow a small \(\sigma>0\) on compact interior boxes, choose the same formal level D, but route with \(D'=D-100\sigma\), \(u'=u-\sigma\) and the two constraints (1) at \(D',u'\). The outer u range can extend up to \(1/3+\sigma\) before subtracting \(\sigma\). Require \(u\ge2\sigma\). The three displayed assignments remain valid using the updated \(a,b,v,d\). In the third assignment (and the middle one at its endpoint), the inequalities have room from the drop in D; equivalently use the more restrictive window \([a+3\sigma,b-3\sigma]\) computed at \(D'\), taking u' in place of u. At the middle assignment's right endpoint replace v by \(1-D'-p-3\sigma\). The third assignment still covers this shift for sufficiently small fixed \(\sigma\). The second constraint of (1) means the second displayed linear bound: its left side is \(2D'+3y\) when x=u'. The narrowed interval leaves margins at least \(3\sigma,9\sigma\) on the two tests, absorbing the \(2\sigma\) charge when u' is restored to u. The first slot leaves \(\sigma\) below u, before the small presieve. A common actual suffix of level \(d-600\sigma\) obeys (2) with the larger budget \(d-100\sigma\); use the same branch value for all input terms. This is only the interface for the transfer in [R85c §2](../../round85/lead/corner.md). Independent review, distribution transfer with the prefix grouping, and directed integration are separate gates. Do not add this box to a competing gain without testing overlap.
