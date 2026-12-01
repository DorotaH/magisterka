def win(a, b, c, d):
    if a > d and b > c:
        return 1
    return 0


a = {}
b = {}
for i in range(0, 2):
    a[i * 2], b[i * 2] = list(map(int, input("").split()))
    a[i * 2 + 1], b[i * 2 + 1] = list(map(int, input("").split()))
    h = b[i * 2]
    b[i * 2] = b[i * 2 + 1]
    b[i * 2 + 1] = h
if (1 == win(a[0], b[0], a[2], b[2]) * win(a[0], b[0], a[3], b[3])) or (
    1 == win(a[1], b[1], a[2], b[2]) * win(a[1], b[1], a[3], b[3])
):
    print("Team 1")
    return
if (
    (1 == win(a[2], b[2], a[0], b[0]) * win(a[2], b[2], a[1], b[1]))
    or (1 == win(a[3], b[3], a[0], b[0]) * win(a[3], b[3], a[1], b[1]))
    or (1 == win(a[2], b[2], a[0], b[0]) * win(a[3], b[3], a[1], b[1]))
    or (1 == win(a[2], b[2], a[1], b[1]) * win(a[3], b[3], a[0], b[0]))
):
    print("Team 2")
    return
print("Draw")
