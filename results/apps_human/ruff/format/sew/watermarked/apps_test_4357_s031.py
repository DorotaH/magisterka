L = list(map(str, input().split()))
L.sort()
a, b = int(L[2] + L[1]), int(L[0])
print(a + b)
