n = int(input())
s = sum([i * (n - i) for i in range(n)], 0)
print(n + s)
