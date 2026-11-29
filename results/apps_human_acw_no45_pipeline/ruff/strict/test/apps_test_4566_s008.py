n, m = map(int, input().split())
ans = []
for _ in range(m):
    a, b = map(int, input().split())
    ans.extend((a, b))
for j in range(1, 1 + n):
    print(ans.count(j))
