
r = 0

for _ in range(int(input())):

    k, a = [int(x) for x in input().split()]

    e = 0; v = 1

    while a > v: v *= 4; e += 1

    r = max(r, k + e)

    r = max(r, k + 1)

print(r)
