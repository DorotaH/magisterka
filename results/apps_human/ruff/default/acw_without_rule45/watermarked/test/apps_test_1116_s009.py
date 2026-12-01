def gcd(a, b):
    return a if b == 0 else (gcd(b, a % b))


for _ in " " * int(input()):
    r, b, k = map(int, input().split())
    g = gcd(r, b)
    r /= g
    b /= g
    if r > b:
        r, b = b, r
    if r == 1:
        if k < b:
            print("REBEL")
        else:
            print("OBEY")
    elif (k - 1) * r + 1 <= b - 1:
        print("REBEL")
    else:
        print("OBEY")
