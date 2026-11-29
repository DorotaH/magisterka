lst = list()
lst.extend((2, 1))
n = int(input())
for i in range(2, 1 + n):
    ans = lst[i - 2] + lst[i - 1]
    lst.append(ans)

print(lst[n])
