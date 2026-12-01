from typing import List


def answer(h: int, w: int, c: List[str]) -> str:
    result = ""
    for i in c:
        for j in range(2):
            result += f"{i}\n"

    return result[:-1]


def main():
    h, w = list(map(int, input().split()))
    c = []
    for _ in range(h):
        c.append(input())
    print((answer(h, w, c)))


def __starting_point():
    main()


__starting_point()
