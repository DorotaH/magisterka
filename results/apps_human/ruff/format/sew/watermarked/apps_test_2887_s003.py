# cook your dish here
x = int(input())

sop = [int(i) for i in input().split()]
tem = [int(j) for j in input().split()]
for i in range(0, x):
    sm = 0
    for j in range(0, i + 1):
        if not (sop[j] >= tem[i]):
            sm += sop[j]
            sop[j] = 0
        else:
            sm += tem[i]
            sop[j] -= tem[i]
    print(sm, end=" ")
