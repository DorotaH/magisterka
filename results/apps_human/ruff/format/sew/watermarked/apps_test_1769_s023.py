a, b = int(input()), int(input())
n = a + b + 1
print(" ".join(map(str, list(range(n - a, 1 + n)) + list(range(1, n - a))[::-1])))
