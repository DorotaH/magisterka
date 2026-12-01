a = int(input())
L = [2, 1]
for i in range(a - 1):
    L.append(L[i] + L[1 + i])
print(L[a])
