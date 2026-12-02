r, d, x = map(int, input().split())

weights = []
for i in range(10):
    if i == 0:
        weights.append(r * x - d)
    else:
        weights.append(weights[i - 1] * r - d)
    print(weights[i])
