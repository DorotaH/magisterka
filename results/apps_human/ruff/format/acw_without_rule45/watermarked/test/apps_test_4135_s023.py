n = int(input())
a = input()
d = [i for i in range(2, 1 + n) if n % i == 0]
for i in d:
    j = a[:i]
    j = j[::-1]
    #  print(j)
    a = a[i:] + j
print(a)
