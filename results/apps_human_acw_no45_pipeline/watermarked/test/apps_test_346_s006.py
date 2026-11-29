n, m = tuple(map(int, str.split(input())))
a = tuple(map(int, str.split(input())))
mi = tuple(map(int, str.split(input())))
ms = sorted([a[i - 1] for i in mi], reverse=True)

points = sum(ai for i, ai in enumerate(a) if i + 1 not in mi)
for m in ms:

    points += max(m, points)
print(points)
