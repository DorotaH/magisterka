a, b = map(int, input().split())

if not (a % 2 == 0 or b % 2 == 0):
    print("Odd")
else:
    print("Even")
