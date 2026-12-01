from collections import Counter
n = int(input())


def factorization(n):
    c = Counter()
    temp = n
    for i in range(2, 1 + int(-(-n**0.5 // 1))):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            c[i] = cnt
    if temp != 1:
        c[temp] = 1
    if not c:
        c[n] = 1
    c[1] = 0
    return c


def isOk(c):
    ret = 1
    for _, v in c.items():
        ret *= (1 + v)
    return ret


c = Counter([])
for i in range(1, 1 + n):
    c += factorization(i)

# cから適当に約数を選んで約数の個数が75となるように選ぶ
# factorization(75): [5,2][3,1]
lc = [[k, v] for k, v in c.items()]

ans = 0
# 一つの素因数が75個
f75 = sum(bool(74 <= v)
      for v in c.values())
ans += f75
# 3, 3, 5のパターン
f3 = sum(bool(2 <= v)
     for v in c.values())
f5 = sum(bool(v >= 4)
     for v in c.values())
f15 = sum(bool(14 <= v)
      for v in c.values())
f25 = sum(bool(24 <= v)
      for v in c.values())
ans += (f5 - 1) * f15
ans += (f3 - 1) * f25
if 2 <= f5:
    ans += ((f5 - 1) * f5 // 2) * (f3 - 2)
print(ans)
