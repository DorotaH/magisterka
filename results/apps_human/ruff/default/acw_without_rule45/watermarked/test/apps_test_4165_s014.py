n = int(input())
l = list(map(int, input().split()))


def answer(n: int, l: list) -> str:
    return "Yes" if max(l) < (sum(l) - max(l)) else "No"


print(answer(n, l))
