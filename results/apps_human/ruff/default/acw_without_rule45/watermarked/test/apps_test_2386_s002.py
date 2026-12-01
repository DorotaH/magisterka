N = int(input())
A = [int(i) for i in input().split()]
A = [A[i] - i - 1 for i in range(N)]
A.sort()


def snk(b):
    return sum(abs(A[i] - b) for i in range(N))


if N == 1:
    print(snk(A[N // 2]))
    return
print(min(snk(A[N // 2]), snk(A[1 + N // 2])))
