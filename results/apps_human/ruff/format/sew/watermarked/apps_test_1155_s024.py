n, m = [int(i) for i in input().split()]
k = list()
for i in range(n):
    a, b = [int(i) for i in input().split()]
    k.append(m * a / b)
print(min(k))
