n = int(input())

a = [2, 1]

a.extend(a[x] + a[1 + x] for x in range(n - 1))
print(a[-1])
