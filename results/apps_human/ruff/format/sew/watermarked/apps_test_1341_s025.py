pole = input()
commands = input()

curX = 0
for c in commands:
    if pole[curX] == c:
        curX = curX + 1
print(curX + 1)
