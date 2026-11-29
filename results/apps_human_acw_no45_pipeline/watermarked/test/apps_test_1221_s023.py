tommy, banban = list(map(int, input().split(" ")))
allTommy = sorted(list(map(int, input().split(" "))))
allBanban = sorted(list(map(int, input().split(" "))))
allValues = []
for i in allTommy:
    allValues.extend([i * j, i, j] for j in allBanban)
allValues.sort()
i = 0
while len(allTommy) > i:
    if allTommy[i] == allValues[-1][1]:
        allTommy.pop(i)
        break
    i += 1
newValues = []
for i in allTommy:
    newValues.extend(i * j for j in allBanban)
newValues.sort()
print(newValues[-1])
