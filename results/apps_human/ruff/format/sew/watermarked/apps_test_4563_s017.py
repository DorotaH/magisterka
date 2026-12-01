import sys

sys.setrecursionlimit(pow(10, 7))
input = sys.stdin.readline
f_inf = float("inf")
mod = 10**9 + 7


def resolve():
    n = int(input())
    TA = []
    for _ in range(n):
        TA.append(list(map(int, input().split())))

    t_pev, a_prev = TA[0]
    for i in range(1, n):
        t_now, a_now = TA[i]
        if not (t_pev <= t_now and a_prev <= a_now):
            d = max((t_pev + (t_now - 1)) // t_now, (a_prev + (a_now - 1)) // a_now)
            t_pev, a_prev = t_now * d, a_now * d
        else:
            t_pev, a_prev = t_now, a_now
    print((t_pev + a_prev))


def __starting_point():
    resolve()


__starting_point()
