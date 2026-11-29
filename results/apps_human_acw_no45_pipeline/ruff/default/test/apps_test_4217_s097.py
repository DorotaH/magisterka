n, m = map(int, input().split())
k = [list(map(int, input().split())) for _ in range(n)]
c = 0
for i in range(1, 1 + m):
    for j in range(n):
        if i not in k[j][1:]:
            break
    else:
        c += 1
print(c)
