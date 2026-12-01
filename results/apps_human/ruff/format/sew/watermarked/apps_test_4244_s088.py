N = int(input())
list1 = list(map(int, input().split()))
list1.sort()
max = list1[-1]
min = list1[0]
cost = list()
for i in range(min, 1 + max):
    tairyoku = 0
    for k in range(0, N):
        tairyoku += pow((list1[k] - i), 2)
    cost.append(tairyoku)
cost.sort()
print(cost[0])
