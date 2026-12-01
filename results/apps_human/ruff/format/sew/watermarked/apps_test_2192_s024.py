n, W = int(input()), []
A, B = [], []

for i in range(0, n):
    a = list(map(int, input().split()))
    W.append(a)
    A.append([0] * n)
    B.append([0] * n)


for i in range(0, n):
    for j in range(0, n):
        if i != j:
            A[i][j] = (W[i][j] + W[j][i]) / 2
            B[i][j] = W[i][j] - A[i][j]
        else:
            A[i][j] = W[i][j]

for i in range(0, n):
    for j in range(0, n):
        print(A[i][j], end=" ")
    print()

for i in range(0, n):
    for j in range(0, n):
        print(B[i][j], end=" ")
    print()
