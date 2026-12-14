"""LD67 / same-row positive remainder. Python standard library; use --replay for cell scan."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
from refund65 import curve, K, GRID, up, down, lg
assert sha256(Path(__file__).with_name('refund65.py').read_bytes()).hexdigest().startswith('2b3b2ff8')
N,S,ROUND=500,10**8,10**17
A=F(17,100); B=F(1,4); d=F('.11062')
u,v=F('2.245'),F('1.48')
def phi(x):return u*min(x,A)+v*max(0,min(x,B)-A)
cap=phi(B)**2+d
def lgr(x):
    if x<=2:return lg(x)
    assert 2<x<=4
    return lg(F(2))+lg(x/2)
def semi(y):
    # On [0,.20] Phi <= G; elsewhere charge the actual .20 roughtest once.
    assert 1-y[-1]<F(2,10**10)
    assert y[2000]>u/5 and cap<y[2690]**2
    j=u*u*(lg(1/(1-A))-A)
    b=(u-v)*A
    j+=b*b*lg(F(1,5)/A)+(v+b)**2*lg((1-A)*F(5,4))-v*v*(F(1,5)-A)
    for i in range(2000,2690):
        b=min(y[i]**2,phi(F(i,GRID))**2+d)
        j+=b*(lg(F(i+1,i))+lg(F(GRID-i,GRID-i-1)))
    j+=cap*lgr(F(731,269))
    I=u*u*A+v*v*(B-A)
    return j,I,K*(j-d)-I
def cards(y,r):
    # Each coordinate k/(2N), as in manuscript. Symmetric function F(x)+F(1-x).
    def z(k):
        if r:
            return 1-y[k*GRID//(2*N)] if 0<=k<2*N*48//100 else F(0)
        return phi(B)-phi(F(k,2*N))
    assert GRID%(2*N)==0
    z0=[S*(z(i)+z(2*N-i)) for i in range(2*N+1)]
    def card(i,j):
        # lower and upper intercept at position 0, then common slope per grid step.
        a=up(z0[2*i])+int(r)
        b=up(z0[2*i+2*j])+int(r)
        h=down(z0[2*i+j])-int(r)
        e=a+b-2*h
        assert e>=0
        if j%2==0:return 6*(a-e),6*a,6*(b-a)//j
        return -6*a,-6*(a-e),-6*(b-a)//j
    return (6*int(z0[0]),)+tuple([card(i,j) for i in range(N-j+1)] for j in range(1,4))
def plane(T,i,j,k):
    z,V,W,U=T
    a,b,c=V[i]; d,e,f=V[j]; g,h,l=V[k]
    m,n,o=W[i+j]; p,r,s=W[i+k]; t,u,v=W[j+k]
    w,x,y=U[i+j+k]
    L=z+a+d+g+m+p+t+w; H=z+b+e+h+n+r+u+x
    h1=c+o+s+y; h2=f+o+v+y; h3=l+s+v+y
    return (L,h1,h2,h3) if L+H+h1+h2+h3>=0 else (-H,-h1,-h2,-h3)
def scan(y):
    T=cards(y, True); Q=cards(y,False)
    total=hits=cnt=0
    for i in range(1,N//4+1):
        for j in range(i,(N-i)//3+1):
            for k in range(j,(N-i-j-4)//2+1):
                r=N-i-j-k-3
                assert r>=k+1
                cnt+=1
                a,b,c,d=plane(T,i,j,k)
                e,f,g,h=plane(Q,i,j,k)
                t=a-e; x=b-f; y0=c-g; z=d-h
                m=(8*e+4*(f+g+h)+min(t,0)+min(t+x,0)+min(t+y0,0)+min(t+z,0)
                   +min(t+x+y0,0)+min(t+x+z,0)+min(t+y0+z,0)+min(t+x+y0+z,0))
                if m<=0:continue
                hits+=1
                tie=6 if i==k else (2 if i==j or j==k else 1)
                total+=16*N*ROUND*m*m//((48*S)**2*tie*(2*i+1)*(2*j+1)*(2*k+1)*(2*r+3))
    return cnt,hits,total
record=(852514,646836,2941319048118293)
def main():
    h,y=curve()
    j,I,gain=semi(y)
    print('gamma',cap,'I',I,'semiprime ordinary lower and first gain at 1e14:',down(j*10**14),down(gain*10**14))
    data=scan(y) if '--replay' in sys.argv or record is None else record
    print('four-cell, positive, sum 1e17:',data)
    if record is not None:assert data==record
    gain4=K*F(data[2],ROUND)
    old=F('5.3721869580514487')
    print('gain-4, total lower at 1e14:',down(gain4*10**14),down((gain+gain4)*10**14))
    print('result upper at 1e14:',up((old-gain-gain4)*10**14))
if __name__=='__main__':main()
