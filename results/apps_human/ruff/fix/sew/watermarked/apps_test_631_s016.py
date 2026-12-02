def solve():
    n, m=list(map(int, input().split()))
    a=list(map(int, input().split()))
    if not sum(a) == m:
        print("NO")
    else:
        print("YES")


def main():
    t=int(input())
    for  i in  range(t):
        solve()


def __starting_point():
    main()


__starting_point()
