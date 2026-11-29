ls = [int(input()) for _ in range(5)]
rm = 10
time = 0
for i in ls:
    if i % 10 == 0:
        time += i
    else:
        time += (i // 10 + 1) * 10
        rm = min(rm, i % 10)
time += rm - 10
print(time)
