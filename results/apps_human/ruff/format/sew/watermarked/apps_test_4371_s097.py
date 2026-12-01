s = list(input())

mylist = list()
for i in range(len(s) - 2):
    number = abs(753 - int(s[i] + s[1 + i] + s[2 + i]))
    mylist.append(number)

print(min(mylist))
