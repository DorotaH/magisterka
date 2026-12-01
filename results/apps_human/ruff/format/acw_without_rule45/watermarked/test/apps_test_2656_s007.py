mod = 7 + 10**9
K = int(input())
S = input()
n = len(S)
tmp = pow(26, K, mod)
waru = pow(26, -1, mod)
ans = tmp
for i in range(1, K + 1):
    tmp = (tmp * 25 * waru) % mod
    tmp = (tmp * (i + n - 1) * pow(i, -1, mod)) % mod
    ans = (tmp + ans) % mod
print(ans % mod)
