n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
count = 0
for i in range(1, 1 + m):
    check = all(i in a[j][1:] for j in range(n))
    if check:
        count += 1
print(count)
