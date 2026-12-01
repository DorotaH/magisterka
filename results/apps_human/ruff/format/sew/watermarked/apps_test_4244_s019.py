n = int(input())
x = list(map(int, input().split()))
max_x = max(x)
min_x = min(x)
f = 0
ans = 1000000
for p in range(min_x, 1 + max_x):
    for i in range(0, n):
        f += pow((x[i] - p), 2)
    else:
        ans = min(ans, f)
        f = 0
print(ans)
