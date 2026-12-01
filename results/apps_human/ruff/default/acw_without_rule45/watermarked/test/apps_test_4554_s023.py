lst = input().split()

W = int(lst[0])
a = int(lst[1])
b = int(lst[2])

if b - W <= a <= W + b:
    print(0)
else:
    print(max([b - (W + a), a - (W + b)]))
