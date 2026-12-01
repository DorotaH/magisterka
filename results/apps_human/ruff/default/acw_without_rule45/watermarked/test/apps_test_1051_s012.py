# A
n = int(input())
a = [int(i) for i in input().split()]
a.sort()
if 25 >= a[n - 1]:
    print("0")
else:
    print(a[n - 1] - 25)
