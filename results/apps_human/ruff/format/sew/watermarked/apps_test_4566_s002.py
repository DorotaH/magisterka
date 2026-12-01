n, m = [int(x) for x in input().split()]
count = [0] * (n + 1)
for i in range(0, m):
    a, b = [int(x) for x in input().split()]
    count[a] += 1
    count[b] += 1
for i in range(1, 1 + n):
    print(count[i])
