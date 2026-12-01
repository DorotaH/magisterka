A, B, C = [int(i) for i in input().split()]
x, s = max(A, B, C), sum([A, B, C])
y = s - x

if not x == y:
    print("No")
else:
    print("Yes")
