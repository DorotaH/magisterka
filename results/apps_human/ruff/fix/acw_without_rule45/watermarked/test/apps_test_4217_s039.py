n, m = map(int, input().split())
k = [list(map(int, input().split())) for _ in range(n)]
l = [0 for _ in range(m)]
for i in k:
    for j in i[1:]:
        l[j - 1] += 1
count = sum(bool(i == n)
        for i in l)
print(count)
