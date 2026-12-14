"""LD6: exact directed prices for the prefix and a marked prefix. No external dependencies."""
from fractions import Fraction as F
from math import factorial


def check():
    u = 10_000
    r = 20
    s = 40
    assert F(4,1000)*u == s
    assert F(610,1000) + F(16,100_000) + 3*F(4,1000) < F(624,1000)
    assert F(610,1000) + F(16,100_000) + F(4,1000) + F(4*r+6,u) < F(624,1000)
    assert F(2*(r+10),2**8) < 1
    b = 2*F(7,10)**(2*r)/factorial(2*r)/(1-F(49,100*(2*r+1)*(2*r+2)))
    err = u*s*b/(1-b) + F(u+2,factorial(s))
    assert err < F(123,10**46)
    print("single prefactor error <",float(err)+1e-57)
    # v_1<=.622/3, so at most three active labels: 4*.161>.610.
    assert F(4*161,1000)>F(610,1000)
    assert 1+3*F(1,2)/(1-F(622,3000))<3
    # Short-side allowance of LD2 at the chosen parameters.
    short = 4913
    assert u//2-4*r-7 == short
    assert u*short*b/(1-b)+F(u-short+2,factorial(50))<F(8,10**47)


unit = 10**30


def price(lower,grid=6000,nmax=16):
    assert grid%1000 == 0
    top = 622*grid//1000
    bot = 524*grid//1000
    end = 610*grid//1000
    tag = 5*grid//1000
    def arr():
        return [[0]*(end+1) for _ in range(nmax+1)]
    mass,marked = arr(),arr()
    mass[0][0]=marked[0][0]=unit
    hit=[[0,0] for _ in range(nmax+1)]
    for i in range(top//3-int(lower),tag-1,-1):
        den = i+int(lower)
        mden = 2*(grid-i-int(not lower))
        mnum = grid if 161*grid<=1000*i<170*grid or 206*grid<=1000*i else 0
        for k in (range(nmax-1,-1,-1) if lower else range(nmax)):
            hi = min(top-3*i-(3+k)*lower, end-i-(k+1)*lower)
            if hi<k*i:
                continue
            A,B,C,D=mass[k],mass[k+1],marked[k],marked[k+1]
            for z in range(k*i,hi+1):
                if C[z]==0: continue
                a=A[z]//den if lower else (A[z]+den-1)//den
                w=C[z]*mden+A[z]*mnum
                c=w//(den*mden) if lower else (w+den*mden-1)//(den*mden)
                B[z+i]+=a
                D[z+i]+=c
                if z+i>=bot if lower else z+i+(k+1)>bot:
                    hit[k+1][0]+=a
                    hit[k+1][1]+=c
    result = [[F(sum(a[j] for a in hit[t::2]),unit) for j in (0,1)] for t in (0,1)]
    print("lower" if lower else "upper", "grid",grid)
    for t in (0,1):
        print(("even","odd")[t],"integer prices /",unit,[int(x*unit) for x in result[t]],"approx",[float(x) for x in result[t]])
    return result


if __name__=="__main__":
    assert __debug__
    check()
    lo,hi=price(True),price(False)
    assert all(0 < lo[t][0] <= hi[t][0] < hi[t][1] < F(1,4) for t in (0,1))
    assert all(lo[t][0] < lo[t][1] < hi[t][1] for t in (0,1))
    assert lo[0][0]>F(47121,10**6)
    assert lo[1][0]>F(47669,10**6)
    for i,j,L,H in ((0,0,'0.04712149','0.05847742'),
                    (1,0,'0.04766928','0.05903102'),
                    (0,1,'0.05091846','0.06324508'),
                    (1,1,'0.05152345','0.06385613')):
        assert F(L) < lo[i][j] - F(1,10**40)
        assert hi[i][j] + F(1,10**40) < F(H)
    assert F('0.766038')-F('0.05091846')<F('0.71512')
    print("comparison only, no inequality on the complement.")
