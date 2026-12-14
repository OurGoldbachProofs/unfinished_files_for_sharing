"""R97r-I. Integer directed lower sums. No external packages."""
import sys
from fractions import Fraction as Q
from math import comb

S=10**15

def ceil(u,v):
    return (u+v-1)//v

def log_ba():
    r=Q(6,97)
    z=sum(2*r**i/i for i in range(1,41,2))+2*r**41/(41*(1-r*r))
    assert Q(1+r,1-r)==Q(206,182)
    return ceil(S*z.numerator,z.denominator)

def log_lo(a,b):
    assert 0<=2*a<=b
    t=S*a//b
    m=0
    c=a*a
    e=b*b
    for i in range(1,39,2):
        m+=2*t//i
        t=t*c//e
    return m

def price(N):
    assert N>0 and N%1000==0
    la=log_ba()
    mass=debit=nc=nt=0
    diag=0
    for i in range(11*N//1000,130*N//1000):
        for j in range(i,min(182*N//1000,260*N//1000-i-1)):
            l=i+j
            h=l+2
            assert 1000*i>=11*N and 1000*(j+1)<=182*N and 1000*h<=260*N
            d=min(N-h,2*N-5*h)
            w=max(8*(j+1),N-l)
            dc=min(8*(397*N//1000-h),3*(N-h))
            assert d<=w and dc>0
            nt+=1
            if 2*d<=w:
                continue
            g=4*N*log_lo(2*d-w,2*d)//d
            bad=ceil(16*N*la,dc)
            net=g-bad
            if net<=0:
                continue
            nc+=1
            diag+=int(i==j)
            den=(i+1)*(j+1)*(1+int(i==j))
            mass+=net//den
            debit+=net*4*l*(N-l)//(N*N*den)
    if N==4000:
        assert (nt,nc,diag,mass,debit)==(190798,172950,476,12677154739246410,4479295061942991)
        assert Q(debit,S)+Q(43154772,10**8)>Q(491084278,10**8)
    print('N, cells, positive, diag+, S, clean count, debit:',N,nt,nc,diag,S,mass,debit)
    return mass,debit

def algebra():
    assert abs(Q(4*92*908,1000**2)-Q(334144,10**6))==0
    for k in range(1,9,2):
        pre=[sum((-1)**i*comb(k,i) for i in range(j+1)) for j in range(k+1)]
        assert pre[-1]==0 and all(pre[j]==(-1)**j*comb(k-1,j) for j in range(k))
        assert max(pre)==[1,1,6,15][k//2]
        assert k<=3 or 8*(max(pre)-1)*130**2 < (k-1)*334144
    print('prefix maxima and debit inequalities: OK')

if __name__=='__main__':
    algebra()
    price(1000 if '--small' in sys.argv else 4000)
