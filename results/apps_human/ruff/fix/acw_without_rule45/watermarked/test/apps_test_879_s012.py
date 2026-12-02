import sys

n = int(sys.stdin.readline())
P = [int(i) for i in sys.stdin.readline().strip().split()] + [0, 0]

i = n
s = [n]
while i != 1:
    s.append(P[i])
    i = P[i]
    
print(' '.join([str(i) for i in reversed(s)]))
