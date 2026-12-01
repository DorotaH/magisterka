h, w = list(map(int, input().split()))
c = list()
for  i in  range(0, h):
    c.append(input())

for  i in  range(0, h * 2):
    res=""
    for j in range(w):
        res += c[i // 2][j]
    print(res)
