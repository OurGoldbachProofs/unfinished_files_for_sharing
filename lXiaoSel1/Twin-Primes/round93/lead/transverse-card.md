# R92c + R93a reproduction card

Run **py -3 -B round93/lead/transverse93.py**, SHA-256 6C57F3A8…, from the report root. All checks use integers and rational intervals. They test arithmetic identities, not the asymptotic estimate.

## A dense shifted-product mode on true lists

Use the same beta-zero true lists and character conventions as the [R92b card](../../round92/lead/iteration-card.md), \(X=2^{21},p=257,m=256\). The 3,968 edges E have \(i-j=2\bmod4\) and \(i+j\ne0\bmod4\), so both i,j are even. On \(s=2i+3j\bmod m\) prescribe
\[
 w_s=p^{-1/2}\chi^s(2)g_1(s)g_3(2s).
\]
All 256 labels are nonzero by the independent splitting-field product test (also by the Gauss-sum magnitudes). The normalized transform in [R92c (2)](../../round92/lead/transverse.md) includes an additional factor \(p^{-1/2}\) here, which is essential to the application of (4). More precisely this is **the product from (2) times** \(p^{-1/2}\), not a rescaling of the given inputs. Let D(t) be the unnormalized sum on E, inserting \(\chi^s(3^t)\) but no product, with the original signed list doubled. As in R92b each D(t) is a uniquely lifted integer, with \(D(t)=D(t+128)\). Compute the 257 signed integers
\[
             A_j=\sum_{x,y\in G:x+3y=j}D(\log_3(2xy^2)).
\]
Group only **after** lifting. They are even under \(j\mapsto-j\); \(A_0=0\). The two gap signs agree since the quotient is even. The signed sum on each orientation, still **before** inserting the two logs, is
\[
 \frac{\sum_j A_j e_p(j)}{2m^2p\sqrt p}
          \ \in [-614.286926846935,-614.286926846934].
\]
The factor \(2m^2\) comes from the R87a convention; the last \(p\sqrt p\) is exactly the two Gauss normalizations and the additional weight. The array digest (comma-separated decimals) is 9521fcfc922088916f095bd87f3e837eee3d1b31bcbf7bd1bc50c05564d3aab8. The check uses the earlier cosine enclosures and surrounds \(10^{50}\sqrt p\) by successive integers. Neither this value nor its sign is a statement on the integrated unweighted remainder.

## Compact-group identities

For [wild §2](wild.md) take the Heisenberg group over \(\mathbb F_{17}\) with multiplication correction \(xy'\) in the third coordinate and \(\sigma(x,y,z)=(3x,y,3z)\). On its x-quotient use the additive character of coefficient \((t3^k)^2+(t3^k)^{-3}\). Test \(k=1,\ldots,6\) and slopes \(0,1,-1\). There are 120 admissible (start, ordered increments) triples of differences with each increment nonzero. The coefficient of \(t^2\) is always nonzero, while cancellation with the other monomial excludes 12 of 16 nonzero t. The test verifies both the product formula and each direct difference. In addition, for a Cauchy step at first slope 1, increments 4 and −3, and nonlinear phase functions on the two remaining slots, the original and transformed phase histograms agree on all \(2\cdot17^3=9826\) group inputs. This toy checks sign, base point and change of variables only; it does not simulate wild inertia.
