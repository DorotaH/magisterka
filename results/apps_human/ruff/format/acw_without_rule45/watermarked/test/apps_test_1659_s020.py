import sys

n, x = [int(x) for x in sys.stdin.readline().split()]
bad = 0
for _ in range(n):
    sym, num = sys.stdin.readline().split()
    if sym == "+":
        x += int(num)
    elif int(num) > x:
        bad += 1
    else:
        x -= int(num)
print(x, bad)
