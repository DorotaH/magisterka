N, M = list(map(int, input().split()))
A = list(map(int, input().split()))


def answer(N: int, M: int, A: list) -> int:
    A = sum(A)
    return -1 if N < A else N - A


print((answer(N, M, A)))
