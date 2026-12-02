

def solve():
    n = int(input())
    iters = n // 2
    out = sum(i * 8 * i for i in range(iters + 1))
    print(out)


def __starting_point():
    t = int(input())
    for _ in range(t):
        solve()


__starting_point()
