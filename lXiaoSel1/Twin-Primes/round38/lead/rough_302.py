"""R38. Exact rational check without external packages, P paired with P or rough E2."""
from fractions import Fraction as F
assert __debug__

def log(q):
    assert F(1)<=q<=3
    t=(q-1)/(q+1)
    s=2*sum(t**(2*i+1)/(2*i+1) for i in range(36))
    return s+2*t**73/(73*(1-t*t))
def mass3(a):
    x=(1-3*a)/(1-2*a)
    h=b=t=F(0)
    for i in range(1,80):
        h+=F(1,i)
        b=(b+h)/2
        t+=b*x**(i+1)/(i+1)
    return t+x**81/(1-x)
def quote(A,B):
    start=sum(map(F,('.80342095039190','.05899573835789','.01700316244588','.006888833836265')))
    k=F('3.268322')
    assert k>F(10,3)-F('.055563963194215')-F('.009447478752333')
    assert F('.265')<=A<F(2,7) and A<B<F(1,3)
    strip=2*log(A*(1-F(5,2)*F('.265'))/(F('.265')*(1-F(5,2)*A)))
    M3=mass3(A)
    M2=log(B*(1-A)/(A*(1-B)))
    price=start-strip-k*(M3+M2)
    print('a,b,start,strip,u3,u2,cost3,cost2,net',*[float(x) for x in (A,B,start,strip,M3,M2,k*M3,k*M2,price)])
    return price
if __name__=='__main__':
    a=F('.279')
    for b,m in [('.28','.348'),('.29','.188'),('.30','.031'),('.301','.0157'),('.302','.000297')]:
        assert quote(a,F(b))>F(m)

