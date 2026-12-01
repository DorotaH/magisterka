n, l = int(input()), list(map(int, input().split()))
d = dict()
for i in l:
    b = bin(i)[:1:-1]
    for j in range(0, len(b)):
        if int(b[j]):
            d[j] = d.get(j, list())
            d[j].append(i)
for i in range(31, -1, -1):
    if 1 == len(d.get(i, [])):
        v = d[i].pop()
        print(v, end=" ")
        k = 0
        for j in l:
            if j == v and k < 1:
                k = k + 1
            else:
                print(j, end=" ")
        quit()
print(" ".join(map(str, l)))
