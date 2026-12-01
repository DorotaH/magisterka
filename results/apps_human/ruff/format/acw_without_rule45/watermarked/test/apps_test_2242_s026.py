s = input()[::-1]
n = len(s)
p = 2019
S = [0 for _ in range(1 + n)]
ans = [0] * p

x10 = 1
for j, i in enumerate(s):
    S[1 + j] = (S[j] + (int(i) * x10)) % p
    x10 *= 10
    x10 %= p
    ans[S[1 + j]] += 1

cnt = ans[0]
for a in ans:
    cnt += (a * (a - 1)) // 2

print(cnt)
