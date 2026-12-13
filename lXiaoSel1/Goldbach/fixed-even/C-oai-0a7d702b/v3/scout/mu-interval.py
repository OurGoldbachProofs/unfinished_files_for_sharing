"""Rigorous rational enclosures for the symmetric simplex sums, using integers only."""
from fractions import Fraction as R

H = 200_000
a = H * 1515 // 10_000
K = 10**14
assert H * 1515 == a * 10_000 and (H-a) % 2 == 0

def ceildiv(n, d):
    return -(-n//d)

# lo[k][i]/K and hi[k][i]/K enclose F_k throughout the open mesh cell.
lo = {1: [K*H//(i+1) if i >= a else 0 for i in range(H)]}
hi = {1: [ceildiv(K*H, i) if i >= a else 0 for i in range(H)]}
atone = {}
for k in range(2, 7):
    L = [0] * H
    U = [0] * H
    s = t = 0
    for i in range(a, H):
        L[i] = k*s//(i+1)
        t += hi[k-1][i-a]
        U[i] = ceildiv(k*t, i)
        s += lo[k-1][i-a]
    atone[k] = (R(k*s,K*H), R(k*t,K*H))
    lo[k],hi[k]=L,U

def cross(k, j, u, v):
    return tuple(R(sum(T[k][i]*T[j][H-1-i] for i in range(u,v)),K*K*H)
                 for T in (lo, hi))

def combine(*terms):
    return tuple(sum(c*pair[idx if c>0 else 1-idx] for c,pair in terms)
                 for idx in (0,1))

h=H//2
B3=combine((1,(1,1)),(-R(1,3),atone[3]),(1,cross(2,1,2*a,h)))
I5=combine((R(1,120),atone[5]))
J=combine((R(1,6),cross(2,3,h,H-3*a)))
C=combine((1,B3),(-18,I5),(2,J))
for label,pair in [('B3',B3),('I5',I5),('J',J),('C',C)]:
    print(label, int(pair[0]*10**9//1), int(-(-pair[1]*10**9//1)), 'units 1e-9')
assert C[0] > R(1,1000)

