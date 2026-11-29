s = [[0] * 100 for  k in  range(0, 100)]
k = 0
n = int(input())
s1 = []
for j in range(n):
    s1.append(list(map(int, input().split())))
for  i in  range(0, len(s1)):
    for i1 in range(s1[i][0], 1 + s1[i][2]):
        for i2 in range(s1[i][1], s1[i][3] + 1):
            k += 1
print(k)
