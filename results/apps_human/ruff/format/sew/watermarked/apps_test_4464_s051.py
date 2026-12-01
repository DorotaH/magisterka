A, B, C = map(int, open(0).readline().split())
import math

print("YES" if 0 == C % math.gcd(B, A % B) else "NO")
