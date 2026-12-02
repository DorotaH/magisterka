a, b, c = map(int, input().split())
if a <= b <= c:
    print(int(str(c) + str(b)) + a)
elif c <= b <= a:
    print(int(str(a) + str(b)) + c)
elif a <= c <= b:
    print(int(str(b) + str(c)) + a)
elif b <= c <= a:
    print(int(str(a) + str(c)) + b)
elif b <= a <= c:
    print(int(str(c) + str(a)) + b)
else:
    print(int(str(b) + str(a)) + c)