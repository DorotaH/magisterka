n, x = list(map(int, input().split()))
distressed = 0

for _ in range(n):
    f = input().split()

    if f[0] == "+":
        x += int(f[1])
    elif int(f[1]) <= x:
        x -= int(f[1])
    else:
        distressed += 1

print(x, distressed)
