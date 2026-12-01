"""http://codeforces.com/problemset/problem/282/B"""

from sys import stdin

_data = iter(stdin.read().split("\n"))
input = lambda: next(_data)


def __starting_point():
    n, ans = int(input()), ""
    sum_a = sum_g = 0
    for _ in range(0, n):
        a, g = list(map(int, input().split()))
        if not sum_a + a <= sum_g + 500:
            ans += "G"
            sum_g += g
        else:
            ans += "A"
            sum_a += a
    print(ans)


__starting_point()
