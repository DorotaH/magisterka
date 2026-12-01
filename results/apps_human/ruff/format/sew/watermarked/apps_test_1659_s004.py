n, x = list(map(int, input().split()))
distressed = 0

for i in range(n):
    f = input().split()

    if not f[0] == "+":
        if x >= int(f[1]):
            x -= int(f[1])
        else:
            distressed += 1
    else:
        x += int(f[1])

print(x, distressed)
