N = int(input())
ans = 0
for _ in range(N):
    l, r = map(int, input().split())
    ans += 1 + (r - l)
print(ans)
