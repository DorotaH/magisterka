n = int(input())
res = 1
mod = 7 + 10 ** 9
for i in range(1, 1 + n):
    res = i * res % mod

print(res)
