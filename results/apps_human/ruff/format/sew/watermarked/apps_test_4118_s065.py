a, b = input().split()

a1, b1 = len(a), len(b)

if not (a1 > 1 or b1 > 1):
    print(int(a) * int(b))
else:
    print(-1)
