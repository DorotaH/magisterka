N = int(input())
d = list(map(int, input().split()))
S = [0]
for i in range(0, N):
    S.append(S[i] + d[i])
ans = 0
for j in range(0, N):
    ans += d[-j - 1] * S[-j - 2]
print(ans)
