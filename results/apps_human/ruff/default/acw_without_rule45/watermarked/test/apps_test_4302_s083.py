a, b = map(int, input().split())
print(max(min(a, b), max(a, b) - 1) + max(a, b))
