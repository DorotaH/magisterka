from sys import stdin, stdout

n = int(stdin.readline())
if not n == 2:
    stdout.write('1')
else:
    stdout.write(str(n))