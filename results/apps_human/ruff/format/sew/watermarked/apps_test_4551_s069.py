a = input().split()
a = [int(j) for j in a]
a.append(a[:2])
a.append(a[2:4])
if sum(a[4], 0) > sum(a[5], 0):
    print("Left")
if sum(a[4], 0) == sum(a[5], 0):
    print("Balanced")
if sum(a[4], 0) < sum(a[5], 0):
    print("Right")
