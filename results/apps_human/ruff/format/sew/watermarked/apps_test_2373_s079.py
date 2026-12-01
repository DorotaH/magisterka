import math

n, a = int(input()), list(map(int, input().split()))

l = "".join(["o" if 1 + i == a[i] else "x" for i in range(0, n)])
sl = l.split("x")
ss = [len(x) for x in sl]
ans = [math.ceil(i / 2) for i in ss]
print(sum(ans, 0))
