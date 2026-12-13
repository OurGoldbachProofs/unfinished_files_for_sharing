# RG · How efficiently can a reflection error hide an autocorrelation?

**Working solved problem.** Let N be odd, N≥5. On G=Z/N take nonnegative real f,g of equal mass and equal sums of squares. Use the counting convention
\[
 R_f(s)=\sum_x f(x)f(s-x),\qquad D_f(t)=\sum_x f(x)f(x+t),\qquad \|F\|_2^2=\sum_x |F(x)|^2.
\]
Find the best constant in
\[
 |D_f(2)-D_g(2)|\le C_N\|R_f-R_g\|_2 .
\]
Characterize equality, decide which N permit equality of nonzero numerator with indicator functions, and determine if the ratio for indicators can nevertheless approach the limiting sharp constant as N tends to infinity along some sequence.

## 1. Orthogonality and sharpness
Write C for the autocorrelation difference and H for the reflection difference. At each frequency, writing z,w for the unnormalized Fourier coefficients of f,g,
\[
 |\widehat H|^2-|\widehat C|^2=|z^2-w^2|^2-(|z|^2-|w|^2)^2=4(\Im z\bar w)^2.
\]
So C is no larger in norm. It is even, with C(0)=0 and total zero. If a=C(2), Cauchy gives
\[
 \|H\|_2^2\ge 2a^2+4a^2/(N-3),\qquad C_N=\sqrt{(N-3)/(2(N-1))}.
\]
Equality requires and suffices that every z times conjugate w be real and that C equal −2a/(N−3) on all residues except 0 and ±2. This also covers a=0. To attain the bound let T be this even profile with a=1, T(0)=0. Set f+g=1+1_{0} (the 1 is constant), f−g=εT with 0<ε≤1. Then f,g are nonnegative even, their mass and energy constraints follow by dotting T with 1 and 1+1_{0}; C=H=εT by convolution.

## 2. Binary rigidity
By swapping and complementing both sets if necessary, assume a>0 and common cardinal m≤(N−1)/2. Complementation preserves both differences since both masses match. Integrality forces a≥(N−3)/2. The first set has at most m−1 adjacent occupied edges around the cycle of step 2 (it is proper nonempty and 2 is a generator), so m=(N−1)/2 and a=m−1. That set must be a single run of length m; the second set must have no adjacent pair. Its m intervening gaps contain m+1 vacant sites, so it is every other site apart from one extra vacancy.

Index in step-2 units. When m≥3, the lag 3 has D_f=m−3 and D_g=1: after rotation, the second set has sites 0,2,...,2m−2 and 2(i−j)=3 mod 2m+1 forces i−j=−(m−1). Hence m−4=−1, i.e. m=3. At m=2 take the symmetric sets {±1/2} and {±1} modulo 5; at m=3 take {−1,0,1} and {−2,0,2} modulo 7. They are even and have C(±1)=m−1 in these units, with C=−1 off 0 and ±1, as required.

## 3. Binary asymptotic construction
Take N=3p with p>3 prime, p≡1 mod 4; arbitrarily large such primes follow by considering the odd divisors of one plus the square of twice a product of prescribed primes. Use CRT coordinates (i,x) modulo 3,p in the original units. Write χ for the quadratic character with χ(0)=0; χ is even. Define
\[
 U(0,x)=χ(x),\quad U(±2,x)=0;\qquad V(0,x)=1_{x=0},\quad V(±2,x)=χ(x∓2)+1_{x=±2}.
\]
Exactly one of U,V takes a value ±1 at each point, and U has zero sum. Thus f,g=(1+V±U)/2 are indicators of equal size. Both are even, so C=H=U*V. The zero layer is χ and the other two layers are
\[
 C(±2,x)=p\,1_{x=±2}-1+χ(x∓2).
\]
Indeed the nonzero-shift autocorrelation of χ is −1 by substituting y/(y+d) for y away from the pole, while the zero shift gives p−1. Thus a=p−1, and except at the two marked sites all values are bounded by 2. The ratio tends to 1/√2.

## 4. Use and scope
On an integer interval embedded with no wraparound into a larger odd cyclic group, the first Fourier identity and evenness still give \(\|H\|_2^2\ge 2|C(2)|^2\) without either matching constraint. Thus a weighted twin-pair gain of order X requires a reflection discrepancy of order X in counting norm. Pointwise Goldbach estimates with arbitrary inverse log savings need not be this sharp in aggregate. This is a test for transfer arguments, not an inference of primality or of twin pairs. The CRT construction has fixed high density and supplies no rough arithmetic support.
