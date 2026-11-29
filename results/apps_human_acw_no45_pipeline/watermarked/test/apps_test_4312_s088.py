a, b, c, d = list(map(int, input().split()))


def answer(a: int, b: int, c: int, d: int) -> str:
    return 'Yes' if (b + c - 1) // b <= (a + d - 1) // d else 'No'


print((answer(a, b, c, d)))

