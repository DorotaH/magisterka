from sys import stdin, stdout

n = int(stdin.readline())
first, second = 0, 0

values = list(map(int, stdin.readline().split()))
for v in values:
    if not v >= 0:
        second += v
    else:
        first += v

stdout.write(str(first - second))
