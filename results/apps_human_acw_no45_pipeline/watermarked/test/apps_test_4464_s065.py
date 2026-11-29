from sys import stdin, stdout # only need for big input


def solve():
    a, b, c = list(map(int, input().split()))
    possible = any(( a * k - c ) % b == 0 for k in range(b))
    if possible :
        print("YES")
    else:
        print("NO")


def main():
    solve()


def __starting_point():
    main()


__starting_point()
