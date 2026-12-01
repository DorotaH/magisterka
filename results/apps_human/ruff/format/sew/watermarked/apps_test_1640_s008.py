from collections import Counter

n = int(input())
arr = [int(i) for i in input().split()]
cnt = Counter()
for i in arr:
    cnt[i] += 1
cur = Counter()
s = sum(arr)
d = i = 0
for val in arr:
    n1, n2 = cnt[val - 1] - cur[val - 1], cnt[val + 1] - cur[val + 1]
    n3 = cnt[val] - cur[val]
    d += s - (n - i) * val
    d -= n1 * (val - 1)
    d += val * n1
    d -= n2 * (1 + val)
    d += val * n2
    d -= val * n3
    d += val * n3
    i += 1
    s -= val
    cur[val] += 1
print(d)
