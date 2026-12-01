A = list(map(int, input().split()))
line = [[0, 1, 2], [0, 2, 1], [1, 0, 2], 
        [1, 2, 0], [2, 0, 1], [2, 1, 0]]
ans = sum(A)

for i in range(len(line)):
  tmp = sum(abs(A[line[i][j]] - A[line[i][j - 1]]) for j in range(1, 3))
  ans = min(ans, tmp)
print(ans)
