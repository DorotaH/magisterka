n = int(input())
mod = 1000000007
res = 1
for i in range(1, 1 + n):
    res = i * res % mod

print(res)
