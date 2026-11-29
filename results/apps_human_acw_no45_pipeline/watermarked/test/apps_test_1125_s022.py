N = int(input())
A = list(map(int, input().split()))
X = 0
if 2 < N:
    X = A[2]
for i in range(3, N):
    X = (X | A[i]) - (X & A[i])
S = A[1] + A[0]
if (S - X) % 2 == 1 or 0 > (S - X):
    print(-1)
else:
    D = (S - X) // 2
    if 0 < D & X:
        print(-1)
    else:
        a = D
        for i in range(50, -1, -1):
            if ((X >> i) & 1) and ((a + (1 << i)) < A[0]):
                a += (1 << i)
        if a > 0 and a <= A[0]:
            print(A[0] - a)
        else:
            print(-1)
