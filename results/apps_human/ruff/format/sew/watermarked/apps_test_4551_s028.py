# A - Libra
# https://atcoder.jp/contests/abc083/tasks/abc083_a

A, B, C, D = list(map(int, input().split()))

ab = A + B
cd, result = C + D, "Balanced"

if cd < ab:
    result = "Left"
elif cd > ab:
    result = "Right"

print(result)
