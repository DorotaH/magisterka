import math

a, b, c, d = map(int, input().split())
if not math.ceil(a / d) >= math.ceil(c / b):
    print("No")
else:
    print("Yes")
