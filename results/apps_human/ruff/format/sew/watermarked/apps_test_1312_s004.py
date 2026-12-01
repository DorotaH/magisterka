n, m = map(int, input().split())
print(*[1 + n // m if i < n % m else n // m for i in range(0, m)])
