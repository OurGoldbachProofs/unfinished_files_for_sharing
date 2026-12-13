"""True ordered overlap, both cutoffs. Python 3; rational decisions."""

from fractions import Fraction as F
assert __debug__
S=10**15
def up(n,d):
    return -(-n//d)
def logup(n,d):
    # 0 <= (n-d)/(n+d) <= 1/2. Positive odd atanh series.
    a=n-d; b=n+d
    assert 0<=2*a<=b
    z=up(S*a,b)
    t=0
    for i in range(1,52,2):
        t+=up(z,i)
        z=up(z*a*a,b*b)
    return 2*(t+up(4*z,3*53))
def loglo(n,d):
    a=n-d;b=n+d
    assert 0<=2*a<=b
    z=S*a//b
    t=0
    for i in range(1,52,2):
        t+=z//i
        z=z*a*a//(b*b)
    return 2*t
def overlap(aa,bb,e1,R=500000):
    assert R%1000==0
    A=aa*R//1000;B=bb*R//1000
    e1=F(e1)
    assert S%e1.denominator==0
    es=int(e1*S)
    total=0
    for i in range(A,B):
        j=i+1
        t2=max(6*R//5-2*j,min(R-j,2*R-5*j))
        f=logup(j,A)+logup(t2-2*A,t2-2*j)
        w=min(i,(R-B)//3)
        saved=0
        if w>A:
            dl=loglo(w,A);dh=logup(w,A)
            den=dh*R-3*(w-A)*S
            assert den>0
            saved=dl**4*R//(12*S**2*den)
        assert 0<=saved<es
        total+=up(4*R*f*(es-saved),3*i*t2*S)
    return F(total,S)
if __name__=='__main__':
    G=F("3.09276")
    e0=F(".035174825")
    A=overlap(154,260,e0)
    B=overlap(144,266,".057778")
    print('old EE, new EE',float(A),float(B))
    assert A<F(".010807") and B<F(".025251")
    for j in (35700,35800,35816):
        m=1+F(loglo(100000-j,j),S)
        y=G*(2*(m-e0)-G)-A
        print(j/100000,float(y))
        assert y>F({35700:".03159",35800:".00466",35816:".000355"}[j])

