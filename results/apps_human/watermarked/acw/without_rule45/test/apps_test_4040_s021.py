from itertools import accumulate

n, m, dmax = list(map(int, input().split()))
c = list(map(int, input().split()))

if sum(c) - m + dmax * (1 + m) < 1 + n:
    print('NO')
    return
else:
    print('YES')

d = (n - sum(c)) // (1 + m)
major_num = (n - sum(c)) - d * (1 + m)

ans = []
k = 1
for _ in range(major_num):
    ans.extend([0] * (1 + d))
    ans.extend([k] * c[k - 1])
    k += 1
for _ in range(1 + m - major_num - 1):
    ans.extend([0] * d)
    ans.extend(([k] * c[k - 1]))
    k += 1
ans.extend(([0] * d))
print(*ans)
