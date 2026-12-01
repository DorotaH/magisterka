n = int(input())

a = n % 1_000
if not a == 0:
    aa = 1000 - a
    print(aa)
else:
    print(a)
