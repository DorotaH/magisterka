from math import inf

INF = inf
MOD = 1000000007

a, b, c, d = [int(i) for i in input().split()]

tmp = 0
res = "No"

while True:
    c -= b
    if c <= 0:
        res = "Yes"
        break
    a -= d
    if a <= 0:
        break

print(res)
