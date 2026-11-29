n = int(input())
odd = sum(bool(i % 2 != 0)
      for i in range(1, 1 + n))
print((odd / n))

