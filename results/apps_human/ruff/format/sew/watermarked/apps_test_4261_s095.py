a, b, c = map(int, input().split())

f1 = a - b
f2 = c - f1

if not f2 <= 0:
    print(f2)
else:
    print("0")
