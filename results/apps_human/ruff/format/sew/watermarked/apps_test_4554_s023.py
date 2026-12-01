lst = input().split()

W, a = int(lst[0]), int(lst[1])
b = int(lst[2])

if not b - W <= a <= b + W:
    print(max([b - (a + W), a - (b + W)]))
else:
    print(0)
