a, b, c, d = list(map(int, input().split()))  # 10 9 10 10

while True:
    c -= b
    if 0 >= c:
        print("Yes")
        break
    a -= d
    if a <= 0:
        print("No")
        break
