# 九项有限复算

[返回总览](README.md)

从本目录运行各段第一行命令。Windows 使用 Python 3，其他系统可将 py -3 换成 python3。以下为分享副本的本地抽查，均正常退出。不同平台打印的时间和格式可能有差异。有限检验不会给出缺失的渐近估计。

## 1. [Goldbach/fixed-even/C-oai-0a7d702b/odd_rows_test.py](Goldbach/fixed-even/C-oai-0a7d702b/odd_rows_test.py)

```text
py -3 -I -B -X utf8 Goldbach/fixed-even/C-oai-0a7d702b/odd_rows_test.py
{
  "even_range": [
    4,
    160
  ],
  "moduli": 79,
  "coprime_rows": 2628,
  "rows_with_unit_pairs": 708,
  "excluded_pairs": 118,
  "exact_mismatches": 0
}
```

## 2. [Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/3-check.py](Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/3-check.py)

```text
py -3 -I -B -X utf8 Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/3-check.py
first incl b|n, b^2|n, b|y, is|D, j=9, (j,A)>1, rejected [13336, 1817, 426, 1787, 2370, 2517, 5250, 2528]
withdrawn 17 2 repaired 86 12846
withdrawn 17671 933 repaired 24824 11916
second all unit classes 215932
integer -1/200 -151/500 -3/256 -93/500
fixed -149/2500 -3989/10000 -4477/80000 -17679/80000
narrow -31081/300000 -20263/75000 -18877/4800000 -65531/150000
wide -1577/15000 -8053/30000 -143/60000 -1309/3000
Selberg -11/2000 -971/5000 -2359/160000 -1383/5000
Jordan -537/10000 -1951/5000 -4449/320000 -11211/64000
withdrawn wide point, determinant, squared loss, half -23/1500 68287/384000 68287/768000
```

## 3. [Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/5-check.py](Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/5-check.py)

```text
py -3 -I -B -X utf8 Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/5-check.py
interval pairs, all subintervals 18225
selection and positive lower counts 196608 3281
cyclic tests, failures if cost omitted 5184 280
cells, triple arrays 35 315
odd tail upper, millionths 1823
one-sided cap tests 13824
box 12000000 34195 0 0
box 24000000 90215 0 0
box 24000012 90216 7009 0
short mean ratios for beta=3/4, exponents 3/4 5/16
```

## 4. [Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/7-check.py](Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/7-check.py)

```text
py -3 -I -B -X utf8 Goldbach/fixed-even/C-oai-0a7d702b/v3/community-hour/7-check.py
7 cases 250 exact, tolerances and mixed floors pass
```

## 5. [Goldbach/fixed-even/E-goldbach-tools/public/check_linear.py](Goldbach/fixed-even/E-goldbach-tools/public/check_linear.py)

```text
py -3 -I -B -X utf8 Goldbach/fixed-even/E-goldbach-tools/public/check_linear.py
{
  "intervals_outward": {
    "I6": [
      "0.103596960662",
      "0.103596963943"
    ],
    "C0": [
      "0.053993202750",
      "0.053993202751"
    ],
    "cost_coefficient_times_I6_plus_C0": [
      "0.613323879227",
      "0.613323891993"
    ],
    "required_margin": [
      "0.613705638880",
      "0.613705638881"
    ],
    "I6_plus_28_over_25_C0": [
      "0.164069347742",
      "0.164069351023"
    ],
    "coefficient_times_improved_lower_bound": [
      "0.638540164187",
      "0.638540176953"
    ],
    "three_factor_v": [
      "0.539430672057",
      "0.544405164379"
    ],
    "J": [
      "0.672344052930",
      "0.672344052931"
    ],
    "amplitude_cap_using_0.539": [
      "3.305108209450",
      "3.305108209451"
    ],
    "reciprocal_4_times_236_times_J": [
      "0.001575565410",
      "0.001575565411"
    ]
  },
  "finite_kernel_tests": {
    "odd": 5639,
    "four": 811,
    "six_wedge": 504
  },
  "scope": "Exact numerical enclosures and finite sign examples only. No prime-density assertion."
}
```

## 6. [Twin-Primes/community/batch27/pfq_check.py](Twin-Primes/community/batch27/pfq_check.py)

```text
py -3 -I -B -X utf8 Twin-Primes/community/batch27/pfq_check.py
PFQ 1392 RS 1024 tri 59049
conductor cells 97 23436
nonunit averages 2601
cube slopes 16
example X,a,sites,isolated,true-points,available-pairs,A0,A1 120000 0.265 20525 11159 9920 4683 0 1158
example X,a,sites,isolated,true-points,available-pairs,A0,A1 120000 0.3333333333333333 16674 10560 9920 3057 0 1019
Chebyshev values 401 first vanished order 81
```

## 7. [Twin-Primes/round84/lead/threshold.py](Twin-Primes/round84/lead/threshold.py)

```text
py -3 -I -B -X utf8 Twin-Primes/round84/lead/threshold.py
gain >= 0.14644506276867
K <= 3.24330991362099
T >= 2.22137936602505
m3 <= 0.36626812920557
m4 <= 0.01004158564758
K m3 <= 1.18792105449582
K m4 <= 0.03256797427924
N >= 1.00089033725000
m_fprime <= -0.21263548986245
gate >= 0.71308065848745
B if .71307 >= 0.00000710565830
```

## 8. [Twin-Primes/round84/repository/verify-joint.py](Twin-Primes/round84/repository/verify-joint.py)

```text
py -3 -I -B -X utf8 Twin-Primes/round84/repository/verify-joint.py
triangles 3935365 near, far, new part of near 1560526552499 1059978160277 362940923827
S <= 0.21083552469595
V <= 0.52004090656510
D <= 0.90265861666612
Z <= 0.31519362318097
Wlow >= 0.87199586454192
Whigh <= 2.19972866230347
Wold via R81 <= 2.26941922917068
cut >= 0.71439905295144
B under condition >= 0.00000603530096
PASS: R84c arithmetic only, no claim that the signed premise holds.
```

## 9. [Twin-Primes/round84/repository/verify-rows.py](Twin-Primes/round84/repository/verify-rows.py)

```text
py -3 -I -B -X utf8 Twin-Primes/round84/repository/verify-rows.py
{'P': 140336, 'low': 15177, 'mid': 146718, 'bal': 28523}
CSV SHA256: 8c5fedb7b436c682b8ed8d65afe0abb4078819410502d6cefd6098585b3e91f8
PASS: 30 primes 150 rows 1050 rational comparisons. beta=0 only.
```
