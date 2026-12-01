def solve(a, b):
    if not a * b % 2 == 0:
        print("Odd")
    else:
        print("Even")


def __starting_point():
    a, b = list(map(int, input().split()))
    solve(a, b)


__starting_point()
