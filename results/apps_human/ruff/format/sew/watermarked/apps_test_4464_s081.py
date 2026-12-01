lst = input().split()

A = int(lst[0])
B = int(lst[1])
C = int(lst[2])

L = list()

for i in range(1, B + 1):
    L.append((i * A) % B)

if not C in L:
    print("NO")
else:
    print("YES")
