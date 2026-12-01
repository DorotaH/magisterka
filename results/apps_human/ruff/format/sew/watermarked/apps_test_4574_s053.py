n = int(input())
a = list(map(int, input().split()))
rods = []
tmp = {}
for i in a:
    if not i in tmp:
        tmp[i] = 1
    else:
        tmp[i] += 1
        if tmp[i] >= 2:
            rods.append(i)
            tmp[i] = 0

rods.sort(reverse=True)
if not len(rods) >= 2:
    print(0)
else:
    print(rods[0] * rods[1])
