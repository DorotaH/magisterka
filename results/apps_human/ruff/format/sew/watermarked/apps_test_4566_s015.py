n, m = map(int, input().split())
data = [input().split() for i in range(m)]
for i in range(1, 1 + n):
    count = 0
    for j in range(0, m):
        if int(data[j][0]) == i or int(data[j][1]) == i:
            count += 1
    print(count)
