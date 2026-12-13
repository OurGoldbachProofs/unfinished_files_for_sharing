# IA · A lattice price for the mean absolute deviation

## 1. Question

Let \(Z\) take nonnegative integer values, with \(\mathbb EZ=\mu>0\), \({\rm Var}\,Z\le v<\infty\). Write
\(D=\mathbb E|Z-\mu|/2\). Find the feasible range of v, the exact maximum and minimum of D for all feasible pairs, and all equality cases. Give a finite algorithm valid also for integral and half-integral means, without imposing a cutoff on the support. When \(\mathbb EZ(Z-1)\le4\mu^2\), give also the sharp maximum probability of zero and decide whether one distribution can attain both maxima at once.

In the [application](critical-rows.md), a single low prime is chosen from an interval holding order \(\log X\) candidates, and Z is the actual number of successes. A square bound without the integer constraint would forfeit information at this scale.

## 2. The answer by successive pairs

Write \(t=\{\mu\}\). The feasibility condition is \(v\ge t(1-t)\) and the minimum D is \(t(1-t)\). Indeed the product of the distances with signs from consecutive integers is nonnegative on integers, so taking its expectation with endpoints bracketing the mean gives the variance bound. For D use the chord of \((\mu-x)_+\) through those endpoints: it minorizes the function on the lattice, strictly outside the endpoints if \(0<t<1\). Since \(\mathbb E(\mu-Z)_+=D\), this proves the claim. In both cases the minimizing law is unique, supported on the floor and ceiling with the required mean. At integral mean the minimum is zero and forces the point mass.

Start from
\[
 i=\lfloor\mu\rfloor,\qquad j=i+1.
\]
Each pair has moments
\[
 v_{ij}=(\mu-i)(j-\mu),\qquad D_{ij}=v_{ij}/(j-i)
\]
for its unique law with mean \(\mu\), allowing zero mass at one endpoint. Make the next pair by
\[
 \begin{cases}
 (i-1,j)& i>0,\quad 2\mu\le i+j,\\
 (i,j+1)&\text{otherwise}.
 \end{cases}                                                        \tag{1}
\]
Stop when the old and new variances bracket v, endpoints included. The answer for the **maximum** D is the linear interpolation of the old and new D values at v. Mix the two laws in the same proportions for an optimizer. The variances increase strictly: the increments are \(j-\mu>0\) or \(\mu-i>0\), since the second branch never occurs at \(i=\mu\). Until \(i=0\) one has \(|i+j-2\mu|\le1\), including on arrival at zero. Thus the lower endpoint reaches zero after finitely many steps and the remaining variances go to infinity.

## 3. Sharpness and all equality cases

The following quadratic Q is a majorant of \((\mu-x)_+\) on **all** integers \(x\ge0\). For a left step set \(a=i-1,\ b=j\) and put
\[
 Q(x)=\mu-x+\frac{b-\mu}{(b-a)(b-a-1)}(x-a)(x-a-1).
\]
Here \(b-a\ge2\) and \(a+b\le2\mu\le a+b+1\). We have \(Q\ge \mu-x\) on integers. Also \(Q(b)=0\), \(Q(b-1),Q(b+1)\ge0\) by the last two inequalities on \(2\mu\), so convexity gives \(Q\ge0\) on integers. The old and new endpoints \(a,a+1,b\) are contacts.

For a right step set \(a=i,\ b=j\) and put
\[
 Q(x)=\frac{\mu-a}{(b-a)(b-a+1)}(x-b)(x-b-1).
\]
This majorizes zero on integers. Here \(Q(a)=\mu-a\). The inequality \(Q(x)\ge\mu-x\) holds at \(x=a+1\) because \(2\mu\le a+b+1\), including at and after \(a=0\). When \(a\ge1\) it also holds at \(x=a-1\) because \(2\mu\ge a+b\). Again this suffices by convexity of the difference, and the contacts include \(a,b,b+1\).

In each case Q has strictly positive leading coefficient, so its expectation is maximized at variance v. At that variance it depends only on the first two moments and is exact on the proposed mixture. **All** maximizing laws have variance v and are exactly the laws with those moments supported on
\[
 \{x\in\mathbb Z_{\ge0}: Q(x)=0\text{ or }Q(x)=\mu-x\}.              \tag{2}
\]
These are at most four points, found by two quadratic equations. Indeed either equation means contact because the other minorand is no larger. This covers coincident endpoints of the interpolation and ties of the adjacent lattice tests. For example at \(\mu=3/2,\ v=5/4\) the laws on \(\{0,1,2,3\}\) with these two moments all maximize D; the four-point law giving each point probability \(1/4\) and small mean- and variance-preserving perturbations of it show why uniqueness must not be required.

## 4. The factorial-moment specialization

Suppose \(\mathbb EZ(Z-1)\le c\mu^2\) for \(c\ge2\). Set
\[
 j=\lfloor1+c\mu\rfloor,\qquad
 U_c(\mu)=\frac{2j\mu-c\mu^2}{j(j+1)} .
\]
Then, simultaneously,
\[
      \Pr(Z=0)\le 1-U_c(\mu),\qquad D\le\mu(1-U_c(\mu)).             \tag{3}
\]
In fact \(Q(x)=\mu(x-j)(x-j-1)/(j(j+1))\) majorizes both \(\mu1_{\{x=0\}}\) and \((\mu-x)_+\). For the latter, \(j\ge2\mu\) gives the test at 1 in the right-step proof, strictly. Taking expectations proves (3). Both inequalities have the same unique equality law:
\[
  p_j=\frac{\mu(j-c\mu)}j,\qquad
  p_{j+1}=\frac{\mu(1+c\mu-j)}{j+1},\qquad
  p_0=1-p_j-p_{j+1}.
\]
Indeed these are nonnegative since \(j\ge2\mu\), and they attain the mean and the factorial cap. Only the three indicated points are contacts. At \(1+c\mu\) integral only \(0,j\) are needed. The minimum probability of zero is \((1-\mu)_+\), by the first moment and the nearest-integer construction.

In particular, when \(c=4\), the sharp lower bound for the occupancy \(\Pr(Z>0)\) is \(U_4(\mu)\), rather than just \(\mu/(1+4\mu)\) from Cauchy. If \(\theta=\{1+4\mu\}\), the difference is
\[
         \frac{\mu\,\theta(1-\theta)}{j(j+1)(1+4\mu)} .
\]
Thus the gain is strictly positive off the quarter-lattice. The formulas do not assume a Poisson law.
