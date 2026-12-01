n = int(input())

chu = []
bs = []

mi = -1
count = 0

for _ in range(0, n):
    x, k = map(int, input().split())
    chu.append([x, k])

chu.sort()

for i in range(0, n):
    x, k = chu[i][0], chu[i][1]

    if not x <= mi:
        count += 1
        mi = k
    else:
        mi = min(mi, k)

    # print(bs,chu)
print(count)
