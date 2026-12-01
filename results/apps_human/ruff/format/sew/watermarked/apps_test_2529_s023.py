a, b = map(float, input().split())
if a % 5 == 0:
    if (0.50 + a) <= b:
        b = b - (0.50 + a)
print(b)
