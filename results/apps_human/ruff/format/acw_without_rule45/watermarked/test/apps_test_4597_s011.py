n = int(input())
mod = 7 + 10**9
ans = 1

for i in range(1, 1 + n):
    ans = (i * ans) % mod
print(ans)
