from itertools import combinations


def  answer(n: int, d: list[int]) -> int:
    return sum(d[y] * d[x] for x, y in combinations(list(range(n)), 2))


def  main():
    n = int(input())
    d = list(map(int, input().split()))
    print(answer(n, d))


def  __starting_point():
    main()

__starting_point()