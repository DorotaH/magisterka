a = int(input())
L = [2, 1]
L.extend(L[i] + L[i + 1] for i in range(a - 1))
print(L[a])
