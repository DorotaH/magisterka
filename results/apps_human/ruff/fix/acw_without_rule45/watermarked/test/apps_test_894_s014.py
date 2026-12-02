[x, y] = [int(i) for i in input().split()]

if x >= 0:
    if y >= 0:
    	print(0, ' ', y + x, ' ', y + x, ' ', 0)
    else:
        print(0, ' ', y - x, ' ', x - y, ' ', 0)
elif y >= 0:
    print(x - y, ' ', 0, ' ', 0, ' ', y - x)
else:
    print(y + x, ' ', 0, ' ', 0, ' ', y + x)
