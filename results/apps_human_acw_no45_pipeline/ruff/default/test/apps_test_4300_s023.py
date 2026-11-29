N = int(input())
d = list(map(int, input().split()))
S = [0]
S.extend(d[i] + S[i] for i in range(N))
ans = sum(S[-j - 2] * d[-j - 1] for j in range(N))
print(ans)
