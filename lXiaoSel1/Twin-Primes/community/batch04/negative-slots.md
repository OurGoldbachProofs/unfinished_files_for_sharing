# NS · Which axes accept the full lower support?

**Finite theorem and analytic application, for non-author review.** Extends the middle range in [negative-placement](../../round21/correlation/negative-placement.md) to every cutoff below .2 and determines the other axis intervals, including where this placement method fails. The failure is for a static choice of input axis, not for the distribution theorem or for the arithmetic sum itself.

## 1. Sharp finite statement

Write \(0\le r\le1/3\), and let a finite, nonincreasing list \(v_i>0\) have \(v_1<.2\) if nonempty and
\[
        S_j+2v_j\le .6\qquad (j\ {\rm even}),\qquad S_j=\sum_{i\le j}v_i .
\]
To be feasible, partition all indices among three slots of respective sums \(X_1,Y,Z\) so that
\[
 X_1\le r,\qquad 2r+Y+2Z\le1,\qquad 2r+5Y+2Z\le2.                \tag{1}
\]
**Every** such list is feasible if and only if
\[
        r\in[0,.1]\ \cup\ [.15,.25]\ \cup\ [.3,1/3].           \tag{2}
\]
For sufficiency we exhibit capacities \(r,y,z\) with \(y+z=R=.6-r,\ .2\le y\le4/15\), sufficient since \(1.2-y\le1,\ 1.2+3y\le2\). Here Y is the load and y its capacity. Necessity will use the original (1), not the stronger full-capacity test.

## 2. Reduce to at most five large entries

First use two bins of capacities r and R. Each prefix satisfies \(S_{j-1}+2v_j\le .6\) by its even test, the preceding even test and descent, or the first bound. Thus a greedy completion is always possible after *any* fitting prefix assignment: failure in both bins would force the opposite strict inequality.

Call entries over \(1/15\) large, and work only with that initial segment for now. We can finish all small entries by the same two-bin rule. To split R, either:

1. Select any sublist of its large entries totaling \([.2,4/15]\) as the second slot, choosing its exact sum for y. All others fit z.
2. Split its large entries into two groups with sums at most \(.2,R-.2\), respectively. Fill the first group with small entries of R until crossing .2. The first crossing is no higher than \(4/15\); choose the sum for y. If it never reaches .2, set \(y=.2\). All remaining entries fit z.

In particular any R load of large entries at most \(4/15\) suffices. If R has at least three large entries and their smallest three sum to at most \(4/15\), rule 1 applies. Otherwise \(S_3>4/15\) and there are at most five large entries **globally**, since \(S_6+2v_6\ge S_3+5v_6>.6\) would be impossible. If R holds the third to fifth global entries and their sum exceeds \(4/15\), then
\[
 .6\ge v_1+v_2+v_3+3v_4
      \ge v_1+\tfrac53(v_3+v_4+v_5),
 \quad\text{so }v_1<7/45.                                      \tag{3}
\]
The second inequality follows from \(v_2\ge v_3\ge v_4\ge v_5\).

## 3. Three good ranges

**Small axis, \(r\le .1\).** Start with any greedy placement. With at most two large entries in R use rule 2 (\(R-.2\ge .3\)). After the three-entry reduction of §2, write A and B for the largest two in R. If their sum is at most \(4/15\), put them in the second slot: if it is below .2, the remaining at most three each do not exceed .1, and rule 2 applies. If instead \(A+B>4/15\), then \(A>2/15\); A plus any other large entry is above .2. We are done unless even the smallest such entry C has \(A+C>4/15\).

With three entries put A in the second slot and the rest in the third, since \(v_2\le .15\). With at least four we have \(A+5C\le S_4+2v_4\le .6\), forcing \(A>11/60\). Five in R is now impossible by (3). With four, their sum except A is at most \(.6-A-2C<.3\), so rule 2 again applies.

**Middle axis, \(.15\le r\le.25\).** Put \(v_1\) in the first bin if it fits, otherwise put \(v_1\) in R and \(v_2\), when present, in the first bin (\(v_2\le .15\)). Finish greedily. With at most two large entries in R use rule 2 since the smaller is at most .15. After §2, R has three or four large entries. Again let their largest two be A,B. If \(A+B>4/15\), the first bin cannot contain \(v_1\): otherwise \(v_2+v_3>4/15\) implies \(S_3>.4\), impossible with a fourth large entry. Hence \(A=v_1>r\), \(v_2\) is in the first bin. As before we are done unless \(A+C>4/15\) for C the smallest in R. There are at least four globally, so \(A+5C\le.6\), forcing \(A>11/60\). Four in R and one in the first bin are impossible by (3), since then R contains \(v_3,v_4,v_5\). There are now just two entries left in R besides A, and their sum is at most \(v_3+v_4\le(.6-v_1-v_4)/2<.2\). Put these two in the second slot and A in the third: \(R-.2=.4-r>.2\) because \(r<A<.2\).

If \(A+B\in[.2,4/15]\) we are done. For \(A+B<.2\) we are done by rule 2 unless R holds four large entries, the smaller two totaling more than \(.4-r\). The first bin holds \(v_1\) (otherwise \(A>.15\) would already force \(A+B>.2\)). Thus R holds \(v_2,\ldots,v_5\), \(v_2+v_3<.2,\ v_4+v_5>.4-r\), and \(r>.2\). Repack all five:
* If \(v_1\le.4-r\), put \(v_4,v_5\) in the first bin. The pair \(v_2,v_3\) and the singleton \(v_1\) fit the two groups of rule 2.
* If \(v_1>.4-r\), use (3). Since \(v_1+5v_5\le.6\),
\[
 v_1+v_5\le(.6+4v_1)/5<11/45<r .
\]
Put \(v_1,v_5\) in the first bin, and \(v_2,v_3\) and \(v_4\) in the groups of rule 2.

**Large axis, \(.3\le r\le1/3\).** Initially put \(v_1\) in R and \(v_2,v_3\) in the first bin, when present, stopping at the end of the large entries. This fits since \(v_2\le .15\). Continue greedily. If only two large entries are in R and their sum exceeds \(4/15\), then \(v_1+v_4>4/15\) and \(S_3>4/15\). So there are at most five globally and \(v_1>11/60\) by \(v_1+5v_4\le .6\). Repack \(v_1,v_4\) in the first bin: \(v_4\le(.6-v_1)/5<1/12\) and \(v_1<.2\). The rest \(v_2,v_3\) with \(v_5\) if present sum to at most \(.6-v_1-2v_4<4/15\), fitting R.

If R has at least three large entries, the only case remaining after §2 is exactly \(v_1,v_4,v_5\) in R. Then \(v_1+v_4\le R-v_5<4/15\). If this reaches .2 use rule 1. Otherwise \(v_4<.1,\ v_1<2/15\); put \(v_3,v_4,v_5\) in the first bin, since their sum is less than \(.2+.1\). Now \(v_1+v_2<4/15\) fits R and the split. In all repackings the small suffix can be completed as in §2.

## 4. Why both gaps really fail

Take three entries equal to \(b<.15\) very close to .15, then N equal entries \((.6-3b)/(N+3)\). The even tests hold strictly, including at 2, and total mass tends to .6. If (1) were feasible for arbitrarily large N, extract a subsequence keeping the three first assignments constant and with convergent loads. Write the limiting loads as \(x,Y,Z\). Then \(x\le r,\ Y+Z=.6-x\), and (1) gives
\[
            .2+2(r-x)\le Y,\qquad 3Y\le.8-2(r-x).
\]
In particular \(x=r\) need **not** hold. Nevertheless \(Y\le4/15,\ Z\le .4-r-(r-x)\le.4-r\).
* For \(.1<r<.15\), take \(b>\max(r,(.4-r)/2,2/15)\). The first slot fits none of the three, and the other two each fit at most one.
* For \(.25<r<.3\), take \(b>\max(.4-r,r/2,2/15)\). The third slot fits none and the other two each fit at most one.

This contradiction uses only finitely many possible assignments of the first three indices. The examples can be made strictly descending by an arbitrarily small perturbation at a sufficiently large fixed N, since the tests are strict and infeasibility of finitely many closed systems is open. In particular the necessity examples work even for a cutoff .154. No real-prime counterexample is asserted.

## 5. Analytic use on the actual E input

Use [E-correction](E-correction.md) with half price. Fix \(\lambda_0<1\) close to 1, take lower Rosser level \(.6\lambda_0\), and divide all large-prime exponents by \(\lambda_0\). The first exponent is at most \(.154/\lambda_0<.2\), and all even tests of §1 hold. The least true input factor has limiting exponent r between .154 and .25 because at least four true factors occur. Clamp the dyadic exponent to this interval with \(o(1)\) error. Use the middle range and multiply **slot capacities** by \(\lambda_0\), not the input exponent r. The three constraints have positive margins at least \((1-\lambda_0)r,(1-\lambda_0)(1-2r),(1-\lambda_0)(2-2r)\) before dyadic losses. Append the small divisor to slot one at a fixed exponent below half its margin. This is exactly the [negative-placement §3](../../round21/correlation/negative-placement.md) transfer: freeze one witness on each occupied dyadic tuple, then separate only the original signed order and even tests, not the route producing the witness. The remaining SW, coprimality and presieve arguments are as in [E-correction §2](E-correction.md). For the small-axis statement at \(r=0\) only the finite theorem is intended; a SW transfer needs a fixed positive axis.

Accordingly replace .55 in (2) of that note by .6 for half price. Since \(.6/.154<4\), the same exact lower profile applies. This improves the paid correction, not the missing upper estimate on \(Y_0+Y_1\).
