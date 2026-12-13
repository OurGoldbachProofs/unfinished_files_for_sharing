# AX · The cost of staying on one axis

## 1. Finite problem

On \(\{1,\ldots,q\}^m\), \(q\ge2,\ m\ge3\), colour each word red, blue or leave it blank. Let \(R,B\) be the colour indicators, with ordinary uniform measure. A line in direction i leaves just that coordinate free; a face in directions i,j leaves exactly those two free. Assume:

* no line contains both colours;
* on each face there are equally many red and blue words (the number can depend on the face).

The two colours have the same density d. Give the best upper bound for d valid for all such q,m **in the form \(C/m\) with one absolute C**. Determine when equality holds in terms of the line counts, any parity restriction it imposes on m, and whether it occurs at unbounded m with \(q=m\).

Robust variant, now **without** either assumption. Let \(P_i\) average over coordinate i at every word; it does not average over lines in other directions. Write \(P_{ij}=P_iP_j\) for \(i\ne j\) and \(p=\mathbb E(R+B)\). Find the componentwise smallest constants A,D for which
\[
 mp^2\le p+A\sum_i\mathbb E(P_iR)(P_iB)
                    +D\sum_{i<j}\mathbb E(P_{ij}(R-B))^2.              \tag{1}
\]
Here the expectations contain the entire product or square. Determine equality in (1). Each product term counts a pair of independent draws on the same random line in a specified order.

## 2. From two free coordinates to one

For a real function f put
\[
 f_T=\left(\prod_{i\in T}(1-P_i)\prod_{i\notin T}P_i\right)f,
              \qquad T\subseteq\{1,\ldots,m\}.
\]
These components sum to f and are orthogonal: for different sets one coordinate is centered in one function and constant in the other. Put \(j=m-|T|\). The contribution of \(\|f_T\|_2^2\) to \(\sum_i\|P_i f\|_2^2\) has multiplier j; to \(\sum_{i<l}\|P_{il}f\|_2^2\) it has multiplier \(\binom j2\). Since \(1+\binom j2-j=(j-1)(j-2)/2\ge0\),
\[
             \sum_i\|P_i f\|_2^2
        \le \|f\|_2^2+\sum_{i<l}\|P_{il} f\|_2^2.                     \tag{2}
\]
Apply (2) to \(f=R-B\), whose squared norm equals p. Each \(P_i(R+B)\) has mean p; its squared norm exceeds \(\|P_if\|_2^2\) by precisely \(4\mathbb E[(P_iR)(P_iB)]\). This proves (1) with \(A=4,D=1\). Equality holds iff all lines have coloured proportion p and \(f_T=0\) outside \(m-|T|\in\{1,2\}\).

Both bounds on the constants are necessary independently. For q=2 use all words, with colour given by the sign \((-1)^{\sum_{i=1}^{m-j}x_i}\). Exactly j directions preserve the sign. Thus \(p=1\), the product sum is \((m-j)/4\), and the face sum is \(\binom j2\). With \(j=1\) this gives \(A\ge4\); with \(j=2\) it forces \(D\ge1\) at \(A=4\). The next test isolates D as well.

## 3. Exact test for D; sharp construction for the balanced case

With m=4,q=2, write coordinates as bits. Colour the even-weight words red or blue by the sign \((-1)^{x_1+x_2}\), and leave the odd-weight words blank. Each line has exactly one coloured point. The function f is half the sum of the two parity characters on the first two and on the last two positions. Both have \(j=2\), so equality holds in (1) at \(4,1\), the product sum vanishes, and the face sum is positive. Thus \(D\ge1\) independently of A.

Now assume line separation and face balance. Then \(p=2d\) and (1) gives \(d\le1/(2m)\). Equality at this upper endpoint holds exactly when every line has \(q/m\) coloured words: the necessity follows from the equality condition, and sufficiency follows by averaging. Thus \(m\mid q\). Face balance eliminates all components with \(j\ge2\). At equality we therefore have \(f=\sum_iP_if\); at a blank word the right side is a sum of m terms each \(\pm1/m\). Blank words exist, so m is even. For m=3 in particular the colour density never attains the common upper endpoint.

Take \(m=q=2^r,\ r\ge2\), and identify both coordinates and letters with \(\mathbb F_2^r\). For a word \((x_v)_v\) let
\[
 S=\sum_v x_v,\qquad t=\sum_v v\cdot x_v\in\mathbb F_2 .
\]
Colour it iff \(S=0\), red for \(t=0\), blue for \(t=1\). Every line has exactly one coloured word. On any face the two free letters, say \(x_u,x_v\), have prescribed sum at coloured words; the remaining colour test is an affine function of \(x_u\) with nonzero linear coefficient \(u+v\). Hence each colour occurs \(m/2\) times. This gives \(C=1/2\) and unbounded equality examples. Each letter can also be replaced by any constant number of copies.

## 4. Why the one-axis question survives

In the extremal construction the two normalized functions \(2mR,2mB\) have mean one. Their averages on any two free coordinates are identically one. Their one-coordinate averages have second moment exactly **two** but their mixed product is identically zero. These are finite colourings, not assignments of primality. They separate the information used in the averaging argument from the harder integer question. They also show the failure is not caused by an unbounded second moment of the one-coordinate averages.
