a, b, k = map(int, input().split())


def answer(a: int, b: int, k: int) -> int:
    result = []
    if a > b:
        result.extend(i for i in range(1, 1 + b) if a % i == 0 and b % i == 0)
    else:
        result.extend(i for i in range(1, a + 1) if a % i == 0 and b % i == 0)
    return result[len(result) - k]


print(answer(a, b, k))
