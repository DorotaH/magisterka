n = int(input())

L = []
for _ in range(n):
    L.append(1)
    while 2 <= len(L) and L[-1] == L[-2]:
        L.pop()
        L[-1] += 1
print(' '.join(str(i) for i in L))
