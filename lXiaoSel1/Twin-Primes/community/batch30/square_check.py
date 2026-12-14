"""Critical pair-sum packing and detached-band unit checks. No Lean or analytic transfer."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter

def lists(cap,maxpair):
    def rec(v,left,top):
        yield v
        for a in range(1,min(top,left//2)+1):
            yield from rec(v+(a,),left-a,min(a,maxpair-a))
    yield from rec((),cap,maxpair)

def route(v,u,k):
    # one unit is 1/(15*k); use the first available bin in all greedy steps
    v=v+(0,)*(max(0,2-len(v)))
    lo,hi,d=3*k,4*k,9*k
    def two(v,i,j):
        S,T=[],[]
        for a in v:
            if a<=i:
                S.append(a)
                i-=a
            else:
                T.append(a)
                j-=a
                assert j>=0
        return S,T
    if sum(v[:2])>=lo:
        l,r=two(v[2:],u,d-u-sum(v[:2]))
        return l,list(v[:2]),r,sum(v[:2]),'top'
    j=sum(2*u>3*i*k for i in (1,2,3))
    if j==1 and v[0]>u:
        a=[v[1]]
        b=[v[0]]
        w=v[2:]
    else:
        a=list(v[:j])
        b=[]
        w=v[j:]
    assert sum(a)<=u and sum(b)<=d-u
    l,r=two(w,u-sum(a),d-u-sum(b))
    a+=l
    b+=r
    large=[z for z in b if z>k]
    for T in combinations(large,3):
        if sum(T)<=hi:
            for x in T:b.remove(x)
            return a,list(T),b,sum(T),'middle'
    assert len(large)<=5-j
    t=large[:2]
    for x in t:b.remove(x)
    for x in list(b):
        if sum(t)>=lo:break
        if x<=k:
            t.append(x)
            b.remove(x)
    return a,t,b,max(sum(t),lo),'split'+str(j)

if __name__=='__main__':
    assert __debug__
    for k in (1,2,3):
        cases=Counter()
        for v in lists(9*k,4*k):
            for u in range(5*k+1):
                x,y,z,Y,kind=route(v,u,k)
                assert sorted(i for i in x+y+z if i)==sorted(v)
                assert 3*k<=Y<=4*k and sum(x)<=u and sum(y)<=Y and sum(z)<=9*k-u-Y
                assert 2*u+sum(y)+2*sum(z)<=15*k and 2*u+5*sum(y)+2*sum(z)<=30*k
                cases[kind]+=1
        print('scale, routings, branches',k,sum(cases.values()),dict(cases))
    # exact upper endpoint for log 2 via 2*atanh(1/3)
    f=Q(1,3)
    up=2*sum(f**(2*i+1)/(2*i+1) for i in range(10))+2*f**21/(21*(1-f*f))
    assert 4*up/3<Q('.925')
    a,b=Q(1,8),Q('.132')
    assert (Q(4,7)-b)/b>3 and (Q('.6')-a)/a<4
    gain=2*(1-b)*Q('.075')/Q('.475')**2/35
    saving=Q('.016')/8*(b-a)/(b*(1-b))
    assert gain>Q('.016') and saving>Q('.0001')
    print('two-bin comparison lower bounds',float(gain),float(saving))
