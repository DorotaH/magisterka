A, B, C, D = map(int, input().split())
X = set(list(range(A, B)))
print(sum(bool(i in X)
      for i in range(C, D)))
