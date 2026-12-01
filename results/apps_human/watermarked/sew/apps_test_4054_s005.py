
a, b = list(map(int, input().split())), [ 1, 1, 2, 7, 4 ]

print(min([ x // y for x, y in zip(a,b) ]))


