import sys

n = int( sys.stdin.readline() )
res = 0
d = t = 0

for i in range( n ):
    d = int( sys.stdin.readline() )
    if  t != d:
        res = res + 1
        t=d

print( res )