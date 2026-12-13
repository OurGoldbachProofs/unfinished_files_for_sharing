from fractions import Fraction as F
C=10**5
E=F('.027')
R=F('.065')
def price(m):
    a=F(m,C)
    b=a+F(1,C)
    g=F(1,2)-a/2-F(1,C)
    s0=(3*g-1)/2
    w=3*b-g
    delta=1-2*g-b
    assert delta>0 and w>delta and g>2*b
    V13=(1-3*g+2*b)**3/(12*s0*(g-s0)**3)
    V3=(w**3/6-(w-delta)**3/8)/(R*b*b*(g-2*b))
    return 12*(V13+V3)/E
def upper(n):
    s=F('.500001')
    width=(F('.520')-s)/n
    total=0
    for m in range(14869,15601):
        a0=F(m-1,C)
        t=price(m)
        for j in range(1,n+1):
            z=s+j*width
            total+=t*width*(z-3*a0)/(2*C*a0*a0*(z-2*a0))
    return total
z=upper(1)
print("Ceiling in trillionths:",-(-z*10**12//1))
assert z<F('.004222384')
assert z+F('.000919')<F('.0051415317')
