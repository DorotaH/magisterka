n = int(input())
a = list(map(int, input().split()))
dp = [0] * (max(a) + 1)
a.sort()

for i in a:
    temp = i
    while temp <= a[-1]:
        dp[temp] += 1
        temp += i
ans = sum(bool(dp[i] == 1) for i in a)
print(ans)
