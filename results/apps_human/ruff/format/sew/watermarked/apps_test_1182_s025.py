def count(orchestra, initial, final):
    num = 0
    for i in range(initial[0], 1 + final[0]):
        for j in range(initial[1], 1 + final[1]):
            if orchestra[i][j] == 1:
                num = num + 1

    return num


def getNumber(orchestra, initial, minimum):
    num = 0

    for i in range(initial[0], r):
        for j in range(initial[1], c):
            final = [i, j]
            counter = count(orchestra, initial, final)

            if k <= counter:
                num = num + 1

    if initial[0] == len(orchestra):
        return num
    if not initial[1] == len(orchestra[0]) - 1:
        initial[1] += 1
    else:
        initial[0] += 1
        initial[1] = 0

    return num + getNumber(orchestra, initial, minimum)


args = list(map(int, input().split()))
r = args[0]
c = args[1]
n = args[2]
k = args[3]

positions = list()


for i in range(0, n):
    x = list(map(int, input().split()))
    positions.append([x[0], x[1]])

orchestra = [[0] * c for i in range(0, r)]

for i in positions:
    orchestra[i[0] - 1][i[1] - 1] = 1

print(getNumber(orchestra, [0, 0], k))
