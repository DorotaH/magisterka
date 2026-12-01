n = int(input())
x = list(map(int, input().split()))
ans = float("inf")
for i in range(min(x), 1 + max(x)):
    dist = sum((j - i) ** 2 for j in x)
    ans = min(ans, dist)
print(ans)
