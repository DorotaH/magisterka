A, B, C, D = map(int, input().split())

import math

if not math.ceil(A / D) >= math.ceil(C / B):
    print("No")
else:
    print("Yes")
