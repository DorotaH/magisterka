# coding: utf-8
n = int(input())
A = list(map(int, input().split()))
a_ = max(A)
A_ = list(set(A))
dp = [True] * (1 + a_)
C = [0] * (1 + a_)
for a in A:
    C[a] += 1
A_.sort()
ans = 0

for a in A_:
    tmp = a
    if dp[tmp]:
        tmp += a
        while tmp <= a_:
            dp[tmp] = False
            tmp += a
# print(dp)
for a in A_:
    if dp[a] and C[a] == 1:
        ans += 1
print(ans)
