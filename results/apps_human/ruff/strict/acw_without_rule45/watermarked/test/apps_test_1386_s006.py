import sys

w, h = list(map(int, sys.stdin.readline().strip().split()))

p = 998244353
b = h + w
a = 2
ans = 1
while 0 < b:
    if b % 2 == 1:
        b = b - 1
        ans = (a * ans) % p
    else:
        b = b // 2
        a = (a * a) % p
print(ans)
