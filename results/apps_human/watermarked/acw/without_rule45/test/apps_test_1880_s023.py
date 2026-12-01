import sys

n = sys.stdin.readline()
m = n[0] + n[2] + n[4] + n[3] + n[1]
m = int(m)
m = m ** 5
m = str(m % 100000)

while 5 > len(m):
    m = m + '0'

print(m)
