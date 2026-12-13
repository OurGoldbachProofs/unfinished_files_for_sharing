"""R5 certificate. Exact rational inequalities only; all decimal displays outward."""
from fractions import Fraction as F
import json
n=18
scale=10**12

def lo(x):
    return F((x.numerator*scale)//x.denominator,scale)

def hi(x):
    return -lo(-x)

def down(x):
    i=int(lo(x)*scale)
    return f"{i//scale}.{i%scale:012d}"

def up(x):
    i=int(hi(x)*scale)
    return f"{i//scale}.{i%scale:012d}"

def logbounds(x):
    assert 1<=x<=4
    a=(x-1)/(x+1)
    b=2*sum(a**(2*j+1)/(2*j+1) for j in range(n))
    return lo(b),hi(b+2*a**(2*n+1)/((2*n+1)*(1-a*a)))

def c3_upper(u):
    s=(1-4*u)/(1-2*u)
    assert 0<s<F(1,2)
    C=logbounds(1/(1-s))[1]
    ans=0; b=0
    for j in range(n):
        ans+=(C+b)*s**(2*j+1)/(2*j+1)
        b+=F(1,2*j+1)-F(1,2*j+2)
    return hi(ans+2*s**(2*n+1)/((2*n+1)*(1-s*s)))

def c4_upper(u):
    return hi((1/u-5)**3/36)

def check():
    w=F(3,7)
    J=sum((-1)**(k+1+j)*w**(k+j+1)/(k*2**(j+1)*(k+j+1))
          for k in range(1,28) for j in range(27))
    U=F(10,3)*(1+J)
    assert U<F(3451873,1000000)
    s=F(0); debit=F(0); bands=[]
    # Each outer cell has width .001, with 20 subcells of width .00005.
    for outer in range(175,185):
        minl=F(1); minratio=F(1); subtotal=F(0)
        for j in range(20):
            l=F(outer*20+j,20000)
            u=l+F(1,20000)
            # One-sided lower bound on every bounded row selector of least q.
            b=2/(F(3,5)-u)*logbounds((F(3,5)-2*u)/u)[0]
            hood=(c3_upper(l)+c4_upper(l))/(1-u)
            low=lo(b-F(10,3)*hood)
            # Row density g of the two and three-factor shells.
            gupper=(1+logbounds((1-2*l)/l)[1])/(1-u)
            glower=(1+logbounds((1-2*u)/u)[0])/(1-l)
            # Optional BFI row upper; does not use the .6 transfer for this sign.
            f_bfi=hi(2/(F(4,7)-u)/glower)
            assert low>0 and f_bfi<F(10,3)
            part=lo(low*logbounds(u/l)[0])
            s+=part; subtotal+=part
            debit+=lo(part*(F(10,3)-f_bfi))
            minl=min(minl,low)
            minratio=min(minratio,lo(low/gupper))
        bands.append(dict(l=f".{outer}",u=f".{outer+1}",occupancy_per_reciprocal_q=down(minl),
                          normalized_min=down(minratio),hit_mass_lower=down(subtotal)))
    extra=F(14,9)-F(8,3)*logbounds(F(3,2))[0]
    base=F(10,3)*U+extra
    return dict(total_U_upper=up(U),lower_hit_mass=down(s),extra_upper=up(extra),
                combined_pair_no_debit=up(base),adaptive_debit_lower=down(debit),
                combined_pair_with_debit=up(base-debit),bands=bands)

if __name__=='__main__':
    print(json.dumps(check(),indent=2))
