#!/usr/bin/env python3
"""Exact algebra and outward constant checks for cross-rank-second.md."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

M=run_path(str(Path(__file__).with_name("cross-rank97.py")))
b,square,lp=M["b"],M["square"],M["lp"]
checks=0
for j in [10,14,20,50,80]:
    u=F(1,2**j); beta=F(1,2)-u
    for i in range(1,15):
        x,y=beta*i/30,beta*(30-i)/30
        eps=min(x,y)
        assert eps>u/3
        for a0 in range(1,10):
            z=(F(1,3)+(F(2,5)-F(1,3))*F(a0,10))*u
            assert b((x,y))==-4*beta*(1-beta)
            assert abs(b((x,y,z))+b((x,y))) <= 128*(z+(z/eps)**2)
            assert b((x,y,z))>0
            checks+=1

l,r=lp(F(10,9)); s,t=lp(F(4,3)); q,w=lp(F(3))
low4,high4=s+q,t+w
lower,upper=F(7,6)*l*low4,F(7,6)*r*high4
assert F(17040413686,10**11) < lower < upper < F(17040413687,10**11)
ll,ul=lp(F(4,3))
assert 32*ll>F(9)  # rho^{-32 log k} beats k^{4/3+alpha}
print(checks,"three-slot exact b-calculations")
print("second-centre contribution in (-.17040413687,-.17040413686)")

