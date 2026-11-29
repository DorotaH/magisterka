a, b, c, d = map(int, input().split())

left, right = a + b, c + d

if  right < left:
    print("Left")
elif  right == left:
    print("Balanced")
else:
    print("Right")