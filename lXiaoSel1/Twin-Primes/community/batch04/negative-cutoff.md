# NS continued · The two forbidden intervals shrink with the cutoff

This completes [NS](negative-slots.md) as **one** finite theorem, not a second variant for the task list. Keep its hypotheses and notation, except that \(v_1<a\) with any fixed \(0<a\le.2\). Put \(u=\min(a,.15)\). Then **every** such list is feasible at r exactly when
\[
              r\notin (.4-2u,u)\ \cup\ (.4-u,2u).                 \tag{1}
\]
An interval with left endpoint at least its right endpoint is empty. In particular for \(a\le2/15\) there are no forbidden axes in \([0,1/3]\). For \(a\ge.15\), NS already proves (1): its examples only require b approaching .15 from below. For \(a<.15\), any nonempty bad interval in (1) forces \(a>2/15\). The same counterexamples with b approaching a from below work: the first needs \(b>\max(r,(.4-r)/2,2/15)\), the second \(b>\max(.4-r,r/2,2/15)\).

## The remaining positive cases

Suppose \(a<.15\). Use the same two bins r and \(R=.6-r\), the two splitting rules of NS §2, and call entries over \(1/15\) large. We assume immediately that R does not contain a triple of large entries of sum at most \(4/15\), or we are done. When there are at least three large entries in R, NS §2 then gives at most five globally. In this situation, writing A,B for the largest two in R, if \(A+B>4/15\) and there are at least four **globally**, the following observation will be used: when R has at least four, A plus its smallest large entry C belongs to \([.2,4/15]\). Indeed \(A>2/15\) and \(C>1/15\), while \(A+C>4/15\) would force \(A>11/60\) from \(A+5C\le.6\). When R has just three and the first bin contains \(v_1\), even \(A+B>4/15\) is impossible: \(S_3>.4\) would contradict the fourth large entry.

* If \(r<a\), (1) forces \(r\le.4-2a\). Greedily try the first bin before R on each large entry. Since \(R-.2\ge2a\), with at most three large entries in R we may give A to y and the rest to z. With four or five, the observation deals with \(A+B>4/15\); if \(A+B\ge.2\) and at most \(4/15\), use that pair. For \(A+B<.2\) put the pair in the first group of rule 2. Two more fit the second group. If three more are present, they are each below .1, and \(r\le.1\) since \(v_2<.1\), so if \(r>.1\) the priority rule would have assigned \(v_2\) or an earlier entry to the first bin (all five large entries are in R). Thus \(R-.2\ge .3\) covers them.
* If \(a\le r\le.4-a\), put \(v_1\) in the first bin and complete greedily. Two large entries in R pose no issue, since \(R-.2\ge a\). For three or four in R the observation and the two splitting rules settle every case except \(v_2+v_3<.2,\ v_4+v_5>.4-r\), with those four in R. This forces \(r>.2\). Put \(v_4,v_5\) in the first bin, \(v_2,v_3\) in the first group of rule 2 and \(v_1\) in the other.
* If \(r>.4-a\), then \(r\ge2a\). For \(r\ge.3\) use NS directly. Otherwise put \(v_1\) in R and \(v_2,v_3\) in the first bin where present, stopping at the end of the large entries. Complete greedily. A pair in R has sum at most \(4/15\): the larger is \(v_1\), the smaller at most \(v_4\), and \(v_1+v_4>4/15\) would force \(v_1>11/60\). With three or more in R, there can only be the triple \(v_1,v_4,v_5\). Use the largest two if their sum reaches .2; otherwise the third is \(<.1<R-.2\), so rule 2 applies.

Finish every repacked prefix by the same greedy argument and split R as in NS. Only the original two bins need respect the prefix tests during the construction. This completes (1).

## Both rows of the signed auxiliary-free estimate

In the [unit case](E-correction.md) the true input has a mark of limiting exponent in \([.132,.245]\). For \(\lambda_0<1\) sufficiently close to 1, \(.132/\lambda_0<2/15\). Apply (1) with cutoff \(2/15\) and use the same slack, axis and separated-weight proof as NS §5. The lower level is now .6 in the limit even for axes below .15. Its sieve ratio \(.6/.132>4\) requires a **lower bound**, not the formula valid through 4. From \((sf(s))'=F(s-1)\ge2e^\gamma/(s-1)\) for \(s\ge2\), obtained by integrating \((tF(t))'=f(t-1)\ge0\) for \(t\ge3\), it follows that \(sf(s)\ge2e^\gamma\log(s-1)\) throughout. This is the same linear sieve normalization as in [R13 §5](../../round13/sieve/rosser-sign.md).

Thus in both rows replace only the lower multiplier \(2\log(d/a-1)/d\) of [E-correction](E-correction.md) by \((10/3)\log(.6/a-1)\). The upper marked prices remain separate and unchanged. The upper bound direction and the error order in the earlier proof do not change. The directed check uses the same marked prices; its resulting lower correction coefficients are 4.45286 and 2.15197. With the same G and mass bounds, this gives
\[
 b_X\ge
 \begin{cases}
 6.18552c_X-3.440591-Y^\circ+o(1),&\text{half},\\
 3.925746c_X-1.113737-Y^\circ+o(1),&\text{unit}.
 \end{cases}
\]
In particular the first row gives \(b_X\ge7.21582-Y_0-Y_1+o(1)\), with both composite estimates still open. This replaces, not augments, the previous gates.

**Checks.** The same script enumerates 1,467 admissible large lists on the grid of denominator 120, using the least grid cutoff above their first entry (the good-axis set shrinks with the cutoff). It tests 51,767 list-axis combinations by independent partial-state enumeration, not by the case proof. For four bad axes the 403-entry examples have true deficit \(\epsilon=.6-\sum v_i\); one may use \(Y\le4/15+2\epsilon/3,\ Z\le.4-r+2\epsilon\) directly in (1) of NS. These calculations are regression tests, not the proof over real inputs.
