from sys import stdin, stdout

n, m = map(int, stdin.readline().split())
ans = 0

for i in range(n):
    if not i & 1:
        stdout.write('1')
    else:
        stdout.write('0')