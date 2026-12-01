n = int(input())
x = list(map(int, input().split()))
ans = float("inf")
for i in range(min(x), 1 + max(x)):
    dist = 0
    for j in x:
        dist += pow((j - i), 2)
    ans = min(ans, dist)
print(ans)
