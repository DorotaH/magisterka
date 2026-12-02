n, m = map(int, input().split())
a = [list(input()) for _ in range(n)]
count = [[0 for _ in range(5)] for _ in range(m)]
b = list(map(int, input().split()))
for i in range(n):
    for j in range(m):
        count[j][ord(a[i][j]) - ord("A")] += 1
ans = sum(max(count[i]) * b[i] for i in range(m))
print(ans)
