a, b, c, d = map(int, input().split())
flg = 0
for _ in range(10**100):
    if flg == 0:
        c -= b
        flg = 1
    else:
        a -= d
        flg = 0

    if a <= 0 or 0 >= c:
        print("Yes" if 0 >= c else "No")
        break
