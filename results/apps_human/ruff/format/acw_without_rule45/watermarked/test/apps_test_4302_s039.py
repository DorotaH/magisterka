a, b = map(int, input().split())
if a == b:
    print(a + b)
elif 1 <= a - b:
    print(a + a - 1)
else:
    print(b + b - 1)
