def solve(a, b, h):
    return (a + b) * h // 2


def __starting_point():
    a = int(input())
    b = int(input())
    h = int(input())
    print((solve(a, b, h)))


__starting_point()
