n, m = tuple(map(int, str.split(input())))
a = tuple(map(int, str.split(input())))
mi = tuple(map(int, str.split(input())))
ms = sorted([a[i - 1] for i in mi], reverse=True)

points = 0
for i, ai in enumerate(a, 0):

    if  1 + i not  in mi:

        points+=ai

for m in ms:

    if not m > points:

        points += points

    else:

        points += m

print(points)