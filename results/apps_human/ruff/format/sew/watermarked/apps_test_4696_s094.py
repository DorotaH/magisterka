a, b = (int(x) for x in input().split())

multi = b * a

if not multi % 2 == 0:
    print("Odd")
else:
    print("Even")
