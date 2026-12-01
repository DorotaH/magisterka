# A
n, a = int(input()), [int(i) for i in input().split()]
a.sort()
if not a[n - 1] <= 25:
    print(a[n - 1] - 25)
else:
    print("0")
