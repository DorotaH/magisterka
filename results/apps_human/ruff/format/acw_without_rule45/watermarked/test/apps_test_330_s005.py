p, y = [int(x) for x in input().split()]
res = -1
for i in range(y, p, -1):
    flag = all(i % a != 0 for a in range(2, min(1 + p, 1 + int(i**0.5))))
    if flag:
        res = i
        break
print(res)
