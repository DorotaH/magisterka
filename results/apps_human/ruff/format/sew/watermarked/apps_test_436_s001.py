n = int(input())
a = list(map(int, input().split()))
b = [0]
for i in range(1, n):
    if 2 * a[i] <= a[0]:
        b += [i]
u = v = 0
for i in range(0, n):
    if i in b:
        u += a[i]
    else:
        v += a[i]
if not u > v:
    print("0")
else:
    print(len(b))
    for x in b:
        print(x + 1, end=" ")
