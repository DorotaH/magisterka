lst = input().split()

A = int(lst[0])
B = int(lst[1])
C = int(lst[2])

L = [(i * A) % B for i in range(1, B + 1)]
if C in L:
    print("YES")
else:
    print("NO")
