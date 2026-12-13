"""An interval certificate for the switched obstruction. CPython 3, standard library."""
from fractions import Fraction as F
M,K = 400000,10**15
nu,delta = F(14868,100000),F(1,10**6)
m,h = int(M*nu),M//2
assert F(m,M)==nu
ceil = lambda a,b: -(-a//b)
lo = {1:[0]*m+[K*M//(i+1) for i in range(m,M)]}
hi = {1:[0]*m+[ceil(K*M,i) for i in range(m,M)]}
end = {}
for k in range(2,6):
    x=y=0
    bottom,top=[0]*M,[0]*M
    for i in range(m,M):
        bottom[i]=k*x//(i+1)
        y+=hi[k-1][i-m]
        top[i]=ceil(k*y,i)
        x+=lo[k-1][i-m]
    end[k]=F(k*x,M*K),F(k*y,M*K)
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
Umin=Imin-Jmax/2+F(low2-high3+low4,K)
half=F(1,2)
Bnew=Bmax+delta*(half+delta-2*nu)/nu**3
Unew=Umin-10*delta*(half-2*nu)*(half+delta-3*nu)**2/(240*nu**5)
t=Bnew/(6*Unew)
p=M-2*m
q=M-m
pair=F(p,M)*t*F(hi[3][p],6*K)
single=F(q,M)*(F(hi[2][q],2*K)+3*t*F(hi[4][q],24*K))
for title,n in [('Bmin',Bmin),('Bmax',Bmax),('Umin',Umin),('Bnew_max',Bnew),('Unew_min',Unew),('t_max',t),('pair_max',pair),('single_max',single)]:
    z=n*10**12
    print(title,z.numerator//z.denominator,ceil(z.numerator,z.denominator),'units of 1e-12')
assert Bmin>0 and Unew>0 and t<F(244,100)
assert pair<F(82,100) and single<2
