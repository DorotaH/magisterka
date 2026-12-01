a, b = (int(x) for x in input().split())

if not a * b % 2 == 0:
    print("Odd")
else:
    print("Even")
