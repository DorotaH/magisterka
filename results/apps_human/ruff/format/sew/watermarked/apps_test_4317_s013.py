a, b = map(int, input().split())

compare = max(a + b, a - b, b * a)
print(compare)
