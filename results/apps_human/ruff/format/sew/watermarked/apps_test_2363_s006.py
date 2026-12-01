n = int(input())
for i in range(0, n):
    t = input()
    t = list(t.split())
    a, b = int(t[0]), int(t[1])
    if b < a:
        (a, b) = (b, a)
    count = 0
    while a != 0 and b != 0:
        count += b // a
        b %= a
        if b < a:
            (a, b) = (b, a)
    print(count)
