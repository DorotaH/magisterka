import sys

input = sys.stdin.readline

mod = 998244353

n = int(input())
S = [list(map(int, input().split())) for _ in range(n)]

FACT = [1]
for i in range(1, 10**5 * 3 + 10):
    FACT.append(i * FACT[-1] % mod)

X = [x for x, y in S]
Y = [y for x, y in S]

ANS = 1
for i in range(1, 1 + n):
    ANS = i * ANS % mod

X.sort()
XA = 1
count = 1
for i in range(1, n):
    if X[i] == X[i - 1]:
        count += 1
    else:
        XA = FACT[count] * XA % mod
        count = 1

XA = FACT[count] * XA % mod

Y.sort()
YA = 1
count = 1
for i in range(1, n):
    if Y[i] == Y[i - 1]:
        count += 1
    else:
        YA = FACT[count] * YA % mod
        count = 1
YA = FACT[count] * YA % mod


S.sort()
SA = 1
count = 1
for i in range(1, n):
    if S[i - 1][1] > S[i][1]:
        SA = 0
        break

    if S[i] == S[i - 1]:
        count += 1
    else:
        SA = FACT[count] * SA % mod
        count = 1

SA = FACT[count] * SA % mod



print((ANS - XA - YA + SA) % mod)
