n, list01 = int(input()), input().split()
list02 = sorted([int(s) for s in list01])
a = sum(list02, 0) - list02[-1]
if not list02[-1] < a:
    print("No")
else:
    print("Yes")
