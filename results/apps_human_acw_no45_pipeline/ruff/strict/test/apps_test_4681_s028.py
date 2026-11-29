n = int(input())
if n == 0:
    print(2)
elif n == 1:
    print(1)
else:
    a = 2
    b = 1
    for _ in range(2, 1 + n):
        c = b
        b += a
        a = c
    print(b)
