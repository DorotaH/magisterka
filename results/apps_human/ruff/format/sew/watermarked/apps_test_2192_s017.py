n, inData = int(input()), []
for i in range(0, n):
    x = list(map(int, input().split(" ")))
    inData.append(x)
A, B = [list(range(n)) for i in range(n)], [list(range(n)) for i in range(n)]

for i in range(1, 1 + n):
    for j in range(1, 1 + n):
        if i == j:
            A[i - 1][j - 1] = inData[i - 1][j - 1]
            B[i - 1][j - 1] = 0
        else:
            A[i - 1][j - 1] = (inData[i - 1][j - 1] + inData[j - 1][i - 1]) / 2
            B[i - 1][j - 1] = (inData[i - 1][j - 1] - inData[j - 1][i - 1]) / 2

for i in range(0, n):
    for j in range(0, n):
        print(str(A[i][j]) + " ", end="")
    print()

for i in range(0, n):
    for j in range(0, n):
        print(str(B[i][j]) + " ", end="")
    print()
