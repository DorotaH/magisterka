list_x = [int(input()) for _ in range(5)]
max_dif = 0
max_dif_index = 0
for i in range(5):
    if (max_dif < 10 - list_x[i] % 10) and (list_x[i] % 10 != 0):
        max_dif = 10 - list_x[i] % 10
        max_dif_index = i
ans = list_x.pop(max_dif_index)
tmp = 0
for _ in range(4):
    tmp += list_x.pop()
    while (tmp % 10 != 0):
        tmp += 1
ans += tmp
print(ans)
