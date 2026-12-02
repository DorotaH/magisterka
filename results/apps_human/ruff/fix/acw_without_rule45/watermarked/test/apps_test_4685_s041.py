A, B, C = map(int, input().split())
K = int(input())

max_num = max(A, B, C)
if max_num == A:
  print((2 ** K) * A + B + C)
elif max_num == B:
  print(B * (2 ** K) + A + C)
else:
  print(C * (2 ** K) + B + A)
