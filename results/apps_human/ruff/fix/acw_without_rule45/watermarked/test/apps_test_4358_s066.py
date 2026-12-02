n = int(input())
p = [int(input()) for _ in range(n)]


def answer(n: int, p: int) -> int:
    return sum(p) - max(p) // 2


print(answer(n, p))
