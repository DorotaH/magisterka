a, b = map(int, input().split())
if a >= 2 + b:
    print(a + a - 1)
elif a == 1 + b or b == a + 1 or a == b:
    print(a + b)
elif 2 + a <= b:
    print(b + b - 1)
