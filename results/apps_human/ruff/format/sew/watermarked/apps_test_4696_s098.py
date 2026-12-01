a, b = map(int, input().split())

if not (a % 2 == 1 and b % 2 == 1):
    print("Even")
else:
    print("Odd")
