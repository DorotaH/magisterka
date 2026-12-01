n = int(input())
a = input()
d = list()
for i in range(2, 1 + n):
    if 0 == n % i:
        d.append(i)
for i in d:
    j = a[:i]
    j = j[::-1]
    #  print(j)
    a = j + a[i:]
print(a)
