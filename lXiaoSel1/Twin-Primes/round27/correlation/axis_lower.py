"""Exact-price change on one genuine axis. No prime correlations used for input.
Each L0 is an EXTERNAL uniform sieve lower term after the slot proof.
"""
from fractions import Fraction as F
assert __debug__
Q=10**14
def loglo(n,d):
    assert d<=n<=3*d
    u=n-d;v=n+d
    s=Q*u//v;r=0
    for j in range(25):
        r+=2*s//(2*j+1)
        s=s*u*u//(v*v)
    return r
a=F(53,200)
c2=F(loglo(147,53),Q)
# c3=2 integral_0^z artanh(t)/(1-t) dt.
z=F(41,147)
assert z==(1-3*a)/(1-a)
c3=2*sum(z**(2*i+j+2)/((2*i+1)*(2*i+j+2)) for i in range(14) for j in range(30))
assert c2>F('1.0201406732') and c3>F('.0975095226')
R=60000
assert (R%600)==0
def grid():
    A=R*53//200
    cells=[]
    for i in range(R//3,2*R//5):
        # d in units of 1/(5R), lower envelope.
        d=min(5*(R-i-1),2*R+3*i)
        L=10*R*loglo(d-5*A,5*A)//d
        ell=max(A,R-2*i)
        rate=loglo(max(ell,R-i-1-ell),ell)
        den=(i+1)*(R-i-1)
        cells.append((L,rate,den))
    return cells
def eval_points(cells,L0):
    assert Q%L0.denominator==0
    g2=g3=0
    for L,rate,den in cells:
        m=max(0,L-int(L0*Q))
        g2+=R*m//den
        g3+=R*m*rate//(den*Q)
    j2=L0*c2+F(g2,Q)
    j3=L0*c3+F(g3,Q)
    odd=F('3.21264')+F('.318693')   # R17 and batch04; see note
    print('level',float(L0),'uplifts',g2,g3,'in units of 1e-14')
    print('even,three,odd floor,odd fraction cap',*[float(x) for x in (j2,j3,L0+j3,odd/(odd+j2))])
    return (j2,j3,L0+j3,odd/(odd+j2))
if __name__=='__main__':
    cells=grid()
    for l0 in ('.87048','.8767367'):
        x=eval_points(cells,F(l0))
        assert x[0]>F('.88801205') and x[1]>F('.08488008') and x[3]<F('.799063') 
    assert x[0]>F('.90251868') and x[1]>F('.08789716')
    assert x[2]>F('.96463386') and x[3]<F('.79644816')