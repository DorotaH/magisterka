n = int(input())

d = n // 10
a1 = 10 * d
a2 = (1 + d) * 10

if abs(a2 - n) < abs(a1 - n):
    print(a2)
else:
    print(a1)
