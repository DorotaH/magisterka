t = int(input())
for _ in range(t):
    n = int(input())
    s = sum(j * ((2 * j + 1) * 4 - 4) for j in range(1, (1 + n) // 2))
    print(s)
