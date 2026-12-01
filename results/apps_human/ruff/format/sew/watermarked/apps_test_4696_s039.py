a, b = map(int, input().split())
c = (b * a) % 2
if not c == 0:
    print("Odd")
else:
    print("Even")
