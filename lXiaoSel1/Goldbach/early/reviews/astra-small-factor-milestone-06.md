# Independent review of the small-prime-factor contribution

**Paper verdict — PASS using the previously reviewed Type I estimate. Finite algebra — PASS for the two imported identities.** Fix \(A>0\), even \(N\), \(x=N/2\), \(I=(x/2,x]\), and \(U=V=x^{.24}\). Set \(D=\lceil\max(4,A+2)\rceil\), then fix a sufficiently large \(L\ge1\) for Type I at \(D\). Use the same \(Q=(\log x)^L\) and its \(N\)-adapted \(w_h=\Lambda(N-h)-b_h^*\) throughout. Choose \(K>4e\) with \(E=K\log(K/(4e))>A+L+6\), then \(c=1/(400K)\) and \(z=x^{c/\log\log x}\). For all sufficiently large even \(N\), the reviewed estimate is
\[
\left|\sum_{\substack{h\in I\\P^-(h)\le z}}
 w_h\,\frac{(\mu_{>U}*\Lambda_{>V}*1)(h)}{\log x}\right|
\ll_{A,L}x/(\log x)^A .
\]
This marks the full product \(h\) and retains every original row. The complementary contribution with \(P^-(h)>z\) remains open. Frozen question · [Joined proof](../workers/check-small-factor-join-06/parent-answer.md)

**Uniform tail.** Write \(q=\log\log x,\ k=\lceil Kq\rceil,\ t=\#\{p\le z:p\mid h\}\). With \(F=1_{t>0}\) and \(H_k=\sum_{j=1}^k(-1)^{j+1}\binom tj\), the error vanishes at \(t=0\) and equals \((-1)^k\binom{t-1}k\) otherwise. For example \(t=2,k=1\) gives \(-1\). Expanding \(\binom tk\) over squarefree \(s\mid h\) and using \(\tau(sv)\le2^k\tau(v)\) gives
\[
\sum_{1\le h\le x}\tau(h)|F-H_k|
\le x(1+\log x)\frac{(2\sum_{p\le z}1/p)^k}{k!}
\le x(1+\log x)(\log x)^{-E}.
\]
Mertens' bound gives \(\sum_{p\le z}1/p\le2q\) eventually. The factorial counts all orderings, so no constant grows unaccounted for with \(k\).

**Signed application.** On \(I\), put \(M=\mu_{\le U}*\log,\ R=\mu_{\le U}*\Lambda_{\le V}*1\). The normalized long term equals \((\Lambda-M+R)/\log x\). Keep \(F\) on \(\Lambda\), using \(H_k\) only on \(M,R\). Both \(|M|,|R|\le\tau(h)\log x\), and the actual Ramanujan bound \(|c_d|\le\phi(d)\) gives \(|w_h|\ll(\log x)^{L+2}\). The tail thus costs \(O(x/\log^{A+2}x)\). Marked nonzero \(\Lambda(h)\) requires \(h=p^j,\ p\le z,\ j\ge2\). Its normalized contribution costs \(O(\sqrt{x}(\log x)^{L+2})\).

Each squarefree \(s\) in \(H_k\) occurs once and \(s\le z^k\le x^{.005}\) eventually. The true rows \(\operatorname{lcm}(s,a)\) and \(\operatorname{lcm}(s,ab)\) are at most \(x^{.245}\) and \(x^{.485}\). For fixed row \(d\) their multiplicities are at most \(\tau(d)^2,\tau(d)^3\), independent of \(k\). The first normalized logarithm has endpoint at most one and variation at most \(\log 2/\log x\), so interval partial summation costs at most twice the row maximum. The second coefficient has \(\Lambda(b)/\log x\le1\). Type I therefore covers both sums.

**Kernel evidence.** All nine input bindings and both source and log hashes matched. The 936-byte Vaughan source is byte-identical to its blob at `cfca400b13d78caf16cfe1deb947bc96a6cd0afc`. Its literal consumer type matches the declaration. Natural cutoffs represent the floors of the real cutoffs above. The Mathlib source at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` differs from its bound checkout only by 269 CRLF line endings. The compiled consumer checks the general alternating identity. The paper specializes it at \(n=t-1,m=k\) for \(t\ge1\). The runner differs from its predecessor by the directory string alone. Both recorded builds exited zero under Lean 4.36.0 `--trust=0`. Both target axiom lists are exactly `propext`, `Classical.choice`, `Quot.sound`. The tail, analytic Type I and their application above retain paper status. Bound inputs · Verification receipt

| Reviewed input | SHA-256 |
|---|---|
| Frozen question | 44072A167FDA24FAC6D3D81CB72EE0D8A4DFF83E47CA95B851358E256EAB4B57 |
| Joined proof | FC8468B8008918043AE0229A655CDE714225C17E43531C3B70680E7D31FAA4EA |
| Vaughan source | 5F5B60054FE184E9B3854ED52729860736232BEB9B95679C85DB4B1B5EA45BE6 |
| Literal consumer | B05D849493A840DAEE2DA5F93FFE787C1CE64C0A1815584400B64FCA6EB0C9A1 |
| Verification receipt | 4F78CB46407110952D9E66D2BB530AFC874B981EC86BBE8DE65149D456038692 |
