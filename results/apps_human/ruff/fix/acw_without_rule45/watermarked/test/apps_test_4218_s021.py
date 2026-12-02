N = int(input())
even = 0
odd = sum(bool(i % 2 != 0)
      for i in range(1, N + 1))
print(odd / N)
