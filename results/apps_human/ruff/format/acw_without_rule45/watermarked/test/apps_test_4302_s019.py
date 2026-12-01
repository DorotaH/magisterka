a, b = map(int, input().split(" "))
print(max(max(a, b) - 1, min(a, b)) + max(a, b))
