s = int(input(), 2)

count = i = 0
while 1:
    if  pow(4, i) >= s:
        break
    count += 1
    i += 1
print(count)