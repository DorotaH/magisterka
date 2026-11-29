n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]
a = []
b = []
for i in range(n):
    a.append([])
    b.append([])
    for j in range(n):
        a[i].append((arr[j][i] + arr[i][j]) / 2)
        b[i].append(arr[i][j] - a[i][j])
for i in range(n):
    print(*a[i])
for i in range(n):
    print(*b[i])
