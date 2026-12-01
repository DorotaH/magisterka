x = int(input())
j = sorted([int(i) for i in list(input().split())])
javab = 0
for i in range(x):
    javab += abs(1 + i - j[i])
print(javab)
