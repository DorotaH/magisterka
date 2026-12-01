def solve():
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")
    return


def main():
    t = int(input())
    for i in range(0, t):
        solve()
    return


def __starting_point():
    main()


__starting_point()
