n = int(input())
a = [2, 1]
a.extend(a[i - 2] + a[i - 1] for i in range(2, 1 + n))
print(a[n])
