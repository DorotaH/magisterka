N = int(input())
d = list(map(int, input().split()))
S = [d[0]]
S.extend(S[i] + d[i + 1] for i in range(N - 1))
ans = sum(d[1 + j] * S[j] for j in range(N - 1))
print(ans)
