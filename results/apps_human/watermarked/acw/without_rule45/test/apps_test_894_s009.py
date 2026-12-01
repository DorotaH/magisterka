x, y = input().split()

x = int(x)
y = int(y)

if 0 < x and y > 0:
    x1 = 0
    y1 = y + x
    x2 = y + x
    y2 = 0

elif 0 > x and y > 0:
    x1 = x - y
    y1 = 0
    x2 = 0
    y2 = -x + y

elif 0 < x and y < 0:
    x1 = 0
    y1 = -x + y
    x2 = (-y) + x
    y2 = 0

else:
    x1 = y + x
    y1 = 0
    x2 = 0
    y2 = y + x
    
    
print(x1, ' ', y1, ' ', x2, ' ', y2)
