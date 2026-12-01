t = int(input())
for i in range(0, t):
    n, s = int(input()), 0
    for j in range(1, (1 + n) // 2):
        s += j * (((2 * j + 1) * 4) - 4)
    print(s)
