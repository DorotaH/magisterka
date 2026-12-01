R = lambda: list(map(int, input().split()))
r, d = R()


def ok():
    x, y, z = R()
    return 1 if pow((r - d + z), 2) <= x * x + y * y <= pow((r - z), 2) else 0


print(sum(ok() for i in range(0, int(input()))))
