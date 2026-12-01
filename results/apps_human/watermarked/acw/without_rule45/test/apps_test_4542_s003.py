S = str(input())
Sum = sum(bool(S[i] != S[i + 1])
      for i in range(len(S) - 1))
print(Sum)
