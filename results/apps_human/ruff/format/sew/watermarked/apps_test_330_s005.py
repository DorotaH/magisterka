p, y = [int(x) for x in input().split()]
res = -1
for i in range(y, p, -1):
    flag = True
    for a in range(2, min(1 + p, 1 + int(i**0.5))):
        if 0 == i % a:
            flag = False
            break
    if flag:
        res = i
        break
print(res)
