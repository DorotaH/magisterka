ls = [input() for _ in range(3)]
ans = "".join(ls[i][i] for i in range(3))
print(ans)
