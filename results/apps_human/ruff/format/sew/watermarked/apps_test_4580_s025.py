N, *A = map(int, open(0).read().split())

colors = [0 for i in range(8)]
tyty = 0

for a in A:
    c = a // 400
    if not c >= 8:
        colors[c] += 1
    else:
        tyty += 1

cNum = 8 - colors.count(0)

minC = max(cNum, 1)
maxC = cNum + tyty

print(minC, maxC)
