n = int(input())
m = 1
ans = 0
for _ in range(1, 1 + n):
    m *= 2
    ans += m
print(ans)
