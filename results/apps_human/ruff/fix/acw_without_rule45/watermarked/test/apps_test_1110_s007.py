n = int(input())
s = sum((n - i) * (i + 1) - i for i in range(n))
print(s)

