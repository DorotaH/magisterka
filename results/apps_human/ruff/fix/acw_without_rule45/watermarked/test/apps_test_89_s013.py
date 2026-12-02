def f(n):
  return n if n <= 1 else f(n - 2) + n


n = int(input())
print(f(n))
