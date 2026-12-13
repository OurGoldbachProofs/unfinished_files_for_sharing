"""Every chosen sign marked triple is inside a compact cell.
Lower integer sums for the two-branch witness credit, not prime simulations."""
import json
from fractions import Fraction as Q
assert __debug__
def run(A,H,den,N=2000):
    assert N%1000==0 and (A,H,den) in ((154,260,2),(132,245,1))
    a=A*N//1000; h=H*N//1000
    W=10**17
    level=62*N//100
    old=60*N//100
    def top(i,k):
        # twice N times upper bound for theta on [i/N,(i+k)/N].
        return min(N+i+k,2*N-3*i)
    def eligible(i,k):
        # guaranteed level on [i/N,(i+k)/N] is strictly over .62.
        return i+k<N-level and 2*N+3*i>5*level
    m=0;n=0;a_count=b_count=0
    for i in range(a+1,h-1):
        if i<=N//5<=i+1:continue
        for j in range(6*N//100,a-1):
            if j+1>=i:continue
            for k in range(max(6*N//100,(old-i-j)//3+1),j-1):
                s=i+j+k
                if i+j+3*k==level or i+j+3*k<level<=i+j+3*k+5:continue
                B=max(2*old,top(i,1),top(i+j,2),top(i+k,2),
                      top(j+k,2),top(s,3))
                if 2*(i+j+3*k)<=B:continue
                assert 2*(i+1)<level and i+1+2*(j+1)<level
                assert N-s-3>h
                c=den*(i+1)*(j+1)*(k+1)
                if i+j+3*k>level:
                    if not (eligible(i+j,2) or eligible(i+k,2)):continue
                    m+=W*N//(c*(N-s));a_count+=1
                else:
                    l=min(3*(k+1),level-s-3)
                    assert 2*(k+1)<l<=3*(k+1)
                    n+=W*4*N*(l-2*(k+1))//(c*l*l);b_count+=1
    assert a_count and b_count
    norm=Q(m,W);price=Q(n,W)
    both=2*norm*price
    def floor(x):
        z=int(x*10**13)
        return f"{z//10**13}.{z%10**13:013d}"
    return {"a":A,"h":H,"denominator":N,"A_cells":a_count,"B_cells":b_count,
            "A_lower":floor(norm),"B_lower":floor(price),"both_lower":floor(both)}
print(json.dumps([run(154,260,2),run(132,245,1)],indent=2))
