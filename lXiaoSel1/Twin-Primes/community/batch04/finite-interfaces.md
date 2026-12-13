# Two finite interfaces

Both are local paper candidates. Their proofs are independent of the conjectural arithmetic estimates. A Lean signature or site check has not been performed.

## NS · Sharp three-slot criterion for even-prefix lists

For \(0<a\le1/5,\ 0\le r\le1/3\) put \(u=\min(a,3/20)\). Consider any finite decreasing (not necessarily strictly) list of positive reals \(v_i<a\) with \(\sum_{i\le j}v_i+2v_j\le3/5\) for every positive even index j, indexed from one. Partition the indices into three groups of sums \(x,y,z\), with empty groups allowed. Prove that **every** such list permits
\[
 x\le r,\qquad 2r+y+2z\le1,\qquad 2r+5y+2z\le2
\]
if and only if
\[
             r\notin(2/5-2u,u)\cup(2/5-u,2u).
\]

[Complete proof of the main packing argument and both counterfamilies](negative-slots.md); [cutoff classification](negative-cutoff.md). The necessity uses the original inequalities: the first group need not be full. The sufficiency proof reduces the hard part to at most five large entries but must permit repacking. For instance a large entry not fitting the first slot when \(r=.15\) cannot be forced into it. The grid program independently enumerates the possible partial group loads and four failed placements. Its use of denominator 120 in the small regression cases is not an assumption on the variables. For \(a\le2/15\) all axes are good, exactly what is needed to handle the true input with cutoff .132 in [the two-bit application](rough-neighbours.md).

## CH · Rigidity and gap for a shifted character average

Let \(m\ge2\) and \(\chi:(\mathbb Z/m\mathbb Z)^\times\to\mathbb C^\times\) be a group homomorphism. On the nonempty residue set \(R=\{x\bmod m:(x(x+2),m)=1\}\) put
\[
 D_m(\chi)=\frac1{|R|}\sum_{x\in R}\chi(x+2)\overline{\chi(x)}.
\]
Let \(\chi_3,\chi_4\) be the nonprincipal characters of units modulo 3 and 4, respectively, lifted to modulus m **only if the respective modulus divides m**. Prove the four possible exceptional multipliers:
\[
 D_m(1)=1,\quad D_m(\chi_3)=D_m(\chi_4)=-1,\quad
 D_m(\chi_3\chi_4)=1
\]
where available. Prove \(|D_m(\chi)|\le1/3\) for every other character, prove sharpness, and determine which negative cases have fixed orientation \(\chi(x)=-1,\ \chi(x+2)=1\) for all \(x\in R\).

**Proof.** The set contains \(-1\). All character values have unit modulus by finiteness. By CRT the local characters multiply and the averages factor. At an odd prime power \(p^j\mid\mid m\), \(x\mapsto 1+2/x\) is a bijection from admissible x to the units outside the subgroup \(H\) congruent to 1 modulo p: given r there, \(x=2/(r-1)\) works. The local average is therefore
\[
 \begin{cases}
 1,&\text{principal},\\
 -1/(p-2),&\text{nonprincipal but trivial on H},\\
 0,&\text{nontrivial on H}.
 \end{cases}
\]
Indeed a nonprincipal character sums to zero by multiplication by a unit where its value differs from one, and the same applies on the subgroup. Also the full unit group has size \((p-1)|H|\). At \(2^j\) the case \(j=1\) is trivial. For \(j\ge2\) the odd x give \(1+2/x\) uniformly over the units congruent to 3 modulo 4: inversion permutes the odds and multiplication by 2 gives each permitted residue twice. This is the negative coset of the subgroup congruent to 1 modulo 4. Hence the average is zero unless the character factors through 4, in which case it is 1 or \(-1\) as claimed.

Multiplying shows the asserted alternatives and the bound. At modulus 5 every nonprincipal character gives \(-1/3\), proving sharpness. Modulo 3 every admissible x is 2 and \(x+2\) is 1, giving the required orientation. Modulo 4 both orientations occur, even with other prime power restrictions by CRT. Thus only \(\chi_3\), when available, has the indicated orientation. This completes the finite proof.

**Use and limit.** For a rough edge of [the arithmetic questions](arithmetic-targets.md), set \(\epsilon(n)=(-1)^{\Omega_1(n)}\), counting prime factors congruent to 1 modulo 3 with multiplicity. Then \((-1)^{\Omega(n)}=\chi_3(n)\epsilon(n)\). The first endpoint has \(\chi_3=-1\), the second \(+1\). Consequently equal endpoint parities become **different** colours \(\epsilon\); the odd endpoint test becomes a one-sided difference of the two oriented colour means. This is an exact change of variables. The uniform finite average is not a model for the actual residue distribution of prime factors on those edges. In particular the \(1/3\) estimate cannot be multiplied by an uncontrolled rough count to prove either target.
