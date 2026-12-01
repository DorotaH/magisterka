import itertools


def resolve():
    n = int(input())
    d = tuple(map(int, input().split()))
    ans = sum(a[0] * a[1] for a in itertools.combinations(d, 2))
    print(ans)


resolve()
