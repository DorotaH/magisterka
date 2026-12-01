x, y, z = map(int, input().split())
n = [i for i in range(z, x - z, y + z)]
if not n[-1] + y + z <= x:
    print(len(n) - 1)
else:
    print(len(n))
