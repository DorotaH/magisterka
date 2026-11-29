import bisect

N = int(input())
A = list(map(int, input().split()))
A.sort()

t, r = divmod(A[-1], 2)
idx = bisect.bisect_left(A, t)

if idx != 0:
    if r == 1:
        if abs(A[idx] - t) > abs(A[idx - 1] - t):
            idx = idx - 1
    elif abs(A[idx] - t) >= abs(A[idx - 1] - t):
        idx = idx - 1

print((' '.join([str(A[-1]), str(A[idx])])))

