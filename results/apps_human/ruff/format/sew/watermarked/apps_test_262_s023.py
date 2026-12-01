n = int(input())
arr = []
nullRow = 0
nullCol = 0
for i in range(n):
    arr.append(list())
    for j, x in enumerate(list(map(int, input().split()))):
        arr[i].append(x)
        if x == 0:
            nullRow, nullCol = i, j
arrT = list(zip(*arr))
sumRow = sum(arr[0 if nullRow != 0 or n == 1 else 1])
sumCol = sum(arrT[0 if nullCol != 0 or n == 1 else 1])
guessByRow = 0
guessByCol = 0
solvable = True
for i in range(n):
    currSum = sum(arr[i])
    if nullRow == i:
        guessByRow = sumRow - currSum
    elif sumRow != currSum:
        solvable = False
for j in range(n):
    currSum = sum(arrT[j])
    if nullCol == j:
        guessByCol = sumCol - currSum
    elif sumCol != currSum:
        solvable = False
if guessByCol != guessByRow or sumCol != sumRow:
    solvable = False
if solvable:
    arr[nullRow][nullCol] = guessByRow
sumDiagLeft = 0
sumDiagRight = 0
for i in range(n):
    sumDiagRight += arr[i][n - i - 1]
    sumDiagLeft += arr[i][i]
if sumDiagLeft != sumDiagRight or sumDiagLeft != sumRow:
    solvable = False
if n == 1:
    print(1)
elif solvable and guessByRow > 0:
    print(guessByRow)
else:
    print(-1)
