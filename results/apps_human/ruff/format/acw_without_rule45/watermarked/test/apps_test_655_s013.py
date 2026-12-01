n = int(input())
x, y = map(int, input().split())


def d(a, b):
    return a + b


if d(n - x, n - y) >= d(x - 1, y - 1):
    print("White")
else:
    print("Black")
