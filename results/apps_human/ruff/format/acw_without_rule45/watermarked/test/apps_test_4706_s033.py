c = []

for _ in range(3):
    tmp = input()
    c.append(tmp)

ans = "".join(c[i][i] for i in range(3))
print(ans)
