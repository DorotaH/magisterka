x, y = map(int, input().split())

seki = y * x

if seki % 2 == 0:
    print("Even")
else:
    print("Odd")
