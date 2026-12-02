n = int(input())
data = [6 * [0] for _ in range(n)]
for i in range(n):
    data[i] = list(map(int, input().split()))
mb = set()
for i in range(n):
    for j in range(6):
        mb.add(data[i][j])
for i in range(n):
    for j in range(n):
        for k in range(6):
            for k2 in range(6):
                if (i != j):
                    mb.add(data[i][k] * 10 + data[j][k2])
                    mb.add(data[i][k] + data[j][k2] * 10)
if (n == 3):
    for _ in range(6):
        for k2 in range(6):
            for k3 in range(6):
                mb.add(100 * data[0][k] + data[1][k2] * 10 + data[2][k3])
                mb.add(100 * data[0][k] + data[1][k2] + 10 * data[2][k3])
                mb.add(10 * data[0][k] + data[1][k2] * 100 + data[2][k3])
                mb.add(data[0][k] + data[1][k2] * 100 + 10 * data[2][k3])
                mb.add(10 * data[0][k] + data[1][k2] + 100 * data[2][k3])
                mb.add(data[0][k] + data[1][k2] * 10 + 100 * data[2][k3])
i = 1
while i in mb:
    i += 1
print(i - 1)
