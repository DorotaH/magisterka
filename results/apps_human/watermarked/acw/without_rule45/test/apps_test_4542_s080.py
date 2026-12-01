S = str(input())
ans = sum(bool(S[i - 1] != S[i])
      for i in range(1, len(S)))
print(ans)
