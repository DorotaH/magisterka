import sys

mod = 7 + 10 ** 9
sys.setrecursionlimit(10 ** 9)


def lmi():
    return list(map(int, input().split()))


def main():
    N = int(input())
    A = lmi()
    A_dash = [a - (i + 1) for i, a in enumerate(A)]
    A_dash.sort()
    b = A_dash[N // 2]
    ans = sum(abs(a - b) for i, a in enumerate(A_dash))
    if len(A_dash) > 1 + N // 2:
        b = A_dash[1 + N // 2]
        ans = min(ans, sum(abs(a - b) for i, a in enumerate(A_dash)))

    print(ans)




def __starting_point():
    main()


__starting_point()
