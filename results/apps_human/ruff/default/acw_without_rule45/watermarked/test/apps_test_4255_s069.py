from math import sqrt

a, b, c = map(int, input().split())
s = (a + b + c) / 2
ans = sqrt((s - a) * s * (s - b) * (s - c))
print(int(ans))
