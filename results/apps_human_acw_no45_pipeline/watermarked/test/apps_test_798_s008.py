a, b, c = list(map(int, input().split()))


x = a
y = 0
done = False
while (0 <= x):
    if ((b - y) == (c - x) and 0 <= c - x):
        print(y, b - y, x)
        done = True
        break
    x -= 1
    y += 1
if (not done):
    print("Impossible")
