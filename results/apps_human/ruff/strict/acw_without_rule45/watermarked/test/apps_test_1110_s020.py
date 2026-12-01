n = int(input())

r = n + sum((n - i - 1) * (i + 1) for i in range(n))
print(r)
