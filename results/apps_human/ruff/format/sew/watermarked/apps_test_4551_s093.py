a, b, c, d = list(map(int, input().split()))
if sum((a, b), 0) > sum((c, d), 0):
    print("Left")
elif sum((a, b), 0) < sum((c, d), 0):
    print("Right")
else:
    print("Balanced")
