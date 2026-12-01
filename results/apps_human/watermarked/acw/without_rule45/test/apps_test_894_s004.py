x, y = map(int, input().split())



#y=-x+c
if ((0 < x and y > 0)):
    c = y + x
    print(str(c) + "0 ", end=" ")
    print(" 0" + str(c))
elif (0 > x and y < 0):
    c = y + x
    print(" 0" + str(c), end=" ")
    print(str(c) + "0 ")
    
elif (y > x):
    c = y - x
    print(str(c * -1) + " 0", end=" ")
    print(str(c) + "0 ")
else:
    c = y - x
    print(str(c) + "0 ", end=" ")
    print(str(c * -1) + " 0")
    
