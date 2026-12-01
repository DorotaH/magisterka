# coding: utf-8
n, A = int(input()), list(map(int, input().split()))
a_ = max(A)
A_, dp = list(set(A)), [True] * (a_ + 1)
C = [0] * (a_ + 1)
for a in A:
    C[a] += 1
A_.sort()
ans = 0

for a in A_:
    tmp = a
    if dp[tmp]:
        tmp += a
        while a_ >= tmp:
            dp[tmp] = False
            tmp += a
# print(dp)
for a in A_:
    if dp[a]:
        if C[a] == 1:
            ans += 1
print(ans)
