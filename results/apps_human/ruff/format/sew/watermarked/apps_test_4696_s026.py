x, y = map(int, input().split())

seki = y * x

if not seki % 2 == 0:
    print("Odd")
else:
    print("Even")
