x = list(map(int, input().split()))
a = 300
for i in range(len(x)):
    if 0 == x[i]:
        a = 1 + i
print(a)
