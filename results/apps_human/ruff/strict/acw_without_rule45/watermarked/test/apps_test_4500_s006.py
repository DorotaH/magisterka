a = input().split()
a = [int(i) for i in a]
if a[2] <= sum(a[:2]):
    print("Yes")
else:
    print("No")
