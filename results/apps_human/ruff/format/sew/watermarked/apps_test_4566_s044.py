from typing import List


def answer(n: int, m: int, ab_s: List[List[int]]) -> List[int]:
    roads = []
    for _ in range(n):
        roads.append(0)
    for ab in ab_s:
        a, b = ab
        roads[a - 1] += 1
        roads[b - 1] += 1

    return roads


def main():
    n, m = map(int, input().split())
    ab_s = []
    for _ in range(m):
        ab_s.append(list(map(int, input().split())))
    for i in answer(n, m, ab_s):
        print(i)


def __starting_point():
    main()


__starting_point()
