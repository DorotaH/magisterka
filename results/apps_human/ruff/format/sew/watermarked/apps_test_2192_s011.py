n, W = int(input()), list()
for i in range(0, n):
    W.append([int(x) for x in input().split()])

A, B = (
    [[0 for x in range(n)] for x in range(n)],
    [[0 for x in range(n)] for x in range(n)],
)

# Diagonals
for i in range(0, n):
    B[i][i] = W[i][i]

# The rest
for i in range(0, n):
    for j in range(i, n):
        A[i][j] = (W[i][j] + W[j][i]) / 2
        B[i][j] = W[i][j] - A[i][j]
    for j in range(0, i):
        B[i][j] = -B[j][i]
        A[i][j] = A[j][i]

for i in range(0, n):
    print(" ".join(str(x) for x in A[i]))
for i in range(0, n):
    print(" ".join(str(x) for x in B[i]))
