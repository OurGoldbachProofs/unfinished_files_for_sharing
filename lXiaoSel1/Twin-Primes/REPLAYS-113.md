# R112 与 R113 的有限计算

[总览](README.md) · [研究路线](ROUTES.zh.md) · [上一轮复算](REPLAYS-111.md)

在本目录使用 Python 3，保留目录结构并开启断言。六个脚本、八次调用，退出码均为 0。以下保留输出以便复核。R112 有限样本用于检查标签和边界，R113 的有理计算核对上下界及取整。原始解析假设、积分转移和渐近结论需要另读纸稿。R112 第一次只取一次试探，未找到正负例，扩展的 --fallback 测试才各找到一个。R113 输出中的 4.73112125422450 对应另一个含负四素项的式子，不能用它替换首页的 4.73557242155150。

R113 的 attack113.py 引用四份重新排版的旧文。已逐行核对正文一致，分享版只更新这四处文件指纹。

|旧文|原指纹|分享版指纹|
|---|---|---|
|[long-divisors/six-credit.md](round97/long-divisors/six-credit.md)|8d61b0ff|4c191646|
|[long-divisors/partners.md](round97/long-divisors/partners.md)|0e49da0b|f26558ec|
|[lead/smooth.md](round97/lead/smooth.md)|6338170a|be0ca8eb|
|[literature/pair-square.md](round97/literature/pair-square.md)|ca0530e0|d7b22e06|

## 1. [round97/brainstorm-r112/recompute112-corners.py](round97/brainstorm-r112/recompute112-corners.py)

SHA-256 37fe103e776ffd58e93ea9aca369b75ad27784650b82d51ddd79afe81ebc725d

```text
py -3 -X utf8 -B round97/brainstorm-r112/recompute112-corners.py
inequality 1 sigma cap 553/1000 margin as sigma 3/1000 corner ('109/500', '119/500', '49/500')
inequality 2 sigma cap 329/500 margin as sigma 27/250 corner ('109/500', '6/25', '1/10')
inequality 3 sigma cap 633/800 margin as sigma 193/800 corner ('11/50', '6/25', '1/10')
inequality 4 sigma cap 441/800 margin as sigma 1/800 corner ('11/50', '6/25', '1/10')
inequality 5 sigma cap 699/1000 margin as sigma 149/1000 corner ('109/500', '119/500', '49/500')
center .549 margins in original linear lhs units 7/1000 111/1000 1053/28000 33/4000 3/20
center sigma cap 139/250 center row 4 cap 2229/4000 strict point delta cap 331/1000
independent r with fixed delta .324 287/500 whole-box slack -91/4000
r ceiling with fixed delta .324 909/4000
independent full-leg box total left 249/250 251/250 right 399/400 401/400
inequality 1 sigma cap 277/500 margin as sigma 3/1000 corner ('437/2000', '477/2000', '49/500')
inequality 2 sigma cap 1317/2000 margin as sigma 43/400 corner ('437/2000', '479/2000', '1/10')
inequality 3 sigma cap 3193/4000 margin as sigma 989/4000 corner ('439/2000', '479/2000', '1/10')
inequality 4 sigma cap 443/800 margin as sigma 11/4000 corner ('439/2000', '479/2000', '1/10')
inequality 5 sigma cap 699/1000 margin as sigma 37/250 corner ('437/2000', '477/2000', '49/500')
full-leg box worst sigma 551/1000 bottleneck supported cap 443/800 margin 11/4000
margin eps candidates at fixed .55 1/250 11/200 249/56000 9/8000 3/20
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
A coefficient 0.129077042275142343345847 0.129077042275142343345848 L coefficient 0.729286227175818504846872 0.729286227175818504846873 ratio 5.650007269466728752621409 5.650007269466728752621410
coarse I0 cap 0.000571074505235325526745 A cap 0.000073712608054516110495 L cap 0.000416476771359367766184
shape grid 32 integral 0.000069498347788671414501 0.000069560820787910159737 A box 0.000008970641175570885563 0.000008978705005534680018 L upper 0.000050729748551668247117
shape grid 25 integral 0.000069489605814656359494 0.000069569571254707012920 A box 0.000008969512787421376112 0.000008979834489907344665 L upper 0.000050736130146584551444
```

## 2. [round97/brainstorm-r112/recompute112-finite.py](round97/brainstorm-r112/recompute112-finite.py)

SHA-256 c0c98ea6b55aa2cd3b8b735c299ba092b5f8c9d50e3d4478882d6e7bbfc317dc

```text
py -3 -X utf8 -B round97/brainstorm-r112/recompute112-finite.py
X, p/q primes, r range 8388608 [] [] [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53]
{'P(u)': 0, 'right prime': 0, 'right proper power': 0, 'square semiprime': 0, 'strict true tag': 0, 'lost at .225': 0, 'outside r band': 0, 'right higher composite': 0, 'shared left factor': 0}
no loss witnessed
X, p/q primes, r range 16777216 [] [53] [28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63]
{'P(u)': 0, 'right prime': 0, 'right proper power': 0, 'square semiprime': 0, 'strict true tag': 0, 'lost at .225': 0, 'outside r band': 0, 'right higher composite': 0, 'shared left factor': 0}
no loss witnessed
X, p/q primes, r range 134217728 [61] [89] [43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107]
{'P(u)': 2344, 'right prime': 168, 'right proper power': 0, 'square semiprime': 0, 'strict true tag': 40, 'lost at .225': 24, 'outside r band': 491, 'right higher composite': 1645, 'shared left factor': 0}
true tag (137402561, 61, 89, 25309, 59, 2328857) 137402563
decimal displays only: log_X r= 0.217875668494883009585459515997 retained b_r= 0.217602990393848368868251313683
lost at .225 (138998687, 61, 89, 25603, 83, 1674683) 138998689
decimal displays only: log_X r= 0.236112571531367583568875095830 retained b_r= 0.235671812565012989257570413686
X, p/q primes, r range 268435456 [71] [103] [49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127]
{'P(u)': 3358, 'right prime': 233, 'right proper power': 0, 'square semiprime': 0, 'strict true tag': 53, 'lost at .225': 26, 'outside r band': 646, 'right higher composite': 2426, 'shared left factor': 0}
lost at .225 (270997841, 71, 103, 37057, 113, 2398211) 270997843
decimal displays only: log_X r= 0.243577820086256703868519468425 retained b_r= 0.243458645969304168680188820111
true tag (270997841, 71, 103, 37057, 113, 2398211) 270997843
decimal displays only: log_X r= 0.243577820086256703868519468425 retained b_r= 0.243458645969304168680188820111
```

## 3. [round97/brainstorm-r112/recompute112-hb.py](round97/brainstorm-r112/recompute112-hb.py)

SHA-256 c719a000f7aa2a69fb25510eaa22c6e16f4cbbad2d18610280b563ac0a056328

```text
py -3 -X utf8 -B round97/brainstorm-r112/recompute112-hb.py
HB symbolic tests 615 76188 8479 12127 55582 354
constrained vertices 12 sigma caps 1389/2500 1647/2500 16189/20000 11077/20000 699/1000
strict margin at sigma=.55 77/20000 at true slot worst sigma=.5491 19/4000
frozen witness axes: 4733 10289 2357 left,right D floors 5 600159 s1 trials 1
found [] counts {}
```

## 4. [round97/brainstorm-r113/attack113.py](round97/brainstorm-r113/attack113.py)

SHA-256 ebb4ed029908fb6524207c98eddfec2649cccc81f38ef9c661a5227e0869c067

```text
py -3 -X utf8 -B round97/brainstorm-r113/attack113.py
g upper, g through .250 lower, g through .4799 lower, units 1e-10:
22454249027 21700417683 18731528177
R margin: 10121/2000000
lower J8, lower KJ8, first-line cap, difference to goal; all units 1e-14:
1024899 3324067 473557246411403 255971061654403
Booked pay: 3324067/100000000000000 conservative first-line cap: 473557246411403/100000000000000
```

## 5. [round97/brainstorm-r113/recompute113-cross.py](round97/brainstorm-r113/recompute113-cross.py)

SHA-256 673505396841a8bdc05abceb23e3749456767acb73e078e6f52abcc1eb6e6726

```text
py -3 -X utf8 -B round97/brainstorm-r113/recompute113-cross.py
R margin at a=.026 over 9.851a 10121/2000000
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
directed upper/lower/lower slope x1e-16 22454249026915696 21700417683657159 18731528177989451
lead paper positive truncated polynomial (independent) 0.000000010248997839121148 0.000000010248997839121149
closed form directed lower-integrand J 0.000000010249016480571478 0.000000010249016480571479
old rounded checks units 1e-14 1024899 3324067
closed form K credit bracket 0.000000033240737641602281 0.000000033240737641602282
conservative disjoint sum lower 0.000000075803202427151042
old exact 4.735572497354691401450000 combined exact value up 4.735572421551488974298958 at 1e-14 from exact old 4.73557242155149 from displayed old up 4.73557242155150
old exact 4.731121330027691401450000 combined exact value up 4.731121254224488974298958 at 1e-14 from exact old 4.73112125422449 from displayed old up 4.73112125422450
```

## 6. [round97/brainstorm-r113/recompute113-simplex.py](round97/brainstorm-r113/recompute113-simplex.py)

SHA-256 d9dcdfdf21c4a15b1ef115e6c4cee0162667446ed2228bfcb1feb8c9b8a4638b

```text
py -3 -X utf8 -B round97/brainstorm-r113/recompute113-simplex.py
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
domain 123/1000 139/1000 vertex ['139/1000', '123/1000', '123/1000', '123/1000', '123/1000', '123/1000', '123/1000', '123/1000']
  R enclosure -3.454808138676840000000000 -3.452462425217650000000000 Q+Z up -0.988223000000000000000000 |amplitude| down 0.988223000000000000000000 ordinary mass down 0.000000000000022161987962 K-credit down 0.000000000000070195147464
domain 3/25 4/25 vertex ['4/25', '3/25', '3/25', '3/25', '3/25', '3/25', '3/25', '3/25']
  R enclosure -3.454808138676840000000000 -3.438395885013450000000000 Q+Z up -0.475090000000000000000000 |amplitude| down 0.475090000000000000000000 ordinary mass down 0.000000000013526603980851 K-credit down 0.000000000009902138919864
domain 14/125 18/125 vertex ['18/125', '18/125', '18/125', '3/25', '14/125', '14/125', '14/125', '14/125']
  R enclosure -3.454808138676840000000000 -3.196307630066630000000000 Q+Z up -0.569360000000000000000000 |amplitude| down 0.569360000000000000000000 ordinary mass down 0.000000004618040428000075 K-credit down 0.000000004855345032188687
domain 107/1000 149/1000 vertex ['149/1000', '149/1000', '149/1000', '1/8', '107/1000', '107/1000', '107/1000', '107/1000']
  R enclosure -3.454808138676840000000000 -2.846030110616520000000000 Q+Z up -0.420935000000000000000000 |amplitude| down 0.420935000000000000000000 ordinary mass down 0.000000036600239982603702 K-credit down 0.000000021033060461881145
domain 51/500 149/1000 vertex ['149/1000', '149/1000', '149/1000', '29/200', '51/500', '51/500', '51/500', '51/500']
  R enclosure -3.454808138676840000000000 -2.496909697763930000000000 Q+Z up -0.361275000000000000000000 |amplitude| down 0.361275000000000000000000 ordinary mass down 0.000000100545625355544486 K-credit down 0.000000042562532427151042
domain lower K credit exact ('123/1000', '139/1000') 51712112914146008/736690708436071872711181640625
domain lower K credit exact ('3/25', '4/25') 14939778531139/1508742570877075195312500
domain lower K credit exact ('14/125', '18/125') 143075502858585849904/29467628337442874908447265625
domain lower K credit exact ('107/1000', '149/1000') 125366809736973912199281/5960464477539062500000000000000
domain lower K credit exact ('51/500', '149/1000') 11690148676890850314411763/274658203125000000000000000000000
old exact credits 0.001080833459460000000000 0.016392578743848598550000
old exact envelope 4.735572497354691401450000 old cap up 4.73557249735470 new cap up 4.73557245479216
old exact envelope 4.731121330027691401450000 old cap up 4.73112133002770 new cap up 4.73112128746516
```

## 7. [round97/brainstorm-r112/recompute112-hb.py](round97/brainstorm-r112/recompute112-hb.py) --held

SHA-256 c719a000f7aa2a69fb25510eaa22c6e16f4cbbad2d18610280b563ac0a056328

```text
py -3 -X utf8 -B round97/brainstorm-r112/recompute112-hb.py --held
held 27 {'rows': 2311, 'F exact 0': 1777, 'both composite 0': 1777, 'F differs by power': 0, 'prime both': 40, 'negative I_L': 0, 'F exact +': 173, 'both composite +': 173, 'F exact -': 361, 'both composite -': 361}
held 28 {'rows': 3165, 'F exact +': 263, 'both composite +': 263, 'F differs by power': 0, 'prime both': 53, 'negative I_L': 0, 'F exact -': 457, 'both composite -': 457, 'F exact 0': 2445, 'both composite 0': 2445}
```

## 8. [round97/brainstorm-r112/recompute112-hb.py](round97/brainstorm-r112/recompute112-hb.py) --fallback

SHA-256 c719a000f7aa2a69fb25510eaa22c6e16f4cbbad2d18610280b563ac0a056328

```text
py -3 -X utf8 -B round97/brainstorm-r112/recompute112-hb.py --fallback
frozen witness axes: 4733 10289 2357 left,right D floors 5 600159 s1 trials 4096
witness - (83743838519761245, 4733, 10289, 1719662385, (3, 5, 7, 41, 173, 2309), 2357, 35529842392771, (600403, 59176657), -1, 1, Fraction(-1, 1))
witness + (127855937147788889, 4733, 10289, 2625495197, (13, 4909, 41141), 2357, 54245200317263, (600701, 90303163), 1, 1, Fraction(1, 1))
found ['+', '-'] counts {'CRT slots +': 20, 'CRT slots -': 2}
```
