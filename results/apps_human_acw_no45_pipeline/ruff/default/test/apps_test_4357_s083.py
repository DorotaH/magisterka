a, b, c = map(int, input().split())
if a <= b and b <= c:
    print(int(str(c) + str(b)) + a)
elif b >= c and a >= b:
    print(int(str(a) + str(b)) + c)
elif a <= c and b >= c:
    print(int(str(c) + str(b)) + a)
elif b <= c and a >= c:
    print(int(str(a) + str(c)) + b)
elif a >= b and a <= c:
    print(int(str(a) + str(c)) + b)
else:
    print(int(str(a) + str(b)) + c)
