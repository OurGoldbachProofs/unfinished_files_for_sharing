"""Finite identities only. No extrapolation of an integer sample."""
from fractions import Fraction as F
from math import factorial, log

def moments():
    n=0
    for i in range(1,13):
        for j in range(1,13):
            def integral(p,q):
                return sum(a*b/F(k+l+1) for k,a in enumerate(p) for l,b in enumerate(q))
            def coeff(v):
                from math import comb
                return [v*(-1)**k*comb(v-1,k) for k in range(v)]
            assert integral(coeff(i),coeff(j))==F(i*j,i+j-1)
            assert integral(coeff(i),[0]*(j-1)+[j])==F(factorial(i)*factorial(j),factorial(i+j-1))
            n+=2
    print('two polynomial Gram orientations',n)

def test():
    m=0
    for n in (8,16,32,64):
        def w(i): return n//2-1-i if i<n//2 else 3*n//2-1-i
        for h in range(n//2+1):
            # cell i has right endpoint (i+1)/n or midpoint (i+.5)/n
            for i in range(n):
                for j in range(n):
                    if i+j+2<=h: continue
                    # r^(i+j+2-h) equals r^|i+1-(h-j-1)| for all unmasked cells
                    assert i+j+2-h==abs(i+1-(h-j-1)); m+=1
        for i in range(n):
            assert w(w(i))==i and w(n-1-i)==n-1-w(i)
            assert i+w(i)+1 in (n//2,3*n//2)
        # mixed sign K=I-U; positivity, constants kernel and weighted block bound
        for p in range(1,9):
            v=[(i+2)**p-(n-i)**(p-1) for i in range(n)]
            r=F(p,p+1)
            lhs=sum((v[i]-v[w(i)])*v[i] for i in range(n))
            assert 2*lhs==sum((v[i]-v[w(i)])**2 for i in range(n))
            for i in range(n):
                assert r**(i+w(i)+2)<=r**(n//2)
    print('live blocks',m)
    # Centre interval in the lower rate, Bernoulli lower factor
    for j in range(2,101):
        assert (1-F(1,36*j))**(j-1)>F(35,36)
    print('lower core',99)

def sample():
    X=10000
    sp=list(range(2*X+3))
    for p in range(2,len(sp)):
        if sp[p]==p:
            for m in range(p*p,len(sp),p):
                if sp[m]==m:sp[m]=p
    for h in (-2,2):
        rows=rep=0
        for n in range(X+1,2*X+1):
            if sp[n+h]!=n+h:continue
            for t in (1,5,7,11,13,17,19,35,55):
                if n%t:continue
                m=n//t; q=m
                u=[]; sq=True
                while q>1:
                    p=sp[q]; u.append(p); q//=p
                    if q%p==0:sq=False
                    while q%p==0:q//=p
                a=[(1,1)]
                for p in u:a+=[(x*p,-d) for x,d in a]
                for j in range(1,5):
                    C=sum(d*(log(m//x)/log(m))**j for x,d in a)
                    J=sum(d*(1-(log(x)/log(m))**j) for x,d in a)
                    if sq:assert abs(C*(-1)**(len(u)+1)-J)<2e-12
                    if len(u)>j:assert max(abs(C),abs(J))<2e-12
                    assert -1.e-12<=C<=1+1.e-12
                rows+=1;rep+=not sq
        print('shift, labelled rows, nonsquarefree',h,rows,rep)

if __name__=='__main__':
    assert __debug__
    moments();test();sample()
