m, n = list(map(int, input().split()))

a = [0] * m

for i in range(m):
    k = list(map(int, input().split()))
    for j in range(0, k[0]):
        a[i] |= 1 << k[j + 1]

for i in range(m):
    for j in range(0, m):
        if 0 == a[i] & a[j]:
            print("impossible")
            quit()
print("possible")
