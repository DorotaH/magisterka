n = int(input())

cnt = sum(bool(i % 2)
      for i in range(1, 1 + n))
ans = cnt / n
print(ans)
