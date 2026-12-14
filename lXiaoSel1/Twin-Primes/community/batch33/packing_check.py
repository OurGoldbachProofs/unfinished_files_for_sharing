"""B33: directed constants and finite checks for packing.md. Python 3.
The analytic proof does not use this script as a proof of the infinite series.
"""
from fractions import Fraction as F
from center_check import ln,show

assert __debug__


def prices():
    c0,c1=(x-F(1,4) for x in ln(F(4,3)))
    l0,l1=ln(F(2))
    for key,b in [('A',F(0)),('T',F(1,2))]:
        assert l0-b>c1
        lo,hi=c0/(l1-b-c0),c1/(l0-b-c1)
        assert F(1,18)<lo<=hi<1
        show('sharp gamma '+key,lo,hi)


def series():
    coeff=[F(4*(2*i+1),(2*i+3)*49**(i+1)) for i in range(32)]
    for i,h in enumerate(coeff):
        assert 0<h<F(4,49**(i+1))
        assert h*(1+F(2,2*i+1))==F(4,49**(i+1))
    def v(x):
        z=2*x-1
        # x H(z) + integral_{-1}^{z} H(s) ds
        return sum(h*(x*z**(2*i)+(z**(2*i+1)+1)/(2*i+1)) for i,h in enumerate(coeff))
    for k in range(129):
        x=F(k,128)
        assert 0<=v(x)<=x/4<1/(4-x)
        t=v(x)-v(1-x)
        g=1/(4-x)-1/(3+x)
        assert t==g*(1-((2*x-1)**2/49)**len(coeff))
    print('series coefficients and marginal checks',len(coeff),129)


def equality_checks():
    # Discrete rigidity: equality in all pair and feasible triple constraints
    # gives b[i+j]=b[i]+b[j]. Verify that the exact row rank is d-1.
    cases=rows=0
    for d in range(2,46):
        basis={}
        def add(ix):
            row=[F(0)]*d
            for i in ix:row[i]+=1
            for i in range(1,d):
                v=row[i]
                if not v:continue
                if i not in basis:
                    basis[i]=[F(u)/v for u in row]
                    break
                row=[u-v*w for u,w in zip(row,basis[i])]
        for i in range(1,d):
            add([i,d-i])
            rows+=1
            for j in range(d+1-i,d):
                k=2*d-i-j
                assert 1<=k<d
                add([i,j,k]); rows+=1
        assert len(basis)==d-1
        cases+=1
    print('rigidity grids and equations',cases,rows)


if __name__=='__main__':
    prices()
    series()
    equality_checks()
