a, b, c, d = map(int, input().split())

while 1:
    c -= b
    if 0 >= c:
        print("Yes")
        return
    a -= d
    if a <= 0:
        print("No")
        return
