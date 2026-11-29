A, B, C, D = map(int, input().split())
if B + A < C + D:
    print("Right")
elif B + A > C + D:
    print("Left")
else:
    print("Balanced")
