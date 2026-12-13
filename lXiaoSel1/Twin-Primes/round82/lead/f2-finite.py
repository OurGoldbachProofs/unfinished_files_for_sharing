"""Deterministic finite check, not a proof for unbounded degree."""
import random

def mod(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a

def gcd(a,b):
    while b: a,b=b,mod(a,b)
    return a

def square(a):
    out=0; i=0
    while a:
        out |= (a&1) << (2*i)
        i += 1; a >>= 1
    return out

def pf(n):
    for d in range(2,n+1):
        if n%d==0:
            yield d
            while n%d==0: n//=d
        if n==1: break

def irred(f,n):
    checkpoints={n//p for p in pf(n)}
    x=2; y=x
    for j in range(1,n+1):
        y=mod(square(y),f)
        if j in checkpoints and gcd(y^x,f)!=1: return False
    return y==x

def show(f):
    return '+'.join('1' if k==0 else 'T' if k==1 else f'T^{k}'
                    for k in range(f.bit_length()-1,-1,-1) if (f>>k)&1)

if __name__=='__main__':
    rng=random.Random(207)
    print('degree,F,F_plus_T2_plus_T,attempts')
    for n in range(3,23):
        for i in range(1,30001):
            f=(1<<n)|rng.getrandbits(n)|1
            if f.bit_count()%2 and irred(f,n) and irred(f^6,n):
                print(f'{n},{show(f)},{show(f^6)},{i}')
                break
        else: raise AssertionError(n)
