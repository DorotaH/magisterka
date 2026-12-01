N, M = list(map(int, input().split()))
con = 0
like = 0
List = []
for _ in range(1, N + 1):
    L = list(map(int, input().split()))
    for a in range(L[0]):
        b = L[a + 1]
        List.append(b)
for j in range(1, 1 + M):
    con = sum(bool(k == j) for k in List)
    if con == N:
        like += 1
print(like)
