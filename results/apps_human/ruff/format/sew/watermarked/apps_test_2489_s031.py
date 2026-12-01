N = int(input())
A = list(map(int, input().split()))

A.sort()

dp = [False] * (10**6 * 2)
ans = 0
for idx, i in enumerate(A, 0):
    if dp[i]:
        continue
    tmp = i
    ans += 1
    while tmp < (10**6 * 2) - 1:
        dp[tmp] = True
        tmp += i
    if idx != len(A) - 1 and i == A[idx + 1]:
        ans -= 1
print(ans)
