cooktime = []
min_index = 100
min = 123
for i in range(0, 5):
    cooktime.append(int(input("")))
    if 0 != cooktime[i] % 10 and min > cooktime[i] % 10:
        min_index = i
        min = cooktime[i] % 10
sum = 0
for i in range(0, 5):
    sum += cooktime[i]
    if min_index != i and 0 != cooktime[i] % 10:
        sum += 10 - cooktime[i] % 10
print((str(sum)))
# print("min_index:"+str(min_index))
