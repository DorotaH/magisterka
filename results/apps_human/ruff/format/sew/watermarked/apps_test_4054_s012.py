a = input().split()
ing, b = [1, 1, 2, 7, 4], [int(i) for i in a]
c = [int(b[i] / ing[i]) for i in range(0, len(a))]
print(min(c))
