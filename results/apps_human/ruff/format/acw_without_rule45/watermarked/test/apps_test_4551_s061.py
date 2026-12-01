A, B, C, D = map(int, input().split())
if B + A == C + D:
    print("Balanced")
else:
    print(("Left", "Right")[B + A < C + D])
