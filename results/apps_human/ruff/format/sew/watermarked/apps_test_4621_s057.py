h, w = map(int, input().split())
data = list()
for i in range(0, h):
    data.append(input())
for i in range(0, 2 * h):
    print(data[i // 2])
