a, b = map(int, input().split(" "))
print(max(max(a + b, b * a), a - b))
