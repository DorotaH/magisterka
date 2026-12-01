s = input()

arr = list()

for i in range(len(s) - 2):
    arr.append(abs(753 - int(str(s[i]) + str(s[1 + i]) + str(s[2 + i]))))

print(min(arr))
