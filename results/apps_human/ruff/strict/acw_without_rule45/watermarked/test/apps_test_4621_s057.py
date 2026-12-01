h, w = map(int, input().split())
data = [input() for _ in range(h)]
for i in range(2 * h):
    print(data[i // 2])
