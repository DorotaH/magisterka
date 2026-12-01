N = int(input())
A = list(map(int, input().split()))
A = [A[i] - (i + 1) for i in range(N)]
A = sorted(A)
A.insert(0, 0)
if N % 2 == 1:
    b = A[(N + 1) // 2]
    ans = sum(abs(A[i] - b) for i in range(1, N + 1))
else:
    b1 = A[N // 2]
    b2 = A[1 + N // 2]
    bmax = max(b1, b2)
    bmin = min(b1, b2)
    if (bmax - bmin) % 2 == 0:
        b = (bmax + bmin) // 2
        ans = sum(abs(A[i] - b) for i in range(1, N + 1))
    else:
        b1 = (bmax + bmin) // 2
        a1 = sum(abs(A[i] - b1) for i in range(1, N + 1))
        b2 = (bmax + bmin) // 2 + 1
        a2 = sum(abs(A[i] - b2) for i in range(1, N + 1))
        ans = min(a1, a2)
print(ans)
