a, b, c, d = map(int, input().split())
print(max([j * i for i in (a, b) for j in (c, d)]))
