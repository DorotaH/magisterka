n, m = map(int, input().split())
data = [input().split() for _ in range(m)]
for i in range(1, 1 + n):
    count = sum(bool(int(data[j][0]) == i or int(data[j][1]) == i)
            for j in range(m))
    print(count)
