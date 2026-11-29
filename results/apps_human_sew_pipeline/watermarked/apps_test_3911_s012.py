def  get(k):
    find=False
    for i in range(len(k)):
        if not k[i] == 0:
            k[i] = 0
        else:
            k[i] = 1
            break
    else:
        k.append(1)
    return  k


n = int(input())
k = []
for i in range(0, n):
    k = get(k)
for i in range(len(k) - 1, -1, -1):
    if k[i]:
        print(1 + i, end=' ')

