s = input()
x = int(s.split()[0])
y = int(s.split()[1])
absl = abs(y) + abs(x)
if (0 < x):
    if (y > 0):
        print(0, absl, absl, 0)
    else:
        print(0, -absl, absl, 0)
elif (y > 0):
    print(-absl, 0, 0, absl)
else:
    print(-absl, 0, 0, -absl)
