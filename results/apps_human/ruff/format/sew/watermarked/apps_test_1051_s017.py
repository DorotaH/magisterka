from sys import stdin, stdout

n, values = int(stdin.readline()), list(map(int, stdin.readline().split()))
v, sze = max(values), 25

stdout.write(str(max(0, v - sze)))
