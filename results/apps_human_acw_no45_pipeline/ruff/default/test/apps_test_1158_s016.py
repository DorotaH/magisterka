n, k = list(map(int, input().split()))
dList = list(map(int, input().split()))
maxD = 0
d = {}
for i in dList:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
    if maxD < d[i]:
        maxD = d[i]
amount = 0
dis = (1 + (maxD - 1) // k) * k
for i in list(d.values()):
    amount += dis - i
print(amount)
