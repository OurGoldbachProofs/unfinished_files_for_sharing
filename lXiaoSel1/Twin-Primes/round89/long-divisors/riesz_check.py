"""R89 LD12: rational enclosures, plus finite sign checks. No analytic estimate is inferred from the finite sample."""
from fractions import Fraction as Q
from math import factorial, comb
from collections import Counter
from odd_check import atan, sieve


def exp_upper(x, m=60):
    assert 0 <= x < m
    return sum(x**j/factorial(j) for j in range(m))+x**m/factorial(m)/(1-x/(m+1))


def prices():
    A,B = atan(Q(1,5))
    a,b = atan(Q(1,239))
    p,q = 16*A-4*b,16*B-4*a
    c,d = Q(157,50),Q(22,7)
    assert c < p < q < d
    # e^pi lower and 1/pi: the reflected negative sine pieces
    ep = sum(p**j/factorial(j) for j in range(32))
    assert q/4 + 1/(p*(ep-1)) < Q(4,5)
    # log 2 and zeta(3), latter via the Euler differences for eta(3).
    l = sum(Q(2, (2*i+1)*3**(2*i+1)) for i in range(32))
    h = l + Q(9,4*65*3**65)
    m = 56
    z = Q(4,3)*sum(Q(1,2**(i+1))*sum(Q((-1)**j*comb(i,j),(j+1)**3)
                    for j in range(i+1)) for i in range(m))
    Z = z + Q(4,3*2**m)
    k3 = 4*l-q*q/6,4*h-p*p/6
    k5 = 3*z-2*q*q*h/3+p**4/120,3*Z-2*p*p*l/3+q**4/120
    tail = 1-k3[1]-k5[1],1-k3[0]-k5[0]
    assert 0 < tail[0] < tail[1] < Q(1516,100000)
    K = 7
    C = exp_upper(4*q/5)/p*(2/p)**K/(1-(2/p)**2)
    C += 2**(K+1)/(p*factorial(K)*(K-2))/(1-Q(4,(K+1)*(K+2)))
    assert C < Q(28346,100000)
    pos = Q(324331,100000)*(C+tail[1])/2
    assert pos < Q(4843,10000)
    for name, vals in [('k3',k3),('k5',k5),('tail',tail)]:
        print(name, float(vals[0]), float(vals[1]))
    print("absolute tail <",float(C),"; true positive <",float(pos),"; gate >",float(4-pos))


def check(X):
    # Replace each log(p) by bit_length(p), then extend additively.
    # This verifies algebra only, not an estimate with true logarithms.
    a = sieve(2*X+2)
    seen = {-2: Counter(),2: Counter()}
    for n in range(X+1+(X%2),2*X+1,2):
        hs = [h for h in seen if not a[n+h]]
        if not hs:
            continue
        j,ps,L,rep = n,[],0,False
        while j>1:
            p = a[j] or j
            v = p.bit_length()
            ps.append(v)
            j //= p
            L += v
            while not j%p:
                j //= p
                L += v
                rep=True
        terms = [(0,1)]
        for v in ps:
            terms.extend([(b+v,-sgn) for b,sgn in terms])
        F = sum(sgn*max(L-2*b,0)**2 for b,sgn in terms)
        k = len(ps)
        if not rep:
            if k==1:
                assert F==L*L
            if k==2:
                assert F==4*ps[0]*ps[1]
            if k==3:
                x,y,z = sorted(ps)
                assert F==(8*x*y if 2*z>=L else 2*L*L-4*sum(v*v for v in ps)) and F>0
            if k>=4 and (not k%2 or 2*max(ps)>=L):
                assert not F
            if k==5:
                assert F<=0
        for h in hs:
            seen[h]['rep' if rep else 'k%d'%k] += 1
            if k==5 and not rep and F<0:
                seen[h]['neg5'] += 1
    for h,rows in seen.items():
        print("X", X, "h",h,sorted(rows.items()))
        assert rows['neg5']>0 and rows['rep']>0


if __name__=="__main__":
    prices()
    check(1<<20)
