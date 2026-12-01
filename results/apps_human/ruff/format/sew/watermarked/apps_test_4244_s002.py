n = int(input())
x = [int(i) for i in input().split()]
hp = list()

for p in range(min(x), 1 + max(x)):
    sum = 0
    for i in x:
        sum = sum + pow((i - p), 2)
    hp.append(sum)

print(min(hp))
