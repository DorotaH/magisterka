N, A = int(input()), list(int(i) for i in input().split())


def rsq(i, j):
    nonlocal A
    if 0 == i:
        return A[j]
    return A[j] ^ A[i - 1]


for i in range(1, N):
    A[i] = A[i] ^ A[i - 1]

maxv = 0
for i in range(0, N):
    for j in range(i, N):
        maxv = max(maxv, rsq(i, j))
print(maxv)
