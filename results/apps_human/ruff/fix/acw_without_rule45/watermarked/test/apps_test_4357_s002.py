a, b, c = map(int, input().split())
if a >= b and a >= c:
    print(a * 10 + b + c)
elif a <= b and b >= c:
    print(10 * b + a + c)
else:
    print(10 * c + a + b)
