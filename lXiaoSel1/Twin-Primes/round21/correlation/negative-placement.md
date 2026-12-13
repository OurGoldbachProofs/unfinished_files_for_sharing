# R21 · Lower Rosser placement through every fixed cutoff strictly below .15

**Supplement to [nested §1](nested.md).** For a bounded true prime-product input having a SW axis with limiting exponent \(\rho\in[.15,.25]\), the ordinary **negative** Rosser list through \(X^a\) with any fixed \(0<a<.15\) is admissible at limiting level .6. We only claim the signed support with its actual descending and cubic tests. The argument uses the [three-slot inequalities](../../round17/repository/product-refund.md), not arbitrary moduli of that size. In particular it applies to the E input of [sliding §3](../lead/sliding.md) at \(a=1/7\), using a least factor (at least four factors occur on E, all above .154).

## 1. Two slots first

Choose \(\lambda<1\) sufficiently close to one that \(a/\lambda<.15\), and take lower Rosser level \(.6\lambda\). Divide the large prime exponents by \(\lambda\), giving \(v_1\ge v_2\ge\cdots\) and \(S_j=\sum_{i\le j}v_i\). We have
\[
 v_1<.15,\qquad S_j+2v_j\le.6\quad(j\ {\rm even}),\qquad
 S_j+v_j\le.6\quad(\text{all }j).
\]
The last follows from the first bound or the preceding even test. Call an exponent large in the rest of this proof if it exceeds \(1/15\). This is a second, purely combinatorial cutoff.

Take capacities \(x=\rho,\ r=.6-\rho\). Put the first exponent into x when present. Finish greedily into x and r; failure to fit the incoming exponent in either would contradict its last displayed test. We may likewise reassign any complete prefix provided its assignment fits, then finish the rest greedily. We will split r into capacities
\[
                       .2\le y\le4/15,\qquad z=r-y .
\]

## 2. Splitting the second slot

If we have reserved a sublist for y of sum between .2 and \(4/15\), use its exact sum as capacity. All other elements of r then fit z by the two-slot placement. Another sufficient arrangement is: all the large elements in r are assigned to y and z with sums respectively below .2 and at most \(r-.2\). Fill y with further elements of r (all \(\le1/15\)) until reaching .2, using the actual sum as capacity on crossing. If it never reaches .2, use .2 as capacity and leave the reserved elements of z there. We verify that such a split always exists.

* With no or one large element in r, put all of these in y. With two, put one in each; a single exponent is below \(.15\le r-.2\).
* Suppose there are at least three large elements in r. If the three smallest large elements there sum to at most \(4/15\), use them for y: their sum exceeds .2. Otherwise \(S_3>4/15\). There are now at most five large elements in the **whole** list, since \(S_6+2v_6\ge S_3+5v_6\) if the sixth exists. Thus r holds three or four large elements.
* The largest two of these have sum at most \(4/15\). Otherwise \(v_2+v_3>4/15\), so \(S_3>.4\) (the first element is in x and \(v_1\ge v_2>2/15\)). Then \(S_4+2v_4=S_3+3v_4\le.6\) precludes three large elements in r. Assign these largest two to y. If they reach .2 we are done. If the other large elements of r have total \(\le r-.2\) we are also done, by the second sufficient arrangement.
* The only remaining case is four large elements in r, necessarily \(v_2,\ldots,v_5\), with
\[
            v_2+v_3<.2,\qquad v_4+v_5>.4-\rho .
\]
In particular \(\rho>.2\), and \(v_4+v_5<.2\) fits x. Repack this whole prefix of five with just these two in x: \(S_3<.15+.2=.35\le r\) fits r. Finish the rest greedily in x and r as before. All remaining elements are small. The new r has \(v_2+v_3<.2\) for y and \(v_1<.15\le r-.2\) for z. Apply the second sufficient arrangement.

## 3. Transfer and application

Thus \(x+y+z=.6\), \(2\rho+y+2z=1.2-y\le1\), and \(2\rho+5y+2z=1.2+3y\le2\). Multiply the capacities by \(\lambda\), **not** the SW exponent. This leaves margins \((1-\lambda)\rho,\ (1-\lambda)(1-2\rho),\ (1-\lambda)(2-2\rho)\) or larger, allowing dyadic enlargements and insertion of the small modulus in the first slot. Limiting endpoint conditions on the input cost \(o(1)\) in exponent at fixed slack. Freeze a witness on each occupied dyadic tuple and separate the actual signed order and even cubic tests as in [nested §1](nested.md). There is no need to test which branch of this combinatorial proof produced the witness after freezing. The true small survival factor may be transferred as in [CI §3](../../round20/sieve/CI-folded.md) with the same unsigned error, or use the usual lower combination. At \(a=1/7\) one obtains
\[
              \liminf\langle E,T_a\rangle\ge
                  e\,\tfrac{10}{3}\log(16/5).
\]
As in [nested §2](nested.md) the inequality uses \(F(s)\ge2e^\gamma/s\) in the lower-sieve equation. No equality at the ratio 4.2 is asserted.
