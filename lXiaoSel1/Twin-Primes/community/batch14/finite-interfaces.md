# LC2 · The sharp paired second moment with live columns

## 1. A finite problem

For \(a,b,u,v\in[0,1]\) put \(x=(a,1-a,b,1-b),\ y=(u,v,1-u,1-v)\). Choose any \(0\le q_j\le x_j y_j\) and set
\[
  S=\sum q_j,\quad Q=\sum q_j^2,\quad M=\sum y_jq_j,\quad
  P=2(q_1q_2+q_3q_4),\quad m=25/64.
\]
What is the largest \(R\in[0,1]\) for which there exist \(h\in[-1,1], C\in\mathbb R\) such that on **every** such table
\[
      Q+hP-RM-CS\ \ge\ m(1-R)(1+h)-5C/4\ ?                        \tag{1}
\]
Determine the optimal coefficients and all equality tables. In particular can one do just as well using the four separate squares, \(h=0\)?

**Answer.** \(R= .35409092570\ldots,\ h=.13616427128\ldots,\ C=.99309884134\ldots\), with the precise algebraic specification below. The pair \(h,C\) is unique and there is only one equality table up to interchanging rows or columns. The nonzero h matters. This is an optimum in the family (1), not an optimality claim for all ways of using the arithmetic information.

## 2. A contact that fixes the bound

Use the row \(y=(s,0,1-s,1)\), \(x=(1,0,1-b,b)\) with every capacity attained, so \(q=(s,0,c,b)\), \(c=(1-s)(1-b)\). In this paragraph set \(b=1/(4s)\), so \(S=1+sb=5/4\). Let \(s_0\) be the root in \((.495338848675,.495338848677)\) of
\[
                (Q-m)/(M-m)-1+P/m=0 .
\]
The endpoints give opposite signs (+ then −); throughout the interval \(M>.876\) and the derivative is between −1.2 and −1.1. Here \(Q=s^2+b^2+c^2,\ M=s^2+b+(1-s)c,\ P=2cb\). All decimal inequalities in this proof can be checked by rational interval substitution; [live_check.py](live_check.py) performs these checks, without using a grid to infer any continuum inequalities.

At this contact define
\[
                R=(Q-m)/(M-m)=1-P/m,\qquad w=1-R.
\]
For this R the contact gives equality independently of \(C,h\). Increasing R violates (1) there for **every** permitted pair of coefficients, since \(M>2m\). Thus at the putative optimum the contact must minimize the deficit in (1). Now regard s and b as two free variables on the same face. At the contact, writing \(y'=1-s\), their derivatives of \(Q-RM\) and P respectively are
\[
 \begin{split}
 p&=2ws-2y'(1-b)^2+2Ry'(1-b),\qquad r=2b-2cy'-R(1-y'^2),\\
 j&=-2(1-b)b,\qquad k=2y'(1-2b).
 \end{split}
\]
Since the derivatives of S are b and s, necessarily
\[
             h=(br-sp)/(sj-bk),\qquad C=(p+hj)/b .                  \tag{2}
\]
The denominator \(sj-bk\) lies between −.244 and −.241. This gives
\(0.13616426<h<0.13616429,\ 0.9930988<C<0.9930989,\ .3540909256<R<.3540909258\).
We now prove these coefficients work.

## 3. Reduce to a triangle

At fixed u,v the first row runs over the nonnegative triangle \(q_1/u+q_2/v\le1\), with zero capacity forcing that coordinate to be zero. For positive u,v the unrestricted row minimizer has positive entries (since \(C>h(C+R)\)) and its sum of ratios is
\[
 \frac{C(1-h)(1/u+1/v)+R(2-h(v/u+u/v))}{2(1-h^2)}
 \ \ge\ \frac{C(1-h)-Rh+R}{1-h^2}>1.
\]
By strict convexity, moving toward that minimizer improves any point with slack. We can therefore restrict to \(q_1=u(1/2+t), q_2=v(1/2-t)\), \(|t|\le1/2\). With a zero denominator this parametrizes the whole feasible segment. The other row is treated independently.

After permuting rows and columns assume \(s=u+v\le1,\ u\ge v\). Put \(d=(u-v)^2\in[0,s^2]\), \(a_0=1-2R+h,\ b_0=1-2R-h>0\). The first-row minimum of the left of (1) is
\[
 H(s,d)=\frac{a_0s^2+b_0d}{8}-Cs/2-
      \max_{0\le t\le1/2}\{B t-A t^2\},
 \quad A=\frac{(1-h)s^2+(1+h)d}{2},\quad B=\sqrt d\,|C-ws|.
\]
The other row gives \(H(2-s,d)\). At fixed positive s the rebate is concave in d: it is \(B^2/(4A)\) when \(B\le A\), \(B/2-A/4\) otherwise. Both pieces are concave in d and their values and first derivatives agree at positive switching points. Thus H is convex in d.

For \(0<s\le3/5\) at \(d=s^2\) the first row uses the clipped branch, since \(C>(1+w)s\). The derivative there is \(w/2-C/(4s)\). Both rebate branches are nondecreasing on the domain: in the clipped one use \(B\ge A\ge (1+h)d/2\) in the derivative \(B/(4d)-(1+h)/8\). The total derivative at the right endpoint is thus at most \(w/2-C/(4s)+b_0/8<0\). The minimum is at \(d=s^2\), that is \(u=s,v=0\), and the optimal first row is \((s,0)\). The same first row holds trivially at \(s=0\). In the second row let \(q_4=b,\ q_3=(1-s)(1-b)\), as before.

Now put \(y'=1-s\). The deficit in (1) is \(A'b^2+E'b+B'\) with
\[
 A'=1+y'^2-2hy'>0,\quad E'=(R-2)y'^2+2hy'-R-Cs,\quad
 B'=w(s^2+y'^2)-C-[mw(1+h)-5C/4].
\]
The quartic \(g(s)=4A'B'-E'^2\) has a double root at \(s_0\): the deficit there vanishes with both first derivatives and the b minimizer is interior. Thus \(g(s)=(s-s_0)^2(p_2s^2+p_1s+p_0)\), with
\[
 p_2=8w-(R-2)^2>2,\quad p_0=g(0)/s_0^2>4,\quad
 p_1=g(1)/(1-s_0)^2-p_2-p_0,\quad p_1^2-4p_2p_0<-23 .
\]
The remaining quadratic is positive everywhere. This proves (1) on this region with equality exactly at the stated contact.

## 4. The remaining side and strictness

For \(3/5\le s\le1\) allow unrestricted t on each row, replacing both rebates by \(B^2/(4A)\) and giving a lower bound on the left. This relaxed sum is still convex in d. For \(s\le3/4\) its endpoint derivative is at most
\[
       b_0/4-(C-ws)^2(1-h)/(8s^2)<0 ,
\]
where the upper estimate increases up to \(s=3/4\). Thus on this part it suffices to use \(d=s^2\). In either row \(B^2/(4A)\le(C-ws)^2/4\) with s replaced by its own sum, because d does not exceed that sum squared. Therefore the relaxed deficit is at least \(G(s)+b_0d/4\), where
\[
 G(s)=a_0(s^2+(2-s)^2)/8-C-
       ((C-ws)^2+(C-w(2-s))^2)/4-[mw(1+h)-5C/4].
\]
This is increasing up to 1 because \(a_0/8-w^2/4<0\). On \([3/5,3/4]\) use \(G(3/5)+b_0(3/5)^2/4>.006\) at the minimizing d. On \([3/4,1]\) discard the d term and use \(G(3/4)>.0019\). This completes the global proof.

For any \(0\le R'<R\) set \(c_*=(1-R')/(1-R)>1,\ C'=c_* C\) and keep h. The new deficit is \(c_*\) times the old one **plus** \((c_*-1)(M-Q-hP)\). Each row satisfies
\((q_1+q_2)^2\le(uq_1+vq_2)(q_1/u+q_2/v)\le uq_1+vq_2\)
with zero entries omitted, so \(M\ge Q+P\). At the contact \(M-Q-hP>.27\). Thus for each such \(R'\) the new inequality has a strictly positive **uniform** margin by compactness. In particular \(1/R<2.82414\). This last uniformity, not just a pointwise inequality, is needed in the application.
