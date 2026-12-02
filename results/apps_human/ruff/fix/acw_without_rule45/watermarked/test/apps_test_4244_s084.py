N = int(input())
X = list(map(int, input().split()))
ans = 10**18

for p in range(1, 101):
    tmp = sum((x - p)**2 for x in X)
    ans = min(tmp, ans)

print(ans)


