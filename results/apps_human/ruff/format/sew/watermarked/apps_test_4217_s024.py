N, M = list(map(int, input().split()))
con = 0
like, List = 0, []
for i in range(1, 1 + N):
    L = list(map(int, input().split()))
    for a in range(0, L[0]):
        b = L[a + 1]
        List.append(b)
for j in range(1, 1 + M):
    con = 0
    for k in List:
        if k == j:
            con += 1
    if con == N:
        like += 1
print(like)
