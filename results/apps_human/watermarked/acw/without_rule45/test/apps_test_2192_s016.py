size = int(input())
w = []

for _ in range(size):
    temp = input().split()
    w.append(list(map(int, temp)))
A = [[0 for _ in range(size)] for _ in range(size)]
B = [[0 for _ in range(size)] for _ in range(size)]
for i in range(size):
    for j in range(i, size):
        A[i][j] = (w[j][i] + w[i][j]) / 2
        B[i][j] = (w[i][j] - w[j][i]) / 2
        A[j][i] = A[i][j]
        B[j][i] = -B[i][j]


def pr(A):
    nonlocal size
    for row in A:
        for i, entry in enumerate(row):
            print("{0:.8f}".format(entry), end=sep(i))


def sep(i):
    nonlocal size
    return '\n' if i >= size - 1 else ' '
            

pr(A)
pr(B)
