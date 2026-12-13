"""Rational bounds for the prime-free comparison at nu=3/20."""
from fractions import Fraction as F
M, K = 600000, 10**15
m, h = M*3//20, M//2
ceil = lambda a,b: -(-a//b)
lo = {1:[0]*m+[K*M//(i+1) for i in range(m,M)]}
hi = {1:[0]*m+[ceil(K*M,i) for i in range(m,M)]}
end = {}
for k in range(2,6):
    x = y = 0
    bottom, top = [0]*M, [0]*M
    for i in range(m,M):
        bottom[i] = k*x//(i+1)
        y += hi[k-1][i-m]
        top[i] = ceil(k*y,i)
        x += lo[k-1][i-m]
    end[k] = (F(k*x,M*K), F(k*y,M*K))
    lo[k],hi[k]=bottom,top

def cross(t,i,j,l,r):
    return F(sum(t[i][a]*t[j][M-a-1] for a in range(l,r)),K*K*M)

Bmin=1-end[3][1]/3+cross(lo,2,1,2*m,h)
Bmax=1-end[3][0]/3+cross(hi,2,1,2*m,h)
Imin=end[5][0]/120
Jmax=cross(hi,2,3,h,M-3*m)/6
low2=high3=low4=0
for i in range(M//4,M-4*m):
    b=max(m,h-i-1)
    B=max(m,h-i)
    d2=max(0,M-i-1-2*B-2*m)
    d3=max(0,M-i-3*b-m)
    d4=max(0,M-i-1-4*B)
    low2+=K*M*256*d2**3//(24*(i+1)*(M-i)**4)
    high3+=ceil(K*M*d3**3,36*i*b*b*m*(b+d3))
    low4+=K*M*256*d4**3//(144*(i+1)*(M-i)**4)
V0min=Imin-Jmax/2+F(low2-high3+low4,K)
tmax=Bmax/(6*V0min)
pair=F(7,10)*F(hi[3][7*M//10],2*K)
single=F(17,20)*F(12*hi[2][17*M//20]+9*hi[4][17*M//20],24*K)
for key,n in [('Bmin',Bmin),('Bmax',Bmax),('Imin',Imin),('Jmax',Jmax),('T2min',F(low2,K)),('T3max',F(high3,K)),('T4min',F(low4,K)),('V0min',V0min),('tmax',tmax),('pair',pair),('single',single)]:
    print(key,n.numerator*10**10//n.denominator,'floor units of 1e-10')
assert 0<Bmin<=Bmax and V0min>0 and tmax<F(298,100)
assert pair<F(95,100) and single<2
