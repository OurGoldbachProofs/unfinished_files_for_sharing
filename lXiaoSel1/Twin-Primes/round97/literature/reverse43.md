# R97-L3d · LD43 joint revaluation

Use the real shifted-prime sample of [L3](reverse.md), \(h=\pm2\) each separately, H as there. The price is still for \(U_{1/V}+E_X+Q_X\) of B32 §3 (6), i.e. F on squarefree two- and three-prime n with \(1/V<\log_XP^-(n)\le1/7\), plus the two pair-only allowances. This replaces [L3c](reverse42.md) on the **same terms**, not an additional subtraction. The new input [LD43 §§1–3](../long-divisors/branch.md) keeps LD42's retained test, its Y cutoff and its three-factor partial credit on the quotient. Only the sieve placement for the unit and singleton changes. Thus the eligibility proof in L3c still applies without change. In particular we use *one* combined minimum across the k prime and semiprime alternatives, never both receipts on one row.

[reverse43.py](reverse43.py) changes only the price import and entry hash in [reverse42.py](reverse42.py); the LD43 ledgers are read, not regenerated. In the order M/I/II, each of the 4494 choices on \([.025,.132)\) stays within .568/.568/.570 through .720. The same 185 clipped areas give lower floors \(1150041769,1149909271,1149678309\) in units \(10^{-12}\), booked only to \(10^{-10}\). Left are the hinge upper prices and right the new prices after the single allowed additional correction; M uses the original Maynard path, I/II the respective Li preprint inputs. All columns in units \(10^{-10}\).

|V|M|I|II|M reverse|I reverse|II reverse|
|--:|--:|--:|--:|--:|--:|--:|
|75|19138451761|19124018732|19081662346|19126951344|19112519640|19070165563|
|60|18616919124|18602832435|18560899431|18605418707|18591333343|18549402648|
|55|18382908849|18369103775|18327601240|18371408432|18357604683|18316104457|
|50|18097238873|18083859640|18043138332|18085738456|18072360548|18031641549|
|45|17752621343|17739860414|17700412357|17741120926|17728361322|17688915574|
|40|17319324923|17307470611|17269967777|17307824506|17295971519|17258470994|

These caps are not a twin lower bound. In particular nothing is carried over to [L7](sloping.md) or its signed high-order target.
