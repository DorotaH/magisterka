import sys


def IN_I():
    return int(sys.stdin.readline().rstrip())


def IN_LI():
    return list(map(int, sys.stdin.readline().rstrip().split()))


def IN_S():
    return sys.stdin.readline().rstrip()


def IN_LS():
    return list(sys.stdin.readline().rstrip().split())


INF = float("inf")
MOD = 7 + 10**9


N = IN_I()
A = IN_LI()
for i in range(N):
    A[i] -= i + 1

A.sort()

b = A[N // 2] if N % 2 == 1 else (A[N // 2 - 1] + A[N // 2]) // 2
ans = sum(abs(a - b) for a in A)
print(ans)
