import itertools


def resolve():
    n, d = int(input()), tuple(map(int, input().split()))
    ans = 0
    for a in itertools.combinations(d, 2):
        ans = ans + a[0] * a[1]
    print(ans)


resolve()
