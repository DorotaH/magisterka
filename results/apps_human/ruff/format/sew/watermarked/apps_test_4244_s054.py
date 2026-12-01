n = int(input())
x = [int(s) for s in input().split()]
hp = list()
for i in range(min(x), 1 + max(x)):
    sum_ = 0
    for j in x:
        sum_ = sum_ + pow((j - i), 2)
    hp.append(sum_)
print(min(hp))
