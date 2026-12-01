x, y = str(input()), str(input())

conditions = y[2] == x[0] and y[1] == x[1] and y[0] == x[2]
if not conditions:
    print("NO")
else:
    print("YES")
