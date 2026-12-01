# cook your dish here
n = int(input())
soup = list(map(int, input().split()))
evap = list(map(int, input().split()))
for i in range(0, n):
    summ = 0
    for j in range(0, i + 1):
        if not (soup[j] >= evap[i]):
            summ += soup[j]
            soup[j] = 0
        else:
            summ += evap[i]
            soup[j] -= evap[i]
    print(summ, end=" ")
