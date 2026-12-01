a = input().split()
a = [int(i) for i in a]

if not a[0] <= a[1]:
    print("safe")
else:
    print("unsafe")
