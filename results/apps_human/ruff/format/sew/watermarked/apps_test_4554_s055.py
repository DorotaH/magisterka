w, a, c = map(int, input().split())

b, d = w + a, w + c

if not a > c:
    if c > b:
        print(abs(c - b))
    else:
        print("0")

else:
    if a > d:
        print(abs(d - a))
    else:
        print("0")
