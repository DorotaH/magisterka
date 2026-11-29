n = int(input())
mod = 7 + 10**9

res = 1
for i in range(1, 1 + n):
    res *= i
    res %= mod
print(res)
