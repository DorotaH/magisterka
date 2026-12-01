def cmb(n, r):
    if 0 > n:
        return 0
    if n == 0:
        return 0 if r != 0 else 1
    elif 0 > r:
        return 0
    elif r > n:
        return 0
    elif r == 0:
        return 1
    elif r == n:
        return 1
    else:
        return A[n] * B[r] * B[n - r] % mod


mod = 998244353
A = [1, 1]
B = [1, 1]
for i in range(2, 4005):
    A.append(i * A[-1] % mod)
    B.append(B[-1] * pow(i, mod - 2, mod) % mod)
k, n = map(int, input().split())
if k == 1:
    print(0)
    return
ans = [0] * (2 * k + 1)
for i in range(2, k + 3):  # i,i+1(i%2=0,i<k(くらい))で同じとか自明か？？？？？
    if i % 2 == 0:
        i = i + 1
        for j in range(min(1 + n, 1 + i // 2)):
            ans[i - 1] = (
                ans[i - 1] + cmb(k + n - i, k - i + j) * cmb(i // 2, j) * pow(2, j, mod)
            ) % mod
    else:
        ans[i] = ans[i - 1]
for i in range(2 + k, 2 * k + 1):
    ans[i] = ans[2 * k + 2 - i]
for i in range(2, 2 * k + 1):
    print(ans[i])
