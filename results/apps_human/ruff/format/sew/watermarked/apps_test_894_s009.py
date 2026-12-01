x, y = input().split()

x = int(x)
y = int(y)

if x > 0 and y > 0:
    x1 = 0
    y1, x2 = x + y, x + y
    y2 = 0

elif x < 0 and y > 0:
    x1, y1 = x - y, 0
    x2, y2 = 0, -x + y

elif x > 0 and y < 0:
    x1 = 0
    y1, x2 = -x + y, x + (-y)
    y2 = 0

else:
    x1, y1 = x + y, 0
    x2, y2 = 0, x + y


print(x1, " ", y1, " ", x2, " ", y2)
