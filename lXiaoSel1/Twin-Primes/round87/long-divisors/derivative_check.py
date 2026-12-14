"""LD7: positive derivative of the even-prefix price, no floating point in the test."""
from fractions import Fraction as F


def dual(low,R=6000,N=16):
    D=10**30
    assert R%1000==0
    c=R//1000
    jump=524*c
    last=610*c
    edge=622*c
    # a is the lower or upper mass, b the first tagged derivative only.
    a=[[0]*(last+1) for _ in range(N+1)]
    b=[[0]*(last+1) for _ in range(N+1)]
    a[0][0]=D
    hits=[0]*(N+1)
    for i in range(edge//3-int(low),5*c-1,-1):
        price = R if 161*c<=i<170*c or i>=206*c else 0
        w = 2*(R-i-int(not low))
        den = i+int(low)
        for j in (range(N-1,-1,-1) if low else range(N)):
            top=min(edge-3*i-int(low)*(3+j),last-i-int(low)*(1+j))
            if top<j*i: continue
            A,B,AA,BB=a[j],b[j],a[j+1],b[j+1]
            for z in range(j*i,top+1):
                if A[z]==0 and B[z]==0: continue
                m=A[z]//den if low else (A[z]+den-1)//den
                v=B[z]*w+A[z]*price
                h=v//(w*den) if low else (v+w*den-1)//(w*den)
                AA[z+i]+=m
                BB[z+i]+=h
                if (z+i>=jump) if low else (z+i+j+1>jump): hits[j+1]+=h
    print("lower" if low else "upper","even tag numerator",sum(hits[::2]),"odd",sum(hits[1::2]),"denominator",D)
    return [F(sum(hits[i::2]),D) for i in (0,1)]


if __name__=="__main__":
    assert __debug__
    a,b=dual(True),dual(False)
    print("even",float(a[0]),float(b[0]),"odd",float(a[1]),float(b[1]))
    for i in (0,1):
        assert F(".0037")<a[i]<b[i]<F(".0049")
