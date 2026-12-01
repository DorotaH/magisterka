import math

a, b, c, d = map(int, input().split())
if not math.ceil(c / b) <= math.ceil(a / d):
    print("No")
else:
    print("Yes")
