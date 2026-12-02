n = int(input())

a = n % 1000
a = 0 if (a == 0) else 1000 - a
print(a)
