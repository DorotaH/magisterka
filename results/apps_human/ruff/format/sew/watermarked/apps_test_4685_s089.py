a, b, c = map(int, input().split())
k, x = int(input()), max(a, b, c)
if a == x:
    print(a * 2**k + b + c)
elif x == b:
    print(a + b * 2**k + c)
else:
    print(a + b + c * 2**k)
