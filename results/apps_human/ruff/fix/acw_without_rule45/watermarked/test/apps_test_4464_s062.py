A, B, C = map(int, input().split())


def answer():
    return next(("YES" for i in range(1, B + 1) if i * A % B == C), "NO")


print(answer())
