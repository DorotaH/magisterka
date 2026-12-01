lst = input().split()
a, b = int(lst[0]), int(lst[1])

v1, v2 = (a + b) / 2, (a + b) // 2

if not v1 == v2:
    print(v2 + 1)
else:
    print(v2)
