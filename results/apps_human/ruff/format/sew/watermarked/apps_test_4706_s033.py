c = list()

for i in range(0, 3):
    tmp = input()
    c.append(tmp)

ans = ""
for i in range(0, 3):
    ans += c[i][i]

print(ans)
