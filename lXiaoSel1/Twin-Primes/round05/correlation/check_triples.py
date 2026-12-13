"""Exact integer lower sum for the first-failing Rosser triples. No primality experiment."""
K = 4000
assert K % 200 == 0
precision = 10**18
by = [0, 0, 0]
ncells = [0, 0, 0]
min_slack = 2*K
for i in range(2*K//25, 7*K//40):
    for j in range(2*K//25, i):
        # i,j,k are lower exponents times K. Require i+j+3*k > .60 K.
        kmin = max(2*K//25, (3*K//5-i-j)//3+1)
        for k in range(kmin, j):
            P = (i+1,j+1,k+1)
            A, arm = 0, -1
            # B is in units 1/K; R, A in units 1/(2K).
            for a, r in enumerate(P):
                B = sum(P)-r
                R = min(K-B, 2*K-5*B)
                if R*3 <= 2*K or R <= 4*r:
                    continue
                if R-2*r > A:
                    A, arm = R-2*r, a
            if A <= 4*(k+1):
                continue
            assert A <= 8*(k+1)
            # D=A/(2K); beta=(k+1)/K.  G >= 4(D-2 beta)/D^2.
            # The three harmonic masses are >= 2/(2j+1), etc.
            num = 64*K*(A-4*(k+1))
            den = A*A*(2*i+1)*(2*j+1)*(2*k+1)
            by[arm] += precision*num//den
            ncells[arm] += 1
            min_slack = min(min_slack,i+j+3*k-3*K//5)
print("ordered retained cells by single-prime arm",ncells)
print("floored lower sum by arm",by,"units",precision)
print("certified lower sum",sum(by),"/",precision,"minimum first-failure gap",min_slack,"/",K)
assert sum(by)*100000 > 364*precision
