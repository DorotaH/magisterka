a, b = map(int, input().split())
print(a * b if a < 10 and 10 > b and a > 0 and 0 < b else -1)
