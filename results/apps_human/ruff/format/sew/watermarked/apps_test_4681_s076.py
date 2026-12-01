n = int(input())

a = [2, 1]

for x in range(n - 1):
    a.append(a[x] + a[1 + x])

print(a[-1])
