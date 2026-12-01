import math

A, B, C = list(map(int, input().split()))
x = math.gcd(A, B)

if not C % x == 0:
    print("NO")
else:
    print("YES")
