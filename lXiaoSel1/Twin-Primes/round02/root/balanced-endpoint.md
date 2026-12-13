# R2 independent check: nearly balanced semiprime endpoint

Fix an even primorial W, define Lambda_W(n)=(W/phi(W))*1_{(n,W)=1}, L=log X, and fix 0<delta<=1/10. Sum over primes q<=r with X<qr<=2X and q>X^(1/2-delta). The sums weighted by Lambda(qr+2) and by Lambda_W(qr+2) are both O(delta X/L)+o_{W,delta}(X/L), with an absolute leading implied constant.

For each odd prime q consider the forms r and qr+2. They have one forbidden root mod 2, two at odd ell!=q, and one at ell=q. The singular series is S2*(q-1)/(q-2), bounded uniformly in q. The dimension-2 Selberg upper sieve at a sufficiently small fixed power of X/q gives O((X/q)/log^2(X/q)) primes r on the original interval for which qr+2 is prime. The remainder in each congruence is at most the number of roots, permitting the power cutoff uniformly in q, and both forms exceed that cutoff. Prime powers cost O(sqrt(X) log^2 X): each value qr allows at most one pair of primes q<=r. For q<=sqrt(2X), multiplication by log(2X+2) therefore gives an upper bound O((X/L)*sum_q 1/q)+o(X/L).

For the model, q eventually exceeds all prime divisors of W. The fraction of reduced r residues for which qr+2 is coprime to W is the product over odd ell|W of (ell-2)/(ell-1), independently of q. Multiplying by W/phi(W) yields 2*product(1-1/(ell-1)^2)<=2. PNT mod fixed W up to 2X/q gives the same bound for the model. Mertens for primes gives sum_{X^(1/2-delta)<q<=sqrt(2X)}1/q=-log(1-2delta)+o(1)=O(delta)+o(1). Subtracting the two sums preserves the bound.

The limits are X first, delta second. This only removes a vanishing-width endpoint, not the broad interior, provides no sign cancellation, and does not certify a numerical coefficient for the current R2 budget. It helps isolate compact interior Type II requirements. Paper only; no Lean.
