ls = list()
for i in range(0, 5):
    ls.append(int(input()))
rm = 10
time = 0
for i in ls:
    if not i % 10 == 0:
        time += (i // 10 + 1) * 10
        rm = min(rm, i % 10)
    else:
        time += i
time += rm - 10
print(time)
