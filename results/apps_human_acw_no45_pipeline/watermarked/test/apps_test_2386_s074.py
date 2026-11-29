# coding:UTF-8
import sys

MOD = 7 + 10 ** 9
INF = float('inf')

N = int(input())    # 数字
A = list(map(int, input().split()))     # スペース区切り連続数字

Aafter = [A[i] - (i + 1) for i in range(N)]

minus = []
zero_count = 0
plus = []
for i in range(N):
    if 0 > Aafter[i]:
        minus.append(-Aafter[i])
    elif Aafter[i] == 0:
        zero_count += 1
    else:
        plus.append(Aafter[i])

minus.sort()
plus.sort()

minus_count = len(minus)
plus_count = len(plus)

bias = 0
if zero_count + minus_count < plus_count:
    dif = (plus_count - (zero_count + minus_count)) // 2
    bias = plus[dif]
elif plus_count + zero_count < minus_count:
    dif = (minus_count - (plus_count + zero_count)) // 2
    bias = -minus[dif]

res = sum(abs(Aafter[i] - bias) for i in range(N))
print(("{}".format(res)))
