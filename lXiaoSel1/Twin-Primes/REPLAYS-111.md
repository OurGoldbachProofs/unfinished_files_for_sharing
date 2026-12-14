# R111 分享版的七项有限复算

[返回路线图](ROUTES.zh.md) · [早期九项](../REPLAYS.md) · [全部文件散列](../SHA256SUMS.txt)

在本页所在的 Twin-Primes 目录下运行。原始六素脚本务必传入 --replay，省略它会读取预存结果。两套六素计算均使用 Windows .NET Framework 4 的 x64 C# 编译器，在临时目录编译随附源码。时间行仅供参考。复跑没有重证解析输入，也没有用有限整数替代无穷极限。

## 怎么读结果

- 第 1 项用原算法重算 3,560,070 个单元，核对全部预存整数。按 $10^{-14}$ 还原时，第一行上界为 4.73557249735470。第二个更小数字对应含负四素项的表达式。
- 第 2、3 项保留同一组 L48 系数，采用另一种定向取整。两次 target 检验均通过。新算法自己的更强常数仅作对照，未替代正文。
- 第 4、5 项核对两套局部网格和有限例子。第 6 项核对第 65 批的逆元窗口。第 7 项回到原 L48 平方计算。

## 复现范围

本页列出的命令均在分享副本退出码为 0，下面保留标准输出。其他脚本按研究资料附上，未逐一运行。完整文件下载后再复跑，保持目录结构。推荐先审读要执行的脚本，部分历史试算还需要 NumPy、SciPy、SymPy、PowerShell 7 或旧版本 Git 源树。没有随附平台原始回包、整篇第三方论文、私下交流原件或编译缓存。

第 72、74 轮的两份数表程序沿用 .py.txt 文件名，只作输入。涉及它们的新增程序已调整引用位置。第 94–96 轮的三个可选 --source 检查使用环境变量 TP_MAIN_RO 指向调用者自备的公开主仓 Git 副本。相应脚本的下游指纹也按分享版调整。稿件中的早期散列指当时的源件。

另核对了两处历史入口。R93 的 lean_triangle_source.py 需显式传入含指定提交及源文件的 Git 仓库路径，已和 lean_triangle_check.py 各复跑一次。LD41 的 ratio41.py 直接校验随附的 try41.txt，加 --replay 会编译并逐行比对。分享版复跑通过，未改写输入。

## 1. [round97/long-divisors/six71.py](round97/long-divisors/six71.py)

SHA-256 `f267b208c2b0d6919e7999409507431dd9d0d08d734a4a9fb6500d92d8d26bd1`

```text
py -3 -X utf8 -B round97/long-divisors/six71.py --replay
mesh; cells all/pairs; hits/credit all, pairs, >=.125 third, >=.20 sum 200 (3560070, 2334287, 2573425, 5054274412205, 2009842, 2934251758347, 859156, 2833632530627, 1452527, 4462514349312)
K J6, caps at 1e14 1639257874384 473557249735470 473112133002770
```

## 2. [round97/brainstorm-r111/recompute-LD71.py](round97/brainstorm-r111/recompute-LD71.py)

SHA-256 `3e598b198bd7ae31b43d3b07ec3869ade799f0a110dbd5616144ea7e0559e769`

```text
py -3 -X utf8 -B round97/brainstorm-r111/recompute-LD71.py
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
b table 76637 hash a41903ebca132469d0bcef09877af1dd9e5c60605d48bea36a3ed15eb3107924
integer envelope data 02a7361505e5d05240b8a4aeee6532e826c3f8a6bfc5f6037be9c0f4900d3616
3560070 2579305 5082183167918
ties 1091144 paidTies 1054849896269 Rcross 38223 QtopTagChange 102162 possibleZ 2638597

KJ6 lower 0.016483095490340128 target? True
cap up (exact L48 rounded-up input) 4.73548198060820
cap up (exact L48 rounded-up input) 4.73103081328120
```

## 3. [round97/brainstorm-r111/recompute-L48.py](round97/brainstorm-r111/recompute-L48.py)

SHA-256 `b24a9bd64901b20c4bcc6269f25fb6e16342b124c38a22e2914f68c3e987cab1`

```text
py -3 -X utf8 -B round97/brainstorm-r111/recompute-L48.py
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
b table 76637 hash a41903ebca132469d0bcef09877af1dd9e5c60605d48bea36a3ed15eb3107924
pairs 3451 penalties 76637 linear, diag, one, four
0.002165147628487734 0.000415296834570595 0.000509093979853927 0.000159717995383635
L48 sum >= 0.001081038818679579 target? True
```

## 4. [round97/brainstorm-r111/recompute111.py](round97/brainstorm-r111/recompute111.py)

SHA-256 `9d92c619020cf7fc31cbd2313559a6c06b16c15a771937f41da964a3885ef072`

```text
py -3 -X utf8 -B round97/brainstorm-r111/recompute111.py
LD52 positive masses 2057 3048 992 sum 100700039774 hash fd972576f861061db35b0a9824b6236da1b9d014ec9bc8f9151b1851aaccf633
c0 upper 2.245424902689048608 r interval 0.053859272184238312 0.053859272184238313
simplex 96 rows 152096 tie 9216 vol index 884736 units up 10018634686398604604069 raw 0.010018634686398605
triangle 1024 rows 524800 tie 1024 vol index 1048576 units down 33405426980167856850558
upper 0.032493538064743459 lower 0.033405426980167856 gap 0.000911888915424398 full,short,gap,oldI (True, True, True, True)
elapsed s (display only) 1.492
simplex 107 rows 209934 tie 11449 vol index 1225043 units up 10009246916975372049760 raw 0.010009246916975373
triangle 769 rows 296065 tie 769 vol index 591361 units down 33396909832276365537367
upper 0.032463090618295394 lower 0.033396909832276365 gap 0.000933819213980971 full,short,gap,oldI (True, True, True, True)
elapsed s (display only) 2.848
```

## 5. [round97/brainstorm-r111/recompute111-finite.py](round97/brainstorm-r111/recompute111-finite.py)

SHA-256 `0b71d758006b8ae8f1e0c37f655bcc630030418d518e8d80c6b425bb90a2cf57`

```text
py -3 -X utf8 -B round97/brainstorm-r111/recompute111-finite.py
X limits 100003 10 17 315 251 [11, 13, 17] [(11, 13), (11, 17), (11, 19), (11, 23), (13, 17), (13, 19), (13, 23)]
-2 {'shifted': 8393, 'multiple': 21, 'tags': 323, 'composite': 267, 'p not least': 238, 'V3': 342, 'triples': 56, 'V4': 8, 'rough nonsquarefree': 81, 'toy negative': 100, 'u repeated': 78, 'cross p or q': 46, 'u prime power': 2}
witnesses {'p not least': (100045, 11, 17, 535, (5, 107)), 'toy negative': (102765, 13, 17, 465, (3, 5, 31)), 'u repeated': (104481, 13, 19, 423, (3, 3, 47)), 'cross p or q': (104949, 13, 23, 351, (3, 3, 3, 13)), 'u prime power': (154375, 13, 19, 625, (5, 5, 5, 5))}
2 {'shifted': 8392, 'multiple': 26, 'rough nonsquarefree': 84, 'V3': 335, 'tags': 321, 'triples': 58, 'composite': 263, 'p not least': 229, 'u repeated': 78, 'u prime power': 6, 'cross p or q': 53, 'toy negative': 106, 'V4': 12}
witnesses {'p not least': (101361, 13, 23, 339, (3, 113)), 'u repeated': (102557, 13, 23, 343, (7, 7, 7)), 'u prime power': (102557, 13, 23, 343, (7, 7, 7)), 'cross p or q': (103455, 11, 19, 495, (3, 3, 5, 11)), 'toy negative': (103455, 11, 19, 495, (3, 3, 5, 11))}
X limits 237011 12 22 485 380 [13, 17, 19] [(13, 17), (13, 19), (13, 23), (13, 29), (13, 31), (13, 37), (17, 19), (17, 23), (19, 23)]
-2 {'shifted': 18558, 'multiple': 40, 'tags': 564, 'composite': 453, 'u repeated': 142, 'p not least': 411, 'V3': 638, 'rough nonsquarefree': 113, 'toy negative': 182, 'triples': 111, 'V4': 12, 'cross p or q': 66, 'u prime power': 9}
witnesses {'u repeated': (237861, 13, 19, 963, (3, 3, 107)), 'p not least': (237861, 13, 19, 963, (3, 3, 107)), 'toy negative': (238095, 13, 37, 495, (3, 3, 5, 11)), 'cross p or q': (254449, 13, 23, 851, (23, 37)), 'u prime power': (254449, 13, 37, 529, (23, 23))}
2 {'shifted': 18557, 'multiple': 34, 'rough nonsquarefree': 123, 'tags': 567, 'composite': 462, 'p not least': 409, 'toy negative': 175, 'V3': 658, 'u repeated': 144, 'cross p or q': 58, 'triples': 105, 'u prime power': 7, 'V4': 15}
witnesses {'p not least': (237705, 13, 23, 795, (3, 5, 53)), 'toy negative': (237705, 13, 23, 795, (3, 5, 53)), 'u repeated': (240149, 13, 29, 637, (7, 7, 13)), 'cross p or q': (240149, 13, 29, 637, (7, 7, 13)), 'u prime power': (273125, 19, 23, 625, (5, 5, 5, 5))}
```

## 6. [community/batch65/inverse_check.py](community/batch65/inverse_check.py)

SHA-256 `56f75a266474d545f70f8fb6767306f541ba52ab462e98b8b30ffecd7a989780`

```text
py -3 -X utf8 -B community/batch65/inverse_check.py
phases/windows/off-arc/on-arc 4860 972 478 494
Selberg supports 3 5 10 18
exponents 0.220513 0.3111035 0.9134095 0.9227125 -0.0726895
```

## 7. [round97/literature/pair-square97.py](round97/literature/pair-square97.py)

SHA-256 `fea3cede1eeabd27e425b3c6aabda98e141f492d0924e73903c78477a5d5e9a3`

```text
py -3 -X utf8 -B round97/literature/pair-square97.py
slots, positive, directions +/- (units 1e-14): 5043 76637 216494227827 41529683709 50909398434 15971799739
saving down; two caps up 1e-14 108083345946 475196507609854 474751390877154
toy -2 44113 28077 0 13076 1084
toy 2 44170 28129 0 13068 1057
```
