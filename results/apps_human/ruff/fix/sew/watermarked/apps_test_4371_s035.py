import sys

s = str(input())
v = 753
dist = sys.maxsize

for i in range(0,len(s)-2,1):
    dist = min(dist, abs(int(s[i:3+i]) - v))
print(dist)