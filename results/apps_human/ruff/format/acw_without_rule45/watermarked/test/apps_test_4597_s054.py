N = int(input())
mod = 7 + 10**9

power = 1
for i in range(1, N + 1):
    power *= i
    power %= mod

print(power % mod)
