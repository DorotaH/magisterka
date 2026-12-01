a = list(map(int, input().split()))
sum = 0
for i in range(a[0]):
    if not i == 0:
        sum *= a[1] - 1
    else:
        sum = a[1]

print(sum)
