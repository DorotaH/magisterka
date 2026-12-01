A, B, C, D = map(int, input().split())
if not A + B == C + D:
    print(("Left", "Right")[A + B < C + D])
else:
    print("Balanced")
