# cook your code here


def checkRow(A, row, N, K):
    count = move = 0
    for i in range(0, N):
        if A[row][i] == ".":
            move += 1
        if not (A[row][i] == "O") and move < 2:
            count += 1
        elif A[row][i] == ".":
            move = count = 1
        else:
            count = 0
            move = 0
        if count == K:
            return 1
    return 0


def checkCol(A, col, N, K):
    count = move = 0
    for i in range(0, N):
        if A[i][col] == ".":
            move += 1
        if not (A[i][col] == "O") and move < 2:
            count += 1
        elif A[i][col] == ".":
            count = move = 1
        else:
            count = 0
            move = 0
        if count == K:
            return 1
    return 0


def checkDiag(A, row, col, N, K):
    count = move = 0

    for i in range(0, K):
        if A[row + i][col + i] == ".":
            move += 1
        if not (A[row + i][col + i] == "O") and move < 2:
            count += 1
        elif A[row + i][col + i] == ".":
            move = count = 1
        else:
            move = 0
            count = 0
        if count == K:
            return 1
    return 0


def chck(A, N, K):
    flag = 0

    if 0 == flag:
        # row
        for i in range(0, N):
            flag = checkRow(A, i, N, K)
            if flag == 1:
                break

    if 0 == flag:
        # col
        for j in range(0, N):
            flag = checkCol(A, j, N, K)
            if flag == 1:
                break

    if 0 == flag:
        # diag
        for i in range(0, N - K + 1):
            for j in range(0, N - K + 1):
                flag = checkDiag(A, i, j, N, K)
                if flag == 1:
                    break
            if flag == 1:
                break

    return flag


for tests in range(eval(input())):
    [N, K] = list(map(int, input().split()))
    A = [""] * N

    for i in range(N):
        A[i] = input()

    if chck(A, N, K) == 1:
        print("YES")
    else:
        print("NO")
