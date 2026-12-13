# R11 / From a proved-source dense-set tool to actual prime matchings, with a movable gap

## Primary paper and proof-body chain

Pin: [openai/math, 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). Family 182. Only the [square-difference theorem, TeX lines 15–27](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/introduction.tex#L15-L27) is needed, not a result on prime-variable polynomial arguments.

* [lean/OAI/Combinatorics/SquareDifference/Main.lean:83–91](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/Combinatorics/SquareDifference/Main.lean#L83-L91), **OAI.SquareDifference.power_saving**: ∃c,C real, c>0, ∀N natural ≥1, ∀ finite sets of integers A⊆[1,N] having no positive square difference, |A|≤C N^(1−c). May shrink c to lie in (0,1/2). No algorithmic value of the constant is assumed.
* Proof use, not imports: line 87 invokes **OAI.SquareDifference.nat_power_saving** (same file 21–52), line 90 instantiates it with N and natTranslate A={a−1 : a∈A}, using the subset and square-difference hypotheses; line 91 transfers cardinality. The natural theorem chooses a threshold P at 24, and at 25–26 applies **OAI.SquareDifference.uniform_functional_decay** [UniformInduction.lean:28–34](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/Combinatorics/SquareDifference/UniformInduction.lean#L28-L34) with ps=smallPrimes P, its injectivity and product ≥2. This internal lemma needs an injectively indexed finite family of primes with product ≥2 and gives a,D with a>0 and D≥1 before N and all further families satisfying SourcePrimeHyp ps p N. Main lines 34–36 supply p=largePrimes P N and actualPrime_hyp P hP hpt N, then the translated set and its square-free-difference proof. Lines 39–42 compare to setFunctional_density and take the finite-tuple root. No free assumption about primes in arithmetic progressions is used in our transfer.
* These are declarations with proof bodies. The manifest lean/ComparatorChallenges/SquareDifference.json points to this solution module; permitted axioms propext, Quot.sound, Classical.choice. This is source inspection, not a kernel replay. The deductions below are ours on paper conditional on accepting that source theorem; no priority claim.

## Matching and a stronger edge count

Let I=(X,2X] and L=log X. Choose a fixed real A>1/c, Y=⌈L^A⌉. For **every** positive d≤X/(2Y) form the graph on the primes in I with edges at differences
\[
                    2d k^2,\qquad 1\le k<\sqrt Y .
\]
The following bounds hold separately for every d, with constants independent of d. The same primes can be used for different d; this is not a simultaneous edge-disjoint packing across different d.

Partition the integers of I by residue modulo 2d and cut each resulting progression into consecutive blocks of at most Y elements, full except for a final remainder. There are at most (X+1)/Y+2d blocks. Inside each block send the integer at position j to j∈[1,Y]. An independent subset of the graph maps to a square-difference-free set in each block: any square difference of positions is at most Y−1 and creates exactly the required edge. Apply the theorem with N=Y, *including to partial blocks*. Thus the independence number is
\[
 \alpha\le C\{(X+1)/Y+2d\}Y^{1-c}\ll X/Y^c=o(X/L).
\]
Take any maximal matching. Its unmatched vertices are independent. By the ordinary prime number theorem, there are (1/2+o(1)) X/L disjoint pairs for each d, uniformly. In fact for **every** subset of M integers of I the matching size is at least (M−O(X/Y^c))/2. The special range d≤X exp(−√L/(2 log log L)) is therefore covered.

Also let e be the total number of graph edges and M the vertex count. In a random ordering, the vertices earlier than all their neighbors are independent, so α≥Σ_v 1/(1+deg v)≥M²/(M+2e). Applying this to all primes gives
\[
 \sum_{1\le k<\sqrt{Y}}\#\{p\in I:\ p,\ p+2dk^2 \in I\cap\mathbb{P}\}
       \gg X\,Y^c/L^2 .
\]
Even the trivial bound M per k implies ≫Y^c/L distinct k occur. One can erase any o(Y^c/L) prescribed k's at no leading-order cost **in this lower bound**.

## Exactly why this does not give twins

There is no reason k=1 occurs at d=1. In fact the primes in I congruent to 1 modulo 4 have size ∼X/(2L) by the classical fixed-modulus prime number theorem. They still meet the matching and edge-count bounds (with the smaller M) but every possible k at d=1 is even. This also shows why mere density, local-to-global square lifting and the matching principle do not force an edge on the desired slice. Finally, this is a lower bound for a **positive** edge count. It does not give an upper bound for the signed off-diagonal in [the determinant-two mean square](../../round10/literature/determinant-two-liouville.md); at most it applies to the sets of a given sign. The exponent of L depends inversely on a possibly very small c. It is neither a numerical gap claim nor an improvement over known bounded-gap results on unrestricted pairs.
