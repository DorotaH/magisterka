x = int(input())
j = sorted([int(i) for i in list(input().split())])
javab = sum(abs(i + 1 - j[i]) for i in range(x))
print(javab)
