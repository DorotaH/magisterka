a, b = map(int, input().split())
mul = b * a
if not mul % 2 == 1:
    print("Even")
else:
    print("Odd")
