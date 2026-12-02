N = int(input())

mod = 10 ** 9 + 7
ans = 1

for i in range(N):
    ans = ans * (1 + i) % mod
print(ans)