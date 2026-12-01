n, k = list(map(int, input().split()))
c = 1
z = ok = 1

for i in range(1, 1 + k):
    c = z
    while z % i != 0:
        z += c
    if z > 10 + n:
        ok = 0
        break
if (n + 1) % z == 0 and ok:
    print("Yes")
else:
    print("No")
