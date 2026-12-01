s = list(map(str, input()))

lst = list()
for i in range(len(s) - 2):
    total = s[i] + s[1 + i] + s[2 + i]
    ans = abs(753 - int(total))
    lst.append(ans)


print(min(lst))
