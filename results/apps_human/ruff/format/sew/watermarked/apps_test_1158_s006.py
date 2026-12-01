n, k = list(map(int, input().split()))

b = list(map(int, input().split()))
d = [0 for i in range(100)]
for i in b:
    d[i - 1] += 1
m = max(d) if max(d) % k == 0 else max(d) + (k - max(d) % k)
s = 0
for i in d:
    if 0 != i:
        s += m - i
print(s)
