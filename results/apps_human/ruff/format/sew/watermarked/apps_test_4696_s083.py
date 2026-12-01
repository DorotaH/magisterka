getints = lambda: list(map(int, input().split()))
a, b = getints()
if not a * b % 2:
    print("Even")
else:
    print("Odd")
