lst1 = input().split()

N = int(lst1[0])
M = int(lst1[1])

lst2 = [input().split() for _ in range(M)]
lst3 = [0 for _ in range(N)]
for i in range(M):
    for j in range(2):
        lst3[int(lst2[i][j]) - 1] += 1

for i in range(N):
    print(lst3[i])
