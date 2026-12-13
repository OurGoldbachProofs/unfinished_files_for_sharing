# FR · A sharp finite reserve for continuing an even-test list

**Local finite theorem.** The capacity split is allowed to depend on the list. It is not one fixed split for all input. No analytic estimate enters the proof.

Let \(D>0,\ 0<r\le D/2\), and \(A,B,C,H\ge0\) with \(A+B+C+H=D\). For any \(t\in[0,H]\) there are three bins of capacities
\[
             A,\quad B+t,\quad C+H-t .
\]
A list is a finite nonincreasing sequence of positive real numbers with \(v_1\le r\) whenever nonempty and
\[
       S_j+2v_j\le D\qquad(j\ \text{even}),\qquad S_j=\sum_{i\le j}v_i.
\]
A list fits if there exist a choice of t and an assignment of each item in full to a single bin such that no load exceeds its capacity.

## 1. Problem and result

For an integer \(k\ge1\), find the smallest universal ratio \(h_k\) such that for **all** data with \(H\ge h_kD\), it suffices to check lists of length at most \(2k-1\) in order to know whether every list fits. Give a finite, exact test using only closed intervals for the case \(k=2\).

The answer is
\[
                   h_k=\frac{1}{2k+2}.                                      \tag{1}
\]
Moreover, at this reserve **every feasible placement** of the first \(2k-1\) items extends to the whole list, possibly changing t, without moving those items. This last assertion is used in the proof but is not required for the counterexample.

## 2. Extension

Every admissible list has the square-prefix inequalities \(S_{j-1}+2v_j\le D\): use the first-item cap, the actual even test at an even index, and the preceding even test and descent at an odd index greater than one. Hence once all loads are in two bins of total capacity D, any fitting placement of a prefix extends greedily. If both residual capacities were strictly below the next item, then their sum would contradict the square-prefix inequality.

Suppose a prefix fits, with loads \(a,b,c\), and every unplaced item is at most H. If \(b\ge B\), set \(t=b-B\). This freezes the second bin exactly and can only increase room in the third compared with the witnessing split. The two still active bins have enough room by the preceding argument, counting the frozen load in the used prefix. Likewise if \(c\ge C\), freeze the third.

Otherwise combine the second and third bins temporarily into one bin of capacity \(B+C+H\). Use the two-bin rule to put all remaining items in bin one or the combined bin. Keep both old groups untouched. Move new items of the combined bin to the second bin until its load reaches B or there are no more. In the first case that load is at most \(B+H\), so choose t to make it exact; the combined budget then accommodates everything else in bin three. In the second case \(t=0\) suffices. Equality at a boundary never requires an extra item.

If the list has a \(2k\)-th item it is at most \(D/(2k+2)\) by the even test and descent. Thus (1) is sufficient. This proof needs no separate assumption on the number of items.

## 3. Sharpness

For each \(0<\epsilon\le1\) take
\[
 D=2k+2,\qquad r=1,\qquad H=1-\epsilon,\qquad
 A=1-\epsilon/4,\qquad B=\epsilon/2,\qquad C=2k+3\epsilon/4 .
\]
The third bin can take **all** lists of length at most \(2k-1\). But \(2k+1\) copies of 1 form an admissible list: the last even test is an equality. Neither bin one nor bin two can take a single 1, and the third never has capacity above \(2k+1-\epsilon/4\). This proves necessity for every smaller proposed ratio.

## 4. Exact interval test when \(H\ge D/6\)

For \(0\le s\le r\), let \(q(s)=\min(s,(D-s)/3)\). Every admissible triple with first item s is coordinatewise bounded by
\[
                      (s,q(s),q(s)).
\]
Conversely this triple is admissible for positive s; shorter lists are covered by appending zeros for the comparison. For each of the \(3^3\) assignments, form the three loads \(a,b,c\). The exact conditions are
\[
 a\le A,\quad b\le B+H,\quad c\le C+H,\quad b+c\le B+C+H.                 \tag{2}
\]
Indeed a split exists precisely when \(\max(0,b-B)\le\min(H,C+H-c)\), besides the first constraint. On each of \([0,D/4]\) and \([D/4,r]\), intersected with \([0,r]\) where appropriate, these tests cut out a closed interval, possibly empty or a point. Merge the at most 54 intervals. All lists fit if and only if the union covers \([0,r]\), by (1). One must not replace this union by the envelope between its two extremes. For \(H\ge D/4\), the shorter exact test is simply \(r\le\max(A,B+H,C+H)\).

## 5. Why this is a different question

In [NS](../batch04/negative-slots.md) the initial list had fixed total level .6 and a particular one-parameter curve of outer capacities. The question here permits arbitrary preloads, asks how much of a movable reserve reduces an infinite family to a specified prefix length, and gives a sharp *uniform* threshold for each length. It does not infer infeasibility for a specific smaller-reserve instance from a universal counterexample. The distinction matters after three or five real labels have already been forced into slots. The one-item test can let a remaining large factor choose its own bin and only then fix the split; a frozen-bin certificate chooses before seeing it.
