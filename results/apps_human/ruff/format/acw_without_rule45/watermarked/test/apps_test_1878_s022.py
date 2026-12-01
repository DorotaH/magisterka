n = int(input())
a = [[0 for _ in range(100)] for _ in range(100)]
for _ in range(n):
    y1, x1, y2, x2 = list(map(int, input().split()))
    for i in range(y1 - 1, y2):
        for j in range(x1 - 1, x2):
            a[i][j] += 1
ans = sum(sum(ii) for ii in a)
print(ans)
