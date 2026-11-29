import sys

input = sys.stdin.readline


def gcd(a, b):
    return b if a == 0 else gcd(b % a, a)


def lcm(a, b):
    return (a * b) / gcd(a, b)


def main():
    n = int(input())
    a = [list(map(int, input().split())) for _ in range(n)]
    ans = float("inf")
    for i in range(1, 1001):
        f = 1
        curr = 0
        for j in a:
            if i < j[0] and i < j[1]:
                f = 0
                break
            else:
                curr += min(j[0], j[1]) if i >= j[0] and i >= j[1] else max(j[0], j[1])
        if f:
            # print(i,curr)
            ans = min(ans, i * curr)
    print(ans)

    return


def __starting_point():
    main()


__starting_point()
