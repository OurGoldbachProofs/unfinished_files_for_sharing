"""R6 lower certificate for the two-prefix replacement and surviving triple refunds.
No floating point operations or prime experiments.  K is a fixed exponent grid."""
from fractions import Fraction as Q

K = 4000
scale = 10**18
assert K % 200 == 0

def h_bound(j):
    if j <= 300:
        return scale
    s = Q(j,100)
    x = (s-3)/(s-1)
    # I = 2 integral_0^x atanh(t)/(1-t) dt, nonnegative Taylor coefficients.
    I = 2*sum((x**m/m)*sum(Q(1,r) for r in range(1,m,2)) for m in range(2,23))
    logupper = 2*sum(x**k/k for k in range(1,23,2)) + 2*x**23/(23*(1-x*x))
    H = 1+I-s*logupper/(s-1)
    assert H > 0
    return int(scale*H)

h = [h_bound(j) for j in range(501)]
assert all(h[j]>=h[j+1] for j in range(500))
W = 200*K
pair, pcells = 0, 0
for i in range(2*K//25, 7*K//40):
    for j in range(3*K//50, i):
        # T_1 in (i/K,(i+1)/K], T_2 in (j/K,(j+1)/K].
        # A/W >= .6 - (T_1+T_2); C/W <= R(T_1+T_2).
        A = 100*(6*K//5-2*(i+j))
        C = 100*min(K-i-j-2,2*K-5*(i+j+2))
        if A >= C or C > 2*j*500 or 3*C <= W:
            continue
        assert A > 4*100*(j+1)
        assert i+j > K//5 and 15*(i+j+2) < 4*K
        pcells += 1
        # Integral of 2 H(D/v)/D^2 dD. Since v>=j/K, an upper s is D K/j.
        while A < C:
            k = max(300,A//(2*j)+1)
            E = min(C,2*j*k)
            assert E > A and k <= 500
            pair += (8*h[k]*W*(E-A))//(A*E*(2*i+1)*(2*j+1))
            A = E

# First-failure triples must survive the strongest earlier branch replacement.
triple, tcells = 0, 0
for i in range(2*K//25, 7*K//40):
    for j in range(2*K//25, i):
        kmin = max(2*K//25, (3*K//5-i-j)//3+1,
                   min(K-i-j, 2*K-5*(i+j))//6+1)
        for k in range(kmin, j):
            P = (i+1,j+1,k+1)
            A = 0
            for r in P:
                B = sum(P)-r
                R = min(K-B, 2*K-5*B)
                if R*3 <= 2*K or R <= 4*r:
                    continue
                A = max(A,R-2*r)
            if A <= 4*(k+1):
                continue
            assert A <= 8*(k+1)
            assert i+j+3*k > 3*K//5
            assert 6*k > min(K-i-j,2*K-5*(i+j))
            triple += scale*64*K*(A-4*(k+1))//(A*A*(2*i+1)*(2*j+1)*(2*k+1))
            tcells += 1
print("pair cells and credit",pcells,pair)
print("remaining triple cells and credit",tcells,triple)
print("total lower credit",pair+triple,"/",scale)
print("coarse cap ceiling units",3451873*10**12-pair-triple,"/",scale)
