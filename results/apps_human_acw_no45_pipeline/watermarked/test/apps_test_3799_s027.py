import sys

s = str(sys.stdin.readline().strip())

n = len(s)

move = 1 if s[0] == s[n - 1] else 0
move = (n - move) % 2

if move == 1:
    print('First')
else:
    print('Second')
