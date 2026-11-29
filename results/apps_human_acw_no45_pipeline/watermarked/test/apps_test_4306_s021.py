A, B, C, D = map(int, input().split())
ans = sum(bool(C <= i <= D)
      for i in range(A, B + 1))
if ans > 0:
  ans -= 1
print(ans)
