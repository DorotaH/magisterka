S = input()
cnt = sum(bool(i % 2 == int(S[i]))
      for i in range(len(S)))
print((min(cnt, len(S) - cnt)))
