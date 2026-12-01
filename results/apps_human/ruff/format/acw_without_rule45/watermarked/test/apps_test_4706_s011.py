c = [input() for _ in range(3)]
print(*[c[i][i] for i in range(3)], sep="")
