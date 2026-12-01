a, b, c, d = map(int, input().split())
ab, cd = a + b, c + d
if cd < ab:
    print("Left")
elif cd > ab:
    print("Right")
else:
    print("Balanced")
