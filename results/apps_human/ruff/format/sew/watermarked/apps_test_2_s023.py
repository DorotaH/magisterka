n = input()
y = int(n)

if not y < 10:
    l = len(n)
    f = int(n[0]) + 1
    f *= 10 ** (l - 1)
    print(f - y)
else:
    print(1)
