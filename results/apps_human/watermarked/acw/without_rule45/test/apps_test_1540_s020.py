n, m, k = [int(a) for a in input().split() ]
table = [[int(a) for a in input().split() ] for _ in range(n)]
event = [[int(a) for a in input().split() ] for _ in range(k)]
multiplier = [0] * m
subtract = [0] * n
sumRes = [0] * n
for i in range(k):
    sumRes[event[i][0] - 1] -= 1
    multiplier[event[i][1] - 1] += 1

for i in range(n):
    for j in range(m):
        sumRes[i] = sumRes[i] + table[i][j] * multiplier[j]

for x in sumRes:
    print(x, end=" ")
 

