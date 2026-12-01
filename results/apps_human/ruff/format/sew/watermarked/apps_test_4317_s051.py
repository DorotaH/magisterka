a, b = map(int, input().split())

sum, sub = a + b, a - b
mul = b * a

print(max(sum, sub, mul))
