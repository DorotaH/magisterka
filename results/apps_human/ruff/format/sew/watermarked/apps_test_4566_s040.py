n, m = map(int, input().split())
count = [0] * n
for i in range(0, m):
    a, b = map(int, input().split())
    count[a - 1] += 1
    count[b - 1] += 1
for i in range(0, n):
    print(count[i])
