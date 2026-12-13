"""Integer-scaled, independently rounded check for audit 71b."""
C = 100000
T = 4*C
scale = 10**20
lo13 = lo3 = count = 0
for a in range(14868, 15600):
    b = 4*a+8
    g = 200000-2*a-6
    m0 = (3*g-T)//2
    assert 2*m0 == 3*g-T
    u = T-3*g+2*b
    w = 3*b-g
    assert 0 < m0 < b and 0 < T-2*g-b == 4 < w and g > 2*b
    assert u > 0 and g > m0 and T-2*g+b > 0
    # Include the area factor and 12/E in the same numerator.
    area_n = C*19999*(52000-3*a)*12000
    area_d = 2*10**6*a*a*(52000-2*a)*27
    lo13 += scale*area_n*T*u**3 // (area_d*12*m0*(g-m0)**3)
    lo3 += scale*area_n*1000*(4*w**3-3*(w-4)**3) // (area_d*24*65*b*b*(g-2*b))
    count += 1
assert count == 732
lo = lo13+lo3
hi = lo + 2*count
print('scale',scale,'count',count)
print('13 lower, upper',lo13,lo13+count)
print('3 lower, upper',lo3,lo3+count)
print('total lower, upper',lo,hi)
assert 4222383591*scale < lo*10**12 < hi*10**12 < 4222383592*scale
assert hi*10**10 + 9190000*scale < 51415317*scale
print('remaining room at scale',51415317*scale//10**10-919*scale//10**6-hi)
