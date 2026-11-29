n = int(input())
l = list(map(int, input().split()))
ans = 1000000
for p in range(1, 101):
    d = sum((x - p) ** 2 for x in l)
    ans = min(d, ans)
print(ans)
