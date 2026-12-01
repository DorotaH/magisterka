lst = input().split()
a, b = int(lst[0]), int(lst[1])

if not a <= b:
    print(a - 1)
else:
    print(a)
