"""Integer lower bounds for the extra Buchstab subtraction in rotated-cap.md."""
from functools import lru_cache

# A p-interval [lo/T,hi/T], a u-cell [n/U,(n+1)/U], and an s-grid k/B.
T, U, B, SCALE = 20000, 1000, 4000, 10**12
assert T % 1000 == 0 and U % 25 == 0 and B % (2*U) == 0
BASE, END = 128*U//25, 9*U

@lru_cache(None)
def lower(k):
    """Floor-style lower approximation to SCALE * 2 log(s-1)/s for s=k/B."""
    assert 2*B <= k <= 4*B
    z_num = k-2*B
    a = (SCALE*z_num)//k
    total = 0
    for j in range(24):
        total += a//(2*j+1)
        a = (a*z_num*z_num)//(k*k)
    return (4*B*total)//k

def take(k):
    return lower(max(2*B,min(k,4*B)))

old = [lower(B*(n+1-U)//(2*U))+256 for n in range(BASE, END)]

def gain(a=0,b=0,c=0,d=0):
    """Use p_min in [a,b]/T, p_max in [c,d]/T. A zero disables the option."""
    tot = 0
    for n,trivial in enumerate(old,BASE):
        k = 0
        if a and n*a>T*U:
            k = ((153*T-224*b)*n-32*T*U)*B//(256*T*U)
        if c:
            k = max(k,min(
                ((T-d)*n-2*T*U)*B//(T*U),
                ((57*T+96*c)*n-64*T*U)*B//(160*T*U),
                ((2*T+c)*n-3*T*U)*B//(4*T*U)))
        tot += max(0,take(k)-trivial)
    return tot//U

def run():
    min_gains = [(gain(a,a+1),a) for a in range(2960,3430)]
    max_gains = [(gain(0,0,c,c+2),c) for c in range(4400,5800,2)]
    m, big = min(min_gains), min(max_gains)
    both = min((gain(a,a+1,5800,T-4*a),a) for a in range(3430,3550))
    print('smallest',m,'largest',big,'both',both)
    assert min(m[0],big[0],both[0])>14*SCALE//1000
    assert 3429*583425 >= 2000000000
    print('upper coefficient 3.429')
    for a,b in [(2960,3200),(3200,3320),(3320,3430)]:
        print('smallest',a,b,min(v for v,u in min_gains if a<=u<b))
    for a,b in [(4400,4500),(4500,4600),(4600,4700),(4700,4800),
                (4800,5000),(5000,5200),(5200,5400),(5400,5600),(5600,5800)]:
        print('largest',a,b,min(v for v,u in max_gains if a<=u<b))

if __name__ == '__main__':
    run()
