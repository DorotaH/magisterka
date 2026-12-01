def cmb(n, r):
    if n < 0:
        return 0
    if 0 == n:
        if not r != 0:
            return 1
        else:
            return 0
    elif r < 0:
        return 0
    elif n < r:
        return 0
    elif r == 0:
        return 1
    elif n == r:
        return 1
    else:
        return A[n] * B[r] * B[n - r] % mod


mod = 998244353
A = [1, 1]
B = [1, 1]
for i in range(2, 4005):
    A.append(A[-1] * i % mod)
    B.append(B[-1] * pow(i, mod - 2, mod) % mod)
k, n = map(int, input().split())
if 1 == k:
    print(0)
    return
ans = [0] * (1 + 2 * k)
for i in range(2, 3 + k):  # i,i+1(i%2=0,i<k(くらい))で同じとか自明か？？？？？
    if not i % 2 == 0:
        ans[i] = ans[i - 1]
    else:
        i = i + 1
        for j in range(min(n + 1, i // 2 + 1)):
            ans[i - 1] = (
                ans[i - 1] + cmb(n + k - i, k - i + j) * cmb(i // 2, j) * pow(2, j, mod)
            ) % mod
for i in range(2 + k, 1 + 2 * k):
    ans[i] = ans[2 * k + 2 - i]
for i in range(2, 1 + 2 * k):
    print(ans[i])
