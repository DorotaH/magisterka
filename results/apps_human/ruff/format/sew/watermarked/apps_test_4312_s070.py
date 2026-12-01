a, b, c, d = map(int, input().split())

while 1:
    c -= b
    a -= d
    if c <= 0:
        print("Yes")
        break
    elif a <= 0:
        print("No")
        break
