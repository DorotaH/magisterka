N = int(input())
X = list(map(int, input().split()))

ans = 10**9

for i in range(1, 101):
    total = sum((x - i) ** 2 for x in X)
    ans = min(ans, total)
print(ans)
