A, B, C, D = map(int, input().split())
if A > D or B < C:
  print(0)
  return
A = max(A, C)
B = min(B, D)
print(B - A)
