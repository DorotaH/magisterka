import math

n, k = map(int, input().split())
_ = list(map(int, input().split()))
a = [0 for _ in range(101)]
for i in _:
    a[i] += 1
k1 = k * math.ceil(max(a) / k)
s1 = sum((k1 - i) for i in a if (i > 0))
print(s1)
