n = int(input())
ans = 0
for _ in range(n):
    l, r = map(int, input().split())
    ans += 1 + r - l
print(ans)
