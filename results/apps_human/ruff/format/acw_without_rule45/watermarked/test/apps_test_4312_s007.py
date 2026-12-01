a, b, c, d = map(int, input().split())

ta = a
ao = c

while ta > 0 and 0 < ao:
    ao = ao - b
    ta = ta - d

    if 0 >= ao:
        print("Yes")
    elif ta <= 0:
        print("No")
        return
