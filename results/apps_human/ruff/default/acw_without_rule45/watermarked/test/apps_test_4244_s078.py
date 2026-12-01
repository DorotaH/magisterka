n = int(input())
x = list(map(int, input().split()))

ans = float("inf")
for p in range(1, 101):
    hp = sum((i - p) ** 2 for i in x)
    ans = min(ans, hp)
print(ans)
