n = int(input())

d = n // 10
a1, a2 = d * 10, (d + 1) * 10

if not (abs(a1 - n) > abs(a2 - n)):
    print(a1)
else:
    print(a2)
