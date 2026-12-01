a, b, c, d = map(int, input().split())

L = a + b
R = c + d

if R < L:
    print("Left")
elif R > L:
    print("Right")
else:
    print("Balanced")
