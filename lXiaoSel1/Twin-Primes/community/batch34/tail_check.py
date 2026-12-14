"""Directed rational constants for tail.md. No imports from other drafts."""
from fractions import Fraction as Q
assert __debug__


def price(b,k):
    # Bound b**k * sum((j+1)/(b+j)**k, j=0..infty)
    assert k>=4 and 0<b<2
    return 1+(b/(b+1))**k*(2+(1+b)**2/(k-2)+abs(1-b)*(1+b)/(k-1))


def norm(b,k,grec):
    a=Q(64)/(Q("1.414")*Q("3.14")**2)*price(Q(3,4),k)
    l=grec*price(b,k)
    print(b,k,"A B upper",float(a),float(l))
    return a*l


if __name__=='__main__':
    assert Q("1.414")**2<2 and Q("1.772")**2<Q("3.14")
    assert Q(4,15)+Q(4,11)>Q(5,8)  # e<11/4
    C=Q("3.57326")
    m=norm(Q(3,2),10,2/Q("1.772"))
    s=norm(Q(11,8),4,Q(8,5))
    assert (C*8)**2*m<66**2
    assert (C*32)**2*s<413**2
    loss=1-Q("1.27574556219")/C
    assert loss<Q(".643")
    for K,v in ((300,480),(320,512)):
        high=66*Q(8,9)**(K//2)
        tiny=413*Q(2)**(-v//16)
        print(K,v,'high, tiny, abs, centered',*[float(x) for x in (high,tiny,high+tiny,loss*(high+tiny))])
    assert high+tiny<Q(".000000528")
    assert Q(".643")*(high+tiny)<Q(".000000340")
    assert Q(".00698156")+Q(".000000340")+Q(".00001810")==Q(".007")
