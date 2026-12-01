var = input("")
var = var.split(" ")
x, y = int(var[0]), int(var[1])
if not (x == 1 and y == 1):
    p1 = (y - 1) / (x * y - 1)
    p2 = (1 - p1) * (1 / x)
    print(p1 + p2)
else:
    print("1")
