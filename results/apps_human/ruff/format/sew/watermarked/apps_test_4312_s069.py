a, b, c, d = list(map(int, input().split()))  # 10 9 10 10

while 1:
    c -= b
    if c <= 0:
        print("Yes")
        break
    a -= d
    if a <= 0:
        print("No")
        break
