s = input()
x, y = int(s.split()[0]), int(s.split()[1])
absl = abs(x) + abs(y)
if not (x > 0):
    if (y > 0):
        print(-absl, 0, 0, absl)
    else:
        print(-absl, 0, 0, -absl)
else:
    if (y > 0):
        print(0, absl, absl, 0)
    else:
        print(0, -absl, absl, 0)