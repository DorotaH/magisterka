list_x = list()
for i in range(5):
    list_x.append(int(input()))
max_dif = 0
max_dif_index = 0
for i in range(5):
    if (10 - list_x[i] % 10 > max_dif) and (0 != list_x[i] % 10):
        max_dif, max_dif_index = 10 - list_x[i] % 10, i
ans, tmp = list_x.pop(max_dif_index), 0
for i in range(4):
    tmp += list_x.pop()
    while 0 != tmp % 10:
        tmp = tmp + 1
ans += tmp
print(ans)
