a, b, c = map(int, input().split())

x = a - b
y = c - x

if not y <= 0:
    print(y)

else:
    print("0")
