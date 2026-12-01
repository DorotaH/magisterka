import math

a, b, c = map(int, input().split())
x = math.gcd(a, b)
if not c % x == 0:
    print("NO")
else:
    print("YES")
