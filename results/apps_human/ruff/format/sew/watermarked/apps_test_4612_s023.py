a, b = input().split()
a = int(a)
b = int(b)
if not (a + b) % 2 == 0:
    print(int((a + b) / 2) + 1)
else:
    print(int((a + b) / 2))
