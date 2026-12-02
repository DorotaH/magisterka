n = int(input())

x, y = map(int, input().split())

directions = [None for x in range(8)]
# u, ur, r, rd, d, dl, l, lu

for i in range(n):
    line = input().split()
    xi = int(line[1])
    yi = int(line[2])

    if yi == y:
        if x > xi:
            #left
            if directions[6] == None or xi > directions[6][0]:
                directions[6] = (xi, yi, line[0])
        #right
        elif directions[2] == None or directions[2][0] > xi:
            directions[2] = (xi, yi, line[0])
    elif xi == x:
        if yi < y:
            #down
            if (
                directions[4] == None
                or (directions[4] != None
                and yi > directions[4][1])
            ):
                directions[4] = (xi, yi, line[0])
        #up
        elif directions[0] == None or yi < directions[0][1]:
            directions[0] = (xi, yi, line[0])
    elif xi - x == yi - y:
        if x < xi:
            #upright
            if directions[1] == None or directions[1][0] > xi:
                directions[1] = (xi, yi, line[0])
        #downleft
        elif directions[5] == None or yi > directions[5][1]:
            directions[5] = (xi, yi, line[0])
    elif xi - x == y - yi:
        if x < xi:
            #rightdown
            if directions[3] == None or directions[3][0] > xi:
                directions[3] = (xi, yi, line[0])
        #leftup
        elif directions[7] == None or yi < directions[7][1]:
            directions[7] = (xi, yi, line[0])

for i in range(8):
    if directions[i] != None:
        if i % 2 == 0:
            if directions[i][2] == "R" or directions[i][2] == "Q":
                print("YES")
                return
        elif directions[i][2] == "B" or directions[i][2] == "Q":
            print("YES") 
            return

print("NO")
