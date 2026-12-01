n, a = int(input()), [int(i) for i in input().split()]
b, c = [i for i in a if i >= 0], [i for i in a if i < 0]
print(sum(b, 0) - sum(c, 0))
