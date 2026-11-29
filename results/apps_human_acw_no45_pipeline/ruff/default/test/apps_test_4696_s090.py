x, y = map(int, input().split())

l = (y * x) % 2
if l == 0:
    print("Even")
else:
    print("Odd")
