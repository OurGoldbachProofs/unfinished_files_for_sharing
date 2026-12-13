# PC · The earliest sufficient prices in an ordered two-sided cover

**Finite paper theorem.** This is an order-theoretic replacement for charging a whole list at its maximum mark. The proof has no arithmetic hypotheses. The [integer application](prefix-debit.md) needs a separate distribution lemma.

## 1. Question

Let \(B:\mathbb N_0\to\mathbb R_{\ge0}\) be nondecreasing with \(B(0)=0\). Take \(0\le A_k\le B(k)\) and assume there is an integer \(r\ge1\) with \(A_r=B(r)>0\). For each length k choose a nonnegative price vector \((w_{k,1},\dots,w_{k,k})\) of sum \(A_k\). Write \(S_{k,i}=\sum_{h\le i}w_{k,h}\), including zero for \(i=0\). These prices are fixed before interleaving.

A shuffle preserves the internal orders of two lists of lengths k and l. As an entry of rank i in the first list is read, add \(w_{k,i}B(j)\), where j is the number of entries of the second list already read. Use the symmetric rule at an entry of the second list. Prove that the score is at least \(A_k A_l\) for every choice of lengths and shuffle **if and only if**
\[
                      S_{k,i}\le B(i) \quad(0\le i\le k).                  \tag{1}
\]
Find a single feasible family minimizing \(\sum_{i=1}^k w_{k,i}c_i\) simultaneously at every length k and for every nondecreasing real cost list \(c_1,\ldots,c_k\). Specify equality for a given list. Show by example why one cannot just discard the positive contact assumption from the converse.

The version for lengths through any fixed K is identical if \(r\le K\). Empty lists count, and ties in a real sorting key may be resolved **before** measuring the opposite prefix.

## 2. Proof

At state \((i,j)\) follow the product \(S_{k,i} S_{l,j}\). Its increment at an entry of the first list is \(w_{k,i} S_{l,j}\), at most the charge because of (1). The other increment uses the same inequality in the reverse order. The sum telescopes from zero to \(A_kA_l\). This handles zero prices, zero prefixes and empty lists too.

Conversely, read the first i entries of a k-list, then all r entries of the contact list, then the rest of the k-list. Its score is exactly
\[
                 A_r B(i)+(A_k-S_{k,i})B(r).
\]
Dividing the universal inequality by \(A_r=B(r)>0\) gives (1). No regularity of \(A_k\) in k is needed.

The maximal possible prefix at every rank is attained simultaneously by
\[
   S^*_{k,i}=\min(A_k,B(i)),\qquad
   w^*_{k,i}=S^*_{k,i}-S^*_{k,i-1}.                                     \tag{2}
\]
These prices are nonnegative, normalized and feasible. Summation by parts gives the exact excess
\[
 \sum_{i=1}^k (w_{k,i}-w^*_{k,i})c_i
  =\sum_{i=1}^{k-1}(S^*_{k,i}-S_{k,i})(c_{i+1}-c_i)\ge0.                   \tag{3}
\]
Equality holds exactly where every strictly positive cost increment has a saturated prefix. For strictly increasing costs the minimizer is unique, including the forced lengths zero and one.

For a failed converse without a positive contact, take \(B(1)=1,\ B(i)=4\) for \(i\ge2\), \(A_2=2\) and \(A_k=0\) otherwise. Use \(w_{2,1}=2,\ w_{2,2}=0\). This would pay only 2 when the two first entries appear before either last entry, so **that choice fails**. A working counterexample uses instead \(w_{2,1}=3/2,\ w_{2,2}=1/2\). For two length-two lists the three shuffles up to swapping the names have scores \(8,\ 4,\ 4\): in the alternating case they are \(3/2+1/2+2\), and when the second list finishes first they are \(3/2+1/2+2\) as well. Other lengths have product zero. All lower tests hold even though \(S_{2,1}=3/2>1\). The early choice \(2,0\) illustrates that the total alone does not suffice.

## 3. Price vectors in the two-prime test

Use
\[
                A_k=(k-2)_+/2,\quad B(i)=\binom i2/6 .
\]
The identity \(12(B(k)-A_k)=(k-3)(k-4)\) for \(k\ge2\), and the first two cases separately, give domination and contact at 3 and 4. In units of \(1/12\) the rows from length 3 through 6 are

| k | prices in increasing rank order | total |
|:--|:--|--:|
| 3 | 0, 2, 4 | 6 |
| 4 | 0, 2, 4, 6 | 12 |
| 5 | 0, 2, 4, 6, 6 | 18 |
| 6 | 0, 2, 4, 6, 8, 4 | 24 |

At a paid mark u the opposite pair of marks must lie strictly below u. A later paid rank has at least the previous available output pairs, so the price of the enlarged arithmetic upper is nondecreasing. This is the direction in (3). No claim of optimality is made for prices chosen **after** seeing the opposite row, or for a different cost involving its unexposed marks. The old largest-only charge has the right total and satisfies (1) but is the **latest**, not the earliest, policy. Charging everything at the first mark of a positive row fails even the contact shuffle with \(i=1\).
