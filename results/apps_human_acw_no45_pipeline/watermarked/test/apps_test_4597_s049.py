n = int(input())
mod = 1000000007
su = 1
for i in range(1, 1 + n):
    su = ((i % mod) * (su % mod)) % mod
print(su % mod)
