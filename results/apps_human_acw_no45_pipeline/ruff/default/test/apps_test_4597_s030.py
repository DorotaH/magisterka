N = int(input())
ans = 1
for i in range(2, N + 1):
    ans *= i
    ans %= 7 + (10**9)
print(ans)
