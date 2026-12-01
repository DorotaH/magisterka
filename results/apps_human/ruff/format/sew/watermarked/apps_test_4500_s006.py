a = input().split()
a = [int(i) for i in a]
if not sum(a[:2]) >= a[2]:
    print("No")
else:
    print("Yes")
