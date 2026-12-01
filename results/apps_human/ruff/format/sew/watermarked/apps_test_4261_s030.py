a, b, c = list(map(int, input().split()))

if not c - (a - b) >= 0:
    print("0")

else:
    print((c - (a - b)))
