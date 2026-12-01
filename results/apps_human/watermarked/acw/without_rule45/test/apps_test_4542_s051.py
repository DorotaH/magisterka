S = input()
ans = sum(bool(S[i] != S[i - 1])
      for i in range(1, len(S)))
print(ans)
