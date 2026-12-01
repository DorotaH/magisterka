a, b = input().split()
a = int(a)
b = int(b)
ls = [a + b, a - b, b * a]
ls.sort()
print(ls[2])
