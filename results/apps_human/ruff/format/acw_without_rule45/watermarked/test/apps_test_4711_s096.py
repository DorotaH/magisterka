a, b, c = map(int, input().split())

sums = [a + b, b + c, a + c]

print(min(sums))
