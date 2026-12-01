import sys

f = sys.stdin
# f = open("input.txt", "r")
line = [int(i) for i in f.read().strip().split()]
x, y = line[0], line[1]
x1, x2 = 0, abs(y) + abs(x)
y1, y2 = abs(y) + abs(x), 0
if 0 > x and y > 0:
    x1, y1 = -1 * y1, x1
    x2, y2 = y2 * -1, x2
elif 0 < x and y < 0:
    y1 *= -1
elif 0 > x and y < 0:
    x1, x2 = x2 * -1, x1
    y1, y2 = y2, -1 * y1
print(x1, y1, x2, y2)
