import bisect

N = int(input())
A = sorted(list(map(int, input().split())))
m = A[-1]
i = bisect.bisect_left(A, m / 2)
if 0 == i:
    print(m, A[0])
    return
if i == N - 1:
    print(m, A[-2])
    return
a = A[i - 1]
b = A[i]
if abs(a * 2 - m) > abs(b * 2 - m):
    print(m, b)
else:
    print(m, a)
