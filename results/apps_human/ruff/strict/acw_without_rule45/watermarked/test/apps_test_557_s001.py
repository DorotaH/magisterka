n, m = map(int, input().split())
d = [list(map(int, input().split())) for _ in range(n)]
k = 0
for i in d:
    if i[0] <= k:
        k = max(k, i[1])
if k >= m:
    print("YES")
else:
    print("NO")
