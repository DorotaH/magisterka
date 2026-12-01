n = int(input())
print(max((1 + i) * (n - i) for i in range(0, n)))
