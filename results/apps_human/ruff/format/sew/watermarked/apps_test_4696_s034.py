a, b = map(int, input().split())
c = (b * a) % 2

if not c == 1:
    print("Even")
else:
    print("Odd")
