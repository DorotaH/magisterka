ls = list()
for i in range(0, 3):
    ls.append(input())
ans = ""
for i in range(0, 3):
    ans += ls[i][i]
print(ans)
