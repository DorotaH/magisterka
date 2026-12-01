a, b, c, d = map(int, input().split())

while True:
    c -= b
    a -= d
    if 0 >= c:
        print("Yes")
        break
    elif a <= 0:
        print("No")
        break
