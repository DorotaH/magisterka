from sys import stdin, stdout
n, t = map(int, input().split())
time = 1000000
busroute = 0
import math
for i in range(n):
         x, y = map(int, input().split())
         curr = x if (t <= x) else y * math.ceil((t - x) / y) + x
         if (curr < time):
                  time = curr
                  busroute = i + 1
print(busroute)
