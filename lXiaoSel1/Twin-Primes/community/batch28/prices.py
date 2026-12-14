"""Directed arithmetic only. Treat local estimates as inputs, not re-proved.
Run without -O. No network; decimal strings below are exact rationals."""
from fractions import Fraction as F
import math

assert __debug__


def log_interval(x):
    """For 1<x<=6, sum a convergent odd series and bound the tail."""
    assert 1<x<=6
    z=(x-1)/(x+1)
    s=sum(2*z**k/k for k in range(1,100,2))
    return s,s+2*z**101/(101*(1-z*z))


def run():
    t=F("2.221379366025")
    k=F(1215623893230371,375000000000000)
    k2=F("3.24065186388")
    assert k-F(".001011851410971")<k2
    m3=F(".36626812920558")
    m4=F(".01004158564759")
    G=k2*m3-F("0.001893983329762")-F(".001163768472703")
    E=k*m4-F(".00001628421")
    assert G<F("1.18388974379") and E<F(".03253515963")
    u=F(".90156732958")+F(".31483064771")
    assert u==F("1.21639797729") and u<G+E
    x=F(839*54*17*397,161*46*83*103)
    loglo,loghi=log_interval(x)
    ml,mh=loglo/2-1,loghi/2-1
    assert mh-ml<F(1,10**16)
    for g,e,claimed in [("1.16",".032",".727325"),
                        ("1.18388974379",".01825",".722255"),
                        (".405",".01825","1.11170")]:
        price=(t-F(g)-F(e))/2-mh
        assert price>F(claimed)
        print("conditional (G,E)",g,e,"sufficient lower edge",round(float(price),12))
    raw=F(".405")+F(".01825")+F("2.30")-t-ml
    assert raw<F(".714507")
    direct=t-F(".405")-F(".01825")
    assert direct==F("1.798129366025")
    # Enclose pi using Machin's identity + alternating bounds.
    def atan(x):
        u=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(20))
        return u,u+x**41/41
    pi_upper=16*atan(F(1,5))[1]-4*atan(F(1,239))[0]
    assert 8*pi_upper**2*F(".004") < (F(".713986")-F(".152"))**2
    assert F(".5100")<F(".71415")**2
    assert (F(".71457657136")-F(".71457"))*2/3>F(".00000438")
    print("caps",float(G),float(E),"conditional combined upper",float(raw))
    print("finite comparisons only; the hypotheses on the true sample remain open.")


if __name__=="__main__":
    run()
