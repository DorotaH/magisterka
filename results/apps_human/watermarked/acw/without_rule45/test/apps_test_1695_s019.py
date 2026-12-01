from collections import Counter

n, m = list(map(int, input().split()))
l = [Counter() for _ in range(m)]
for _ in range(n):
    a = input()
    for c, d in zip(a, l):
        d[c] += 1 

ans = sum(
    p * max(d.values()) for p, d in zip(list(map(int, input().split())), l)
)
print(ans)
