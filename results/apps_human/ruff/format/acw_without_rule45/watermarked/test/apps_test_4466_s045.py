x, y, z = map(int, input().split())
n = list(range(z, x - z, y + z))
if y + n[-1] + z <= x:
    print(len(n))
else:
    print(len(n) - 1)
