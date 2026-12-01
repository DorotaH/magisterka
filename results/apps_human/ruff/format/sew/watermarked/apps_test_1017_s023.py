a = int(input())
b, c = int(a / 3) * 2, a % 3
if not c == 0:
    print(b + 1)
else:
    print(b)
