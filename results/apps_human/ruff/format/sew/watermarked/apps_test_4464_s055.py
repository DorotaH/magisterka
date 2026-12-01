from fractions import gcd

A, B, C = map(int, input().split())
if not C % gcd(A, B) == 0:
    print("NO")
else:
    print("YES")
