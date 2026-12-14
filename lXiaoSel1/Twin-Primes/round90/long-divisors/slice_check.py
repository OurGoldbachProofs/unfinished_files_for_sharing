"""R90 LD13. Fractions only. R86b prices are previous inputs, not recomputed here."""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"round84/lead"))
from threshold import layer,log
K=F(1215623893230371,375000000000000)-F(1011851410971,10**15)
assert K<F('3.24065186388')
D_near=F(1893983329762,10**15)
D_far=F(1163768472703,10**15)
a=F('.206')
b=F('.265')
def m3(a):return layer(a,3)
def mass(a):
    L,U=m3(a)
    lo=4*((1-2*a)*log((1-2*a)/a)-(1-3*a))-2*U
    hi=4*((1-2*a)*log((1-2*a)/a,True)-(1-3*a))-2*L
    if a<F(1,4):
        # w=2a+(1/2-2a)y. Power series via t=1-2w.
        # correction = 4 int_{0}^{1-4a} t^2/(1-t^2) log((1-2a-t)/(2a)) dt
        A=1-4*a
        B=1-2*a
        l=log(B/(2*a))
        u=log(B/(2*a),True)
        N=20
        def val(r):
            return sum(A**(i+1)*(r/(i+1)-sum((A/B)**j/(j*(i+j+1))
                          for j in range(1,N+1))) for i in range(2,2*N+1,2))
        lo+=4*(val(l)-A**3/(1-A*A)*(A/B)**(N+1)/((N+1)*(1-A/B)))
        hi+=4*(val(u)+A**(2*N+3)/(1-A*A)*u)
    assert lo<hi
    return lo,hi

def run():
    af=2-4*((1-2*b)**2+2*b*b)
    an=8*a*a
    am,bm=mass(a),mass(b)
    for x in (a,b):
        print("min",float(x),"raw",*map(float,m3(x)),"weighted",*map(float,mass(x)))
    print("K, floors",*map(float,(K,an,af)))
    near=K*(am[1]-bm[0])-an*D_near
    far=K*bm[1]-af*D_far
    full=K*am[1]-an*D_near-af*D_far
    print("near/far/union <=",*map(float,(near,far,full)))
    assert near<F('.468803233') and far<F('.201008505') and full<F('.669811738')
    print("previous far",float((K*m3(b)[1]-D_far)*F(2,3)))

if __name__=="__main__":run()
