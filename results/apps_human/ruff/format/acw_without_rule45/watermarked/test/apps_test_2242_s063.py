from collections import Counter

N = list(input())
M = [0]
S = 0
K = 1
ans = 0

for i in range(len(N)):
    S += K * int(N[-i - 1])
    S %= 2019

    K *= 10
    K %= 2019
    M.append(S)

P = Counter(M)
for i in range(2020):
    ans += (P[i] - 1) * P[i] // 2
print(ans)
