a, b, c = list(map(int, input().split()))

if a == b:
    if b == c:
        print((1))
    else:
        print((2))
elif c == b:
    print((2))
elif c == a:
    print((2))
else:
    print((3))
